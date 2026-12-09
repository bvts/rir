"""Compare CLI processes without shell expansion or third-party dependencies."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile
import time

MAX_CAPTURE = 8 * 1024 * 1024


def validate(config):
    if not isinstance(config, dict):
        raise ValueError('configuration must be an object')
    cases = config.get('cases')
    if not isinstance(cases, list) or not cases:
        raise ValueError('cases must be a nonempty array')
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError('each case must be an object')
        if not isinstance(case.get('stdin', ''), str):
            raise ValueError('stdin must be UTF-8 text')
        timeout = case.get('timeout_seconds', 30)
        if (not isinstance(timeout, (int, float)) or isinstance(timeout, bool)
                or not math.isfinite(timeout) or not 0 < timeout <= 3600):
            raise ValueError('timeout_seconds must be positive and at most 3600')
        for role in ('baseline', 'candidate'):
            spec = case.get(role, config.get(role))
            if not isinstance(spec, dict):
                raise ValueError(f'{role} process specification missing')
            argv = spec.get('argv')
            if not isinstance(argv, list) or not argv or not all(isinstance(x, str) for x in argv):
                raise ValueError('argv must be a nonempty array of strings')
            if not isinstance(spec.get('cwd', '.'), str):
                raise ValueError('cwd must be a path string')
            env = spec.get('env', {})
            if not isinstance(env, dict) or not all(isinstance(k, str) and isinstance(v, str)
                                                     for k, v in env.items()):
                raise ValueError('env must map strings to strings')


def run(spec, root, stdin, timeout):
    argv = spec.get('argv')
    if not isinstance(argv, list) or not argv or not all(isinstance(x, str) for x in argv):
        raise ValueError('argv must be a nonempty array of strings')
    cwd = (root / spec.get('cwd', '.')).resolve()
    env = os.environ.copy()
    env.update(spec.get('env', {}))
    started = time.perf_counter()
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        try:
            result = subprocess.run(argv, cwd=cwd, env=env, input=stdin,
                                    stdout=out, stderr=err, timeout=timeout, shell=False)
            status, code, reason = 'executed', result.returncode, None
        except subprocess.TimeoutExpired:
            status, code, reason = 'blocked', None, 'timeout'
        except OSError as exc:
            status, code, reason = 'blocked', None, str(exc)
        elapsed = time.perf_counter() - started
        out.seek(0)
        err.seek(0)
        stdout, stderr = out.read(MAX_CAPTURE + 1), err.read(MAX_CAPTURE + 1)
    if max(len(stdout), len(stderr)) > MAX_CAPTURE:
        status, reason = 'blocked', 'capture limit exceeded; use a specialized streaming harness'
    return {'status': status, 'exit_code': code, 'reason': reason,
            'elapsed_seconds': elapsed}, stdout, stderr


def compare(config_path, output_path):
    config_path = Path(config_path).resolve()
    config = json.loads(config_path.read_text(encoding='utf-8-sig'))
    validate(config)
    cases = config['cases']
    output = Path(output_path).resolve()
    # Never overwrite a previous baseline or report.
    output.mkdir(parents=True, exist_ok=False)
    report = {'schema_version': 1, 'scope': 'exact CLI stdout/stderr/exit-code comparison only',
              'performance_note': 'Elapsed times are diagnostic, not controlled benchmarks.',
              'config_sha256': hashlib.sha256(config_path.read_bytes()).hexdigest(), 'cases': []}
    for index, case in enumerate(cases):
        timeout = case.get('timeout_seconds', 30)
        if not isinstance(timeout, (int, float)) or isinstance(timeout, bool) or not 0 < timeout <= 3600:
            raise ValueError('timeout_seconds must be positive and at most 3600')
        stdin = case.get('stdin', '').encode('utf-8')
        item = {'name': case.get('name', str(index)), 'runs': {}, 'differences': [],
                'stdin_sha256': hashlib.sha256(stdin).hexdigest(), 'stdin_bytes': len(stdin),
                'timeout_seconds': timeout}
        captures = {}
        # Capture and persist original evidence before starting the candidate.
        for role in ('baseline', 'candidate'):
            spec = case.get(role, config.get(role))
            if not isinstance(spec, dict):
                raise ValueError(f'{role} process specification missing')
            metadata, stdout, stderr = run(spec, config_path.parent, stdin, timeout)
            captures[role] = (metadata, stdout, stderr)
            metadata['argv'] = spec['argv']
            metadata['cwd'] = str((config_path.parent / spec.get('cwd', '.')).resolve())
            metadata['streams'] = {}
            for stream, data in (('stdout', stdout), ('stderr', stderr)):
                filename = f'{index:03d}-{role}-{stream}.bin'
                (output / filename).write_bytes(data)
                metadata['streams'][stream] = {'file': filename, 'bytes': len(data),
                                              'sha256': hashlib.sha256(data).hexdigest()}
            item['runs'][role] = metadata
        original, replacement = captures['baseline'], captures['candidate']
        if any(x[0]['status'] != 'executed' for x in (original, replacement)):
            item['status'] = 'blocked'
        else:
            for label, left, right in (('exit_code', original[0]['exit_code'], replacement[0]['exit_code']),
                                       ('stdout', original[1], replacement[1]),
                                       ('stderr', original[2], replacement[2])):
                if left != right:
                    item['differences'].append(label)
            item['status'] = 'failed' if item['differences'] else 'passed'
        report['cases'].append(item)
        # Keep completed evidence even if a later case is interrupted.
        (output / 'report.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config')
    parser.add_argument('--output', required=True, help='New evidence directory; must not exist')
    args = parser.parse_args()
    try:
        report = compare(args.config, args.output)
    except (ValueError, OSError, TypeError, KeyError) as exc:
        parser.exit(2, f'Configuration or execution error: {exc}\n')
    counts = {s: sum(c['status'] == s for c in report['cases']) for s in ('passed', 'failed', 'blocked')}
    print(json.dumps(counts))
    return 2 if counts['blocked'] else 1 if counts['failed'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
