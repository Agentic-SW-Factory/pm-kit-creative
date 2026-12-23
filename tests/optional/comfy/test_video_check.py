"""optional/comfy/video_check.py: the spec check on saved ffprobe JSON, and real runs on small
generated clips (skipped where ffmpeg or ffprobe is not on PATH).

usage: python -m unittest tests.optional.comfy.test_video_check -v
"""
import contextlib
import datetime
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'optional', 'comfy'))
import art_score  # noqa: E402
import video_check as V  # noqa: E402

TABLE = os.path.join(HERE, '..', '..', '..', 'optional', 'comfy', 'video_platforms.json')

PROBE = {'format': {'duration': '2.000000'}, 'streams': [
    {'index': 0, 'codec_type': 'video', 'codec_name': 'h264', 'width': 320, 'height': 240,
     'avg_frame_rate': '30000/1001', 'nb_read_packets': '60'},
    {'index': 1, 'codec_type': 'audio', 'codec_name': 'aac', 'sample_rate': '48000', 'channels': 2}]}
ROW = {'min_seconds': 1, 'max_seconds': 3, 'width': 320, 'height': 240, 'fps': 29.97,
       'audio_rate': 48000, 'audio_channels': 2, 'video_codec': 'h264', 'max_bytes': 1000}


def verdicts(got, spec):
    return {name: verdict for verdict, name, _, _ in V.compare(got, spec)}


class Spec(unittest.TestCase):
    def test_a_matching_row_passes_every_value(self):
        self.assertEqual(set(verdicts(V.facts(PROBE, 1000), ROW).values()), {'PASS'})

    def test_each_mismatch_fails_its_value(self):
        got = V.facts(PROBE, 1000)
        for key, want, name in (('min_seconds', 3, 'seconds'), ('max_seconds', 1, 'seconds'),
                                ('width', 1920, 'width'), ('height', 1080, 'height'),
                                ('fps', 30, 'fps'), ('audio_rate', 44100, 'audio_rate'),
                                ('audio_channels', 1, 'audio_channels'),
                                ('video_codec', 'hevc', 'video_codec'), ('max_bytes', 999, 'bytes')):
            with self.subTest(key):
                self.assertEqual(verdicts(got, {key: want})[name], 'FAIL')

    def test_no_audio_fails_only_a_row_that_names_it(self):
        got = V.facts(dict(PROBE, streams=PROBE['streams'][:1]), 1000)
        self.assertEqual(verdicts(got, {})['audio_rate'], 'INFO')
        self.assertEqual(verdicts(got, {'audio_rate': 48000})['audio_rate'], 'FAIL')

    def test_unknown_key_or_wrong_type_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'spec.json')
            for spec in ({'widht': 320}, {'width': '320'}):
                with open(path, 'w') as f:
                    json.dump(spec, f)
                with self.assertRaises(V.CheckError):
                    V.load_spec(path)

    def test_a_row_names_its_check_and_is_refused_when_it_cannot(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'table.json')
            with open(path, 'w') as f:
                json.dump({'a': {'check': {'width': 320}, 'note': 'n'}, 'b': {'check': {'widht': 1}},
                           'c': {}}, f)
            self.assertEqual(V.load_spec(path, 'a'), {'width': 320})
            for row in ('b', 'c', 'z', None):
                with self.subTest(row), self.assertRaises(V.CheckError):
                    V.load_spec(path, row)

    def test_every_shipped_row_loads_with_its_note_date_and_sources(self):
        with open(TABLE, encoding='utf-8') as f:
            table = json.load(f)
        self.assertEqual(sorted(table), ['reels', 'tiktok', 'x', 'youtube'])
        for name, row in table.items():
            with self.subTest(name):
                self.assertTrue(V.load_spec(TABLE, name))
                self.assertTrue(row['note'])
                datetime.date.fromisoformat(row['checked'])
                self.assertTrue(row['source_urls'])
                self.assertTrue(all(u.startswith('https://') for u in row['source_urls']))

    def test_missing_ffmpeg_exits_2(self):
        err = io.StringIO()
        with mock.patch.object(shutil, 'which', return_value=None), contextlib.redirect_stderr(err):
            self.assertEqual(V.main(['c.mp4', 's.json', 'out']), 2)
        self.assertIn('PATH', err.getvalue())


