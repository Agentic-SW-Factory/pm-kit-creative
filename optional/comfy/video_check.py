#!/usr/bin/env python3
"""Check a video clip against a spec row and write the frames a reviewer looks at.

  python video_check.py CLIP.mp4 SPEC.json OUTDIR [--row NAME]

SPEC.json is one object; a key left out is reported and not checked, an unknown key is refused:
min_seconds, max_seconds, width, height, fps (within 0.01), audio_rate, audio_channels,
video_codec (ffprobe's name, e.g. h264), max_bytes. A clip with no audio track reads `none` and
fails only a row that names an audio key. With --row, SPEC.json is a table of named rows and the
object checked is its NAME row's `check` (video_platforms.json beside this file).

OUTDIR is by convention a git-ignored folder inside a git checkout; the clip may sit anywhere.
It gets strip.png (the sample tiles in one row, each with its time drawn on it), tile_NN.png
(360 px high), sheet.html (the tiles, by compare_sheet.py) and first.png, middle.png and last.png
at full size (middle is frame total // 2, counting from 0). A run first removes those names, so
OUTDIR may not be the folder that holds the clip.

The sample times are fixed relative points: 8 frames at even fractions from the first to the last,
each frame once in a shorter clip. A time is frame / fps, so it is off on a variable-frame-rate
file.

Encode a deliverable MP4 with:
  ffmpeg -i IN -vf fps=source_fps:start_time=0 -af aresample=async=1:first_pts=0
         -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -ar 48000 -ac 2
         -movflags +faststart+negative_cts_offsets -use_editlist 0 OUT.mp4
With no edit list a late stream's start offset is dropped, which loses sync: the two filters pad
both streams to start at 0, so keep them (put any scale in the same -vf, before fps).

Known limits: a clip with a rotation tag reports its stored width and height, not the turned ones.

Needs ffmpeg 5.1 or newer (-fps_mode) and ffprobe on PATH. Exit codes: 0 all pass, 1 any FAIL, 2 refused.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import art_score  # noqa: E402
import blender_run  # noqa: E402
import compare_sheet  # noqa: E402
import render_glb  # noqa: E402

SAMPLES = 8
TILE_HIGH = 360
TIMEOUT = 600   # seconds for one ffprobe or ffmpeg run
FULL = ('first', 'middle', 'last')
OUTPUTS = (['%s.png' % n for n in FULL] + ['strip.png', 'sheet.html']
           + ['tile_%02d.png' % n for n in range(1, SAMPLES + 1)])
NUMBERS = ('min_seconds', 'max_seconds', 'width', 'height', 'fps', 'audio_rate', 'audio_channels',
           'max_bytes')
KEYS = NUMBERS + ('video_codec',)
# 3x5 glyphs, one int per row, the high bit on the left
FONT = {'0': (7, 5, 5, 5, 7), '1': (2, 6, 2, 2, 7), '2': (7, 1, 7, 4, 7), '3': (7, 1, 7, 1, 7),
        '4': (5, 5, 7, 1, 1), '5': (7, 4, 7, 1, 7), '6': (7, 4, 7, 5, 7), '7': (7, 1, 1, 1, 1),
        '8': (7, 5, 7, 5, 7), '9': (7, 5, 7, 1, 7), '.': (0, 0, 0, 0, 2), 's': (0, 7, 6, 3, 7)}


class CheckError(Exception):
    """Why the clip cannot be checked."""


def load_spec(path, row=None):
    try:
        with open(path, encoding='utf-8-sig') as f:
            spec = json.load(f)
    except (OSError, ValueError) as e:
        raise CheckError('cannot read the spec %s: %s' % (path, e))
    if row is not None:
        table = spec if isinstance(spec, dict) else {}
        entry = table.get(row)
        if not (isinstance(entry, dict) and isinstance(entry.get('check'), dict)):
            raise CheckError('no row %s with a check object in %s (rows: %s)'
                             % (row, path, ', '.join(table) or 'none'))
        spec = entry['check']
    if not isinstance(spec, dict):
        raise CheckError('the spec %s is not a JSON object' % path)
    unknown = sorted(set(spec) - set(KEYS))
    if unknown:
        raise CheckError('unknown spec key %s (keys: %s)' % (', '.join(unknown), ', '.join(KEYS)))
    for key, want in spec.items():
        number = isinstance(want, (int, float)) and not isinstance(want, bool)
        if not (number if key in NUMBERS else isinstance(want, str)):
            raise CheckError('spec key %s wants a %s' % (key, 'number' if key in NUMBERS else 'string'))
    return spec


def facts(probe, size):
    """The checked values from ffprobe's JSON and the file's size in bytes, plus the video
    stream's `index` and `frames` (packet count)."""
    streams = probe.get('streams', [])
    video = next((s for s in streams if s.get('codec_type') == 'video'
                  and not s.get('disposition', {}).get('attached_pic')), None)
    if video is None:
        raise CheckError('no video stream')
    audio = next((s for s in streams if s.get('codec_type') == 'audio'), {})
    try:
        num, den = video['avg_frame_rate'].split('/')
        got = {'seconds': float(probe['format']['duration']), 'width': int(video['width']),
               'height': int(video['height']), 'bytes': size, 'fps': int(num) / int(den),
               'video_codec': video['codec_name'], 'index': int(video['index']),
               'frames': int(video['nb_read_packets'])}
        got['audio_rate'] = int(audio['sample_rate']) if audio else None
        got['audio_channels'] = int(audio['channels']) if audio else None
    except (KeyError, ValueError, ZeroDivisionError) as e:
        raise CheckError('ffprobe did not give the length, size, rate or frame count: %r' % e)
    if got['frames'] < 1 or got['fps'] <= 0:
        raise CheckError('the video stream has no frames')
    return got


