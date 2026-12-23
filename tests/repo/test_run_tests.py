import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import run_tests  # noqa: E402

PATHS = ('lib/', 'one.txt')


def _git(root, *args):
    subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(args), cwd=root,
                   check=True, capture_output=True)


def _write(root, rel, text='x'):
    path = os.path.join(root, *rel.split('/'))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as fh:
        fh.write(text)


def _listing(root):
    return sorted(os.path.relpath(os.path.join(d, n), root).replace(os.sep, '/')
                  for d, dirs, files in os.walk(root) for n in files if '.git' not in d.split(os.sep))


class BuildTreeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kit, self.pack, self.dest = (os.path.join(tmp.name, n) for n in ('kit', 'pack', 'dest'))
        for root in (self.kit, self.pack):
            os.makedirs(root)
            _git(root, 'init', '-q')
        os.makedirs(self.dest)
        _write(self.kit, 'core.txt', 'kit core')
        _write(self.kit, 'one.txt', 'kit one')
        _write(self.kit, 'lib/old.txt', 'kit old')
        _write(self.kit, 'lib/gone.txt', 'kit gone')
        _git(self.kit, 'add', '.')
        _write(self.pack, 'one.txt', 'pack one')
        _write(self.pack, 'lib/new.txt', 'pack new')
        _write(self.pack, 'other.txt', 'pack other')
        _write(self.pack, 'lib/__pycache__/x.pyc', 'junk')
        _git(self.pack, 'add', 'one.txt', 'other.txt')

    def build(self):
        run_tests.build_tree(self.kit, self.pack, self.dest, PATHS)

    def read(self, rel):
        with open(os.path.join(self.dest, *rel.split('/'))) as fh:
            return fh.read()

    def test_pack_file_shadows_kit_copy_and_dropped_kit_files_vanish(self):
        self.build()
        self.assertEqual(self.read('one.txt'), 'pack one')
        self.assertEqual(self.read('core.txt'), 'kit core')
        self.assertEqual(self.read('lib/new.txt'), 'pack new')
        self.assertEqual(_listing(self.dest), ['core.txt', 'lib/new.txt', 'one.txt'])

    def test_untracked_copied_ignored_and_deleted_skipped(self):
        _write(self.pack, '.gitignore', 'lib/skip.txt\n')
        _write(self.pack, 'lib/skip.txt')
        _write(self.pack, 'lib/tracked.txt')
        _git(self.pack, 'add', '.gitignore', 'lib/tracked.txt')
        os.remove(os.path.join(self.pack, 'lib', 'tracked.txt'))
        os.remove(os.path.join(self.kit, 'core.txt'))
        self.build()
        self.assertEqual(_listing(self.dest), ['lib/new.txt', 'one.txt'])

    def test_dest_is_a_git_tree_listing_the_copied_pack_file(self):
        self.build()
        out = subprocess.run(['git', 'ls-files', '-co'], cwd=self.dest, capture_output=True, text=True).stdout
        self.assertIn('lib/new.txt', out.split())


class MainRefusalTest(unittest.TestCase):
    def main(self, pointer=None):
        with tempfile.TemporaryDirectory() as home:
            if pointer is not None:
                os.makedirs(os.path.join(home, 'pm-kit'))
                with open(os.path.join(home, 'pm-kit', 'plugin-live.json'), 'w') as fh:
                    fh.write(pointer)
            env = {'LOCALAPPDATA': home, 'HOME': home, 'USERPROFILE': home}
            with mock.patch.dict(os.environ, env), mock.patch('sys.stderr'):
                return run_tests.main([])

    def test_no_pointer_is_exit_2(self):
        self.assertEqual(self.main(), 2)

    def test_unreadable_pointer_is_exit_2(self):
        self.assertEqual(self.main('not json'), 2)

    def test_pointer_without_export_marker_is_exit_2(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(self.main(json.dumps({'path': folder})), 2)


class RunTest(unittest.TestCase):
    def exit_of(self, body):
        with tempfile.TemporaryDirectory() as dest:
            with open(os.path.join(dest, 'probe.py'), 'w') as fh:
                fh.write('import unittest\nclass T(unittest.TestCase):\n    def test(self):\n        %s\n' % body)
            return run_tests.run(dest, ['probe'])

    def test_child_exit_code_propagates(self):
        self.assertEqual(self.exit_of('pass'), 0)
        self.assertNotEqual(self.exit_of('self.fail()'), 0)


class TestListTest(unittest.TestCase):
    def test_text_is_knowledge_and_the_kit_modules(self):
        self.assertEqual(run_tests.test_list(lambda t: [t], text=True), ['knowledge'] + list(run_tests.KIT_MODULES))

    def test_default_is_every_target_and_the_kit_modules(self):
        self.assertEqual(run_tests.test_list(lambda t: [t]), list(run_tests.TARGETS + run_tests.KIT_MODULES))

    def test_target_with_no_modules_is_refused(self):
        with self.assertRaises(run_tests.Refused):
            run_tests.test_list(lambda t: [])


class CoverageTest(unittest.TestCase):
    def test_every_test_package_is_a_target(self):
        tests = os.path.join(ROOT, 'tests')
        have = {n for n in os.listdir(tests) if os.path.isdir(os.path.join(tests, n))} - {'repo', '__pycache__'}
        self.assertEqual(have - {t.split('/')[0] for t in run_tests.TARGETS}, set())


if __name__ == '__main__':
    unittest.main()
