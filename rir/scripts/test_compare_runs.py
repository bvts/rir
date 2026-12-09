import json
from contextlib import contextmanager
from pathlib import Path
import sys
import subprocess
import unittest
import uuid

from compare_runs import compare, validate


@contextmanager
def test_directory():
    # Python 3.15's private-directory ACLs are incompatible with some Windows sandboxes.
    root = Path.cwd() / ('rir-test-' + uuid.uuid4().hex)
    root.mkdir()
    try:
        yield str(root)
    finally:
        for path in sorted(root.rglob('*'), key=lambda p: len(p.parts), reverse=True):
            if path.is_file():
                path.unlink()
            elif path.is_dir():
                path.rmdir()
        root.rmdir()


class ComparisonTests(unittest.TestCase):
    def run_case(self, left, right, **extra):
        with test_directory() as folder:
            root = Path(folder)
            config = {'baseline': {'argv': [sys.executable, '-c', left]},
                      'candidate': {'argv': [sys.executable, '-c', right]},
                      'cases': [{'name': 'fixture', **extra}]}
            path = root / 'cases.json'
            path.write_text(json.dumps(config), encoding='utf-8')
            report = compare(path, root / 'evidence')
            self.assertTrue((root / 'evidence' / 'report.json').is_file())
            return report['cases'][0]

    def test_nonzero_exit_can_match(self):
        result = self.run_case('import sys; sys.exit(7)', 'import sys; sys.exit(7)')
        self.assertEqual(result['status'], 'passed')

    def test_stdout_and_exit_differences(self):
        result = self.run_case('print("original")', 'import sys; print("other"); sys.exit(3)')
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(result['differences'], ['exit_code', 'stdout'])

    def test_stderr_difference(self):
        result = self.run_case('import sys; sys.stderr.write("error")', 'pass')
        self.assertEqual(result['differences'], ['stderr'])

    def test_timeout_is_blocked_not_passed(self):
        result = self.run_case('import time; time.sleep(2)', 'pass', timeout_seconds=0.1)
        self.assertEqual(result['status'], 'blocked')

    def test_stdin_bytes(self):
        code = 'import sys; sys.stdout.buffer.write(sys.stdin.buffer.read())'
        result = self.run_case(code, code, stdin='Zażółć\n')
        self.assertEqual(result['status'], 'passed')

    def test_newlines_are_not_normalized(self):
        result = self.run_case('import sys; sys.stdout.buffer.write(b"x\\n")',
                               'import sys; sys.stdout.buffer.write(b"x\\r\\n")')
        self.assertEqual(result['differences'], ['stdout'])

    def test_missing_executable_is_blocked(self):
        with test_directory() as folder:
            root = Path(folder)
            spec = {'argv': [str(root / 'missing-executable')]}
            config = {'baseline': spec, 'candidate': spec, 'cases': [{}]}
            path = root / 'cases.json'
            path.write_text(json.dumps(config), encoding='utf-8')
            result = compare(path, root / 'evidence')['cases'][0]
            self.assertEqual(result['status'], 'blocked')

    def test_invalid_config_rejected_before_execution(self):
        spec = {'argv': [sys.executable, '-c', 'pass']}
        for cases in ([], [None], [{'stdin': 4}], [{'timeout_seconds': float('nan')}],
                      [{'candidate': {'argv': 'echo bad'}}]):
            with self.subTest(cases=cases):
                with self.assertRaises(ValueError):
                    validate({'baseline': spec, 'candidate': spec, 'cases': cases})

    def test_cli_exit_codes(self):
        script = Path(__file__).with_name('compare_runs.py')
        with test_directory() as folder:
            root = Path(folder)
            for index, (candidate, expected) in enumerate((('print("same")', 0),
                                                          ('print("different")', 1),
                                                          (None, 2))):
                argv = [sys.executable, '-c', candidate] if candidate else [str(root / 'missing')]
                config = {'baseline': {'argv': [sys.executable, '-c', 'print("same")']},
                          'candidate': {'argv': argv}, 'cases': [{}]}
                path = root / f'config-{index}.json'
                path.write_text(json.dumps(config), encoding='utf-8')
                result = subprocess.run([sys.executable, str(script), str(path), '--output',
                                         str(root / f'evidence-{index}')], capture_output=True,
                                        timeout=10)
                self.assertEqual(result.returncode, expected, result.stderr)

    def test_cannot_overwrite_evidence(self):
        with test_directory() as folder:
            root = Path(folder)
            path = root / 'cases.json'
            spec = {'argv': [sys.executable, '-c', 'pass']}
            path.write_text(json.dumps({'baseline': spec, 'candidate': spec, 'cases': [{}]}),
                            encoding='utf-8')
            with self.assertRaises(FileExistsError):
                compare(path, root)


if __name__ == '__main__':
    unittest.main()