def compare(got, spec):
    """[(PASS, FAIL or INFO, name, value text, wanted text)] for each reported value."""
    rows = []
    for name in ('seconds', 'width', 'height', 'bytes', 'fps', 'video_codec', 'audio_rate',
                 'audio_channels'):
        value = got[name]
        if name == 'seconds':
            tests = [(k, op) for k, op in (('min_seconds', '>='), ('max_seconds', '<=')) if k in spec]
        elif name == 'bytes':
            tests = [('max_bytes', '<=')] if 'max_bytes' in spec else []
        else:
            tests = [(name, '')] if name in spec else []
        ok = True
        for key, op in tests:
            want = spec[key]
            if value is None:
                ok = False
            elif op == '>=':
                ok = ok and value >= want
            elif op == '<=':
                ok = ok and value <= want
            elif name == 'fps':
                ok = ok and abs(value - want) <= 0.01
            else:
                ok = ok and value == want
        text = 'none' if value is None else ('%.3f' % value if isinstance(value, float) else str(value))
        wanted = ', '.join(('%s %s' % (op, spec[key])).strip() for key, op in tests)
        rows.append((('PASS' if ok else 'FAIL') if tests else 'INFO', name, text, wanted))
    return rows


def draw_label(rgb, w, h, text):
    """`text` white on a black box in the top left of `rgb` (a w*h*3 bytearray), as large as
    fits the width, at most 4 px per font pixel."""
    units = 4 * len(text) + 1
    k = max(1, min(4, w // units))
    for y in range(min(h, 7 * k)):
        for x in range(min(w, units * k)):
            col, row = x // k - 1, y // k - 1
            n, bit = divmod(col, 4)
            on = (col >= 0 and 0 <= row < 5 and bit < 3 and n < len(text)
                  and FONT[text[n]][row] >> (2 - bit) & 1)
            rgb[(y * w + x) * 3:(y * w + x) * 3 + 3] = b'\xff\xff\xff' if on else b'\x00\x00\x00'


def run(cmd, cwd=None):
    """stdout of `cmd`; CheckError with its last error line when it fails."""
    try:
        done = subprocess.run(cmd, cwd=cwd, capture_output=True, encoding='utf-8', errors='replace',
                              creationflags=blender_run.NO_WINDOW, stdin=subprocess.DEVNULL,
                              timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        raise CheckError('%s did not finish in %d s' % (os.path.basename(cmd[0]), TIMEOUT))
    if done.returncode:
        lines = done.stderr.strip().splitlines()
        raise CheckError('%s failed: %s' % (os.path.basename(cmd[0]),
                                            lines[-1] if lines else 'exit %d' % done.returncode))
    return done.stdout


def write(path, data):
    with open(path, 'wb') as f:
        f.write(data)


def write_frames(ffmpeg, clip, got, outdir):
    """Write the frames, strip and sheet into `outdir`; the sample times' labels."""
    total = got['frames']
    samples = render_glb.frame_samples(0, total - 1, SAMPLES)
    picks = {'first': 0, 'middle': total // 2, 'last': total - 1}
    wanted = sorted(set(samples) | set(picks.values()))
    graph = ('[0:%d]select=%s,split[full][small];[small]scale=-2:%d[tiles]'
             % (got['index'], '+'.join('eq(n\\,%d)' % n for n in wanted), TILE_HIGH))
    with tempfile.TemporaryDirectory(dir=outdir) as tmp:
        out = ['-fps_mode', 'passthrough', '-pix_fmt', 'rgb24']
        # -pred none: unfiltered tiles, which decode_png reads far faster
        run([ffmpeg, '-v', 'error', '-i', clip, '-filter_complex', graph,
             '-map', '[full]'] + out + ['full_%02d.png',
             '-map', '[tiles]'] + out + ['-pred', 'none', 'tile_%02d.png'], cwd=tmp)
        made = len([n for n in os.listdir(tmp) if n.startswith('full_')])
        if made != len(wanted):
            raise CheckError('%d of %d planned frames decoded (the file counts %d packets): the '
                             'clip is damaged or trimmed without re-encoding' % (made, len(wanted), total))
        at = {n: i for i, n in enumerate(wanted, 1)}
        for name, n in picks.items():
            shutil.copyfile(os.path.join(tmp, 'full_%02d.png' % at[n]),
                            os.path.join(outdir, name + '.png'))
        tiles, items, labels = [], [], []
        for i, n in enumerate(samples, 1):
            with open(os.path.join(tmp, 'tile_%02d.png' % at[n]), 'rb') as f:
                w, h, rgba, _ = art_score.decode_png(f.read())
            rgb = bytearray(w * h * 3)
            for c in range(3):
                rgb[c::3] = rgba[c::4]
            text = '%.2fs' % (n / got['fps'])
            draw_label(rgb, w, h, text)
            path = os.path.join(outdir, 'tile_%02d.png' % i)
            write(path, art_score.encode_png(w, h, rgb))
            tiles.append(rgb)
            items.append(('%s frame %d' % (text, n), path))
            labels.append(text)
    strip = b''.join(t[y * w * 3:(y + 1) * w * 3] for y in range(h) for t in tiles)
    write(os.path.join(outdir, 'strip.png'), art_score.encode_png(w * len(tiles), h, strip))
    page = compare_sheet.render(compare_sheet.load(items), compare_sheet.default_cols(len(items)),
                                os.path.basename(clip))
    write(os.path.join(outdir, 'sheet.html'), page.encode('utf-8'))
    return labels


def check(clip, spec_path, outdir, row=None):
    """Print the report, write the frames; 0 when every checked value passes, else 1."""
    ffmpeg, ffprobe = shutil.which('ffmpeg'), shutil.which('ffprobe')
    if not (ffmpeg and ffprobe):
        raise CheckError('ffmpeg and ffprobe must both be on PATH')
    clip, outdir = os.path.abspath(clip), os.path.abspath(outdir)
    why = (blender_run.out_refusal(outdir)
           or compare_sheet.out_refusal(os.path.join(outdir, 'sheet.html'), []))
    if why:
        raise CheckError(why)
    if os.path.isdir(outdir) and os.path.isdir(os.path.dirname(clip)) \
            and os.path.samefile(outdir, os.path.dirname(clip)):
        raise CheckError('OUTDIR %s holds the clip; its first.png and last.png would be replaced. '
                         'Name another folder' % outdir)
    for name in OUTPUTS:
        if os.path.lexists(os.path.join(outdir, name)):
            os.remove(os.path.join(outdir, name))
    spec = load_spec(spec_path, row)
    probe = json.loads(run([ffprobe, '-v', 'error', '-count_packets', '-show_streams',
                            '-show_format', '-of', 'json', clip]))
    got = facts(probe, os.path.getsize(clip))
    print('CLIP %s: %dx%d, %d bytes, %d frames' % (clip, got['width'], got['height'], got['bytes'],
                                                   got['frames']))
    rows = compare(got, spec)
    for verdict, name, value, wanted in rows:
        print('%s %s %s%s' % (verdict, name, value, ' (want %s)' % wanted if wanted else ''))
    os.makedirs(outdir, exist_ok=True)
    labels = write_frames(ffmpeg, clip, got, outdir)
    print('STRIP %s (%s)' % (os.path.join(outdir, 'strip.png'), ' '.join(labels)))
    print('SHEET %s' % os.path.join(outdir, 'sheet.html'))
    print('FRAMES %s' % ' '.join(os.path.join(outdir, n + '.png') for n in FULL))
    return 1 if any(r[0] == 'FAIL' for r in rows) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog='video_check.py', description=__doc__.split('\n\n')[0])
    ap.add_argument('clip', help='the video to check')
    ap.add_argument('spec', help='the spec row, or with --row a table of rows, a .json file')
    ap.add_argument('outdir', help='where the frames go, a git-ignored folder')
    ap.add_argument('--row', help="check against this row of the table SPEC.json")
    try:
        args = ap.parse_args(argv)
    except SystemExit as e:
        return 2 if e.code else 0
    try:
        return check(args.clip, args.spec, args.outdir, args.row)
    except (CheckError, art_score.ScoreError, compare_sheet.SheetError, OSError) as e:
        print('REFUSED: %s' % e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