class Label(unittest.TestCase):
    def test_the_label_fits_a_narrow_tile(self):
        w, h = 48, 20
        rgb = bytearray(b'\x80' * (w * h * 3))
        V.draw_label(rgb, w, h, '12.50s')       # 25 font pixels wide: 1x here
        lit = [i // 3 % w for i in range(0, len(rgb), 3) if rgb[i] == 255]
        self.assertEqual((min(lit), max(lit)), (1, 23))


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'ffmpeg/ffprobe not on PATH')
class Clip(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = tmp.name
        os.mkdir(os.path.join(self.tmp, '.git'))    # OUTDIR must be in a checkout
        self.out = os.path.join(self.tmp, 'out')

    def clip(self, name, frames, sound):
        path = os.path.join(self.tmp, name)
        cmd = ['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=320x240:rate=10']
        if sound:
            cmd += ['-f', 'lavfi', '-i', 'sine=sample_rate=48000', '-c:a', 'aac', '-shortest']
        subprocess.run(cmd + ['-frames:v', str(frames), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', path],
                       check=True)
        return path

    def run_main(self, clip, spec):
        path = os.path.join(self.tmp, 'spec.json')
        with open(path, 'w') as f:
            json.dump(spec, f)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return V.main([clip, path, self.out])

    def decode(self, name):
        with open(os.path.join(self.out, name), 'rb') as f:
            return art_score.decode_png(f.read())

    def size(self, name):
        return self.decode(name)[:2]

    def pixels(self, name):
        return self.decode(name)[2][0::4]       # the red channel: these clips are grey

    def test_an_outdir_holding_the_clip_is_refused_and_keeps_its_files(self):
        keyframe = os.path.join(self.tmp, 'first.png')
        with open(keyframe, 'wb') as f:
            f.write(b'keyframe')
        self.out = self.tmp
        self.assertEqual(self.run_main(os.path.join(self.tmp, 'a.mp4'), {}), 2)
        self.assertTrue(os.path.isfile(keyframe))

    def test_the_middle_frame_and_the_drawn_time(self):
        path = os.path.join(self.tmp, 'grey.mp4')     # lossless: frame N is grey level 10 * N
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                        "nullsrc=size=64x48:rate=10,format=rgb24,geq=r='10*N':g='10*N':b='10*N'",
                        '-frames:v', '20', '-c:v', 'png', path], check=True)
        self.assertEqual(self.run_main(path, {}), 0)
        self.assertEqual(set(self.pixels('middle.png')), {100})
        self.assertEqual(set(self.pixels('tile_08.png')), {0, 190, 255})   # the label's box and ink

    def test_a_vertical_cut_against_each_shipped_row(self):
        path = os.path.join(self.tmp, 'cut.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=1080x1920:rate=30',
                        '-f', 'lavfi', '-i', 'sine=sample_rate=48000', '-t', '4', '-ac', '2',
                        '-c:a', 'aac', '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p',
                        path], check=True)
        for row, code, failed in (('youtube', 0, []), ('tiktok', 0, []), ('reels', 0, []),
                                  ('x', 1, ['width', 'height'])):
            with self.subTest(row):
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    self.assertEqual(V.main([path, TABLE, self.out, '--row', row]), code)
                self.assertEqual([ln.split()[1] for ln in out.getvalue().splitlines()
                                  if ln.startswith('FAIL ')], failed)

    def test_pass_then_a_shorter_silent_clip_leaves_no_old_tiles(self):
        self.assertEqual(self.run_main(self.clip('a.mp4', 20, True),
                                       {'width': 320, 'audio_rate': 48000}), 0)
        self.assertEqual(self.size('strip.png'), (8 * 480, 360))
        for name in ('first.png', 'middle.png', 'last.png'):
            self.assertEqual(self.size(name), (320, 240))
        self.assertEqual(self.run_main(self.clip('b.mp4', 3, False), {'audio_rate': 48000}), 1)
        self.assertEqual(self.size('strip.png'), (3 * 480, 360))
        self.assertEqual(sorted(os.listdir(self.out)),
                         ['first.png', 'last.png', 'middle.png', 'sheet.html', 'strip.png',
                          'tile_01.png', 'tile_02.png', 'tile_03.png'])


if __name__ == '__main__':
    unittest.main()
