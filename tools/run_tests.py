"""Run the pack's tests over the kit: a temp tree of the kit checkout's tracked files with this
repository's pack files laid over on the kit's pack_paths, then the pack's test modules there.

    python tools/run_tests.py [--kit <kit checkout>] [--text]

With no --kit the live export's pointer names the kit (docs/plugin-source.md "Packs from their own
repository"). --text runs the text checks only: the knowledge tests and the kit's modules. Exit: the
tests' exit code; 2 when the kit, the tree or the test list cannot be had."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PACK_ROOT = os.path.dirname(HERE)
PACK = 'creative'
TARGETS = ('blendermcp', 'comfymcp', 'optional/comfy', 'knowledge')  # tests/<each>: the pack's test packages
TEXT_TARGETS = ('knowledge',)  # those of them that read only text
KIT_MODULES = ('tests.content.test_packs', 'tests.content.test_skill_commands', 'tests.skills.test_skills',
               'tests.templates.test_templates')


class Refused(Exception):
    """A reason to exit 2."""


def default_kit():
    """The live export folder (the docs' pointer snippet); Refused unless it holds .pm-kit-export."""
    base = os.environ.get('LOCALAPPDATA') or os.path.join(os.path.expanduser('~'), '.local', 'share')
    try:
        with open(os.path.join(base, 'pm-kit', 'plugin-live.json'), encoding='utf-8-sig') as fh:
            live = json.load(fh)['path']
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise Refused('no live kit: cannot read the pointer: %s' % e)
    if not isinstance(live, str) or not os.path.isfile(os.path.join(live, '.pm-kit-export')):
        raise Refused('stale pm-kit pointer: no live kit')
    return live


def _on(path, entries):
    """As kitlib.pluginsource.export._on: `path` is one of `entries` or under one that ends in /."""
    return any(path == e or (e.endswith('/') and path.startswith(e)) for e in entries)


def _git(args, cwd):
    p = subprocess.run(['git'] + args, cwd=cwd, capture_output=True)
    if p.returncode:
        raise Refused('git %s in %s: %s' % (' '.join(args), cwd, p.stderr.decode('utf-8', 'replace').strip()))
    return p.stdout.decode('utf-8', 'replace')


def _files(root, *flags):
    return [p for p in _git(['ls-files', '-z'] + list(flags), root).split('\0') if p]


def _copy(src_root, dest, rels):
    for rel in rels:
        src = os.path.join(src_root, *rel.split('/'))
        if '__pycache__' in rel.split('/') or not os.path.isfile(src):
            continue
        to = os.path.join(dest, *rel.split('/'))
        os.makedirs(os.path.dirname(to), exist_ok=True)
        shutil.copy2(src, to)


def build_tree(kit, pack, dest, paths):
    """Fill `dest` with the kit's tracked files less everything on `paths` (replace, not merge), then
    the pack's files on `paths` (tracked, or untracked and not ignored). Not export.export: this is
    the checkout's working tree, not pushed main, and the export's symlink and submodule filtering is
    not reproduced. `git init` last: the tests' tree walk runs `git ls-files -co` in dest."""
    _copy(kit, dest, [p for p in _files(kit) if not _on(p, paths)])
    _copy(pack, dest, [p for p in _files(pack, '--cached', '--others', '--exclude-standard') if _on(p, paths)])
    _git(['init', '-q'], dest)


def test_list(find, text=False):
    """The test modules to run: what `find` (target: its modules) gives for each target, then the
    kit's; Refused for a target with none."""
    modules = []
    for target in TEXT_TARGETS if text else TARGETS:
        found = find(target)
        if not found:  # a package passed bare loads only its __init__: zero tests, exit 0
            raise Refused('no test modules under tests/%s' % target)
        modules += found
    return modules + list(KIT_MODULES)


def run(dest, modules):
    """The tests in a child (dest's own kitlib, with the pack's, is the one tested): its exit code."""
    return subprocess.run([sys.executable, '-m', 'unittest'] + list(modules), cwd=dest).returncode


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--kit', help='a kit checkout (default: the live export\'s)')
    ap.add_argument('--text', action='store_true', help='the text checks only')
    args = ap.parse_args(argv)
    dest = None
    try:
        if args.kit:
            kit = os.path.abspath(args.kit)
            sys.path.insert(0, kit)
        else:
            sys.path.insert(0, default_kit())
        # main only reads the interface: whichever kitlib loads first stays the one for pack_paths
        from kitlib.pluginsource import export, layout
        from kitlib.tooldeps import selftree
        if not args.kit:
            kit = layout.export_checkout(sys.path[0])
            if kit is None:
                raise Refused('the live export names no kit checkout')
        try:
            # oids {path: oid}, data {oid: (type, bytes)}: the kit's interface and hosts.json only
            rels = ('content/packs/%s/interface.json' % PACK, 'hosts.json')
            data = {}
            for rel in rels:
                with open(os.path.join(kit, *rel.split('/')), 'rb') as fh:
                    data[rel] = ('blob', fh.read())
            paths = export.pack_paths(PACK, {rel: rel for rel in data}, data)
        except (OSError, layout.RefreshError) as e:
            raise Refused('the pack\'s paths: %s' % e)
        dest = tempfile.mkdtemp(prefix='pack-tests-')
        build_tree(kit, PACK_ROOT, dest, paths)
        return run(dest, test_list(lambda target: selftree.test_modules(dest, (target,)), args.text))
    except Refused as e:
        print('run_tests: %s' % e, file=sys.stderr)
        return 2
    finally:
        if dest:
            shutil.rmtree(dest, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main())
