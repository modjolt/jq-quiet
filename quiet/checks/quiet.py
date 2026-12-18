"""Checks for the quiet mod of jq.

  python3 quiet.py quiet   the new option: -q / --quiet prints nothing on stdout, with the same exit status and stderr
  python3 quiet.py stock   what must not change: without -q, jq prints and exits as before

jq is $JQ_BIN or $MODJOLT_BUILD/jq.
"""
import os
import subprocess
import sys
from pathlib import Path

JQ = os.environ.get('JQ_BIN') or str(Path(os.environ.get('MODJOLT_BUILD', '.')) / 'jq')


def fail(msg):
    print('FAIL: ' + msg)
    sys.exit(1)


def ok(msg):
    print('ok: ' + msg)


def jq(args, data):
    r = subprocess.run([JQ, *args], input=data.encode(), capture_output=True)
    return r.returncode, r.stdout.decode(errors='replace'), r.stderr.decode(errors='replace')


# (what it is, jq arguments without -q, input)
CASES = [
    ('a key that exists, -e', ['-e', '.foo'], '{"foo": "bar"}'),
    ('a missing key, -e (null)', ['-e', '.catpants'], '{"foo": "bar"}'),
    ('false, -e', ['-e', '.ok'], '{"ok": false}'),
    ('no output at all, -e', ['-e', 'empty'], '{"foo": 1}'),
    ('a raw string, -re', ['-r', '-e', '.foo'], '{"foo": "bar"}'),
    ('several inputs, the last decides, -e', ['-e', '.i == 2'], '{"i":2} {"i":3}'),
    ('just validating a file', ['.'], '{"secret": "do not print me", "n": [1, 2, 3]}'),
    ('invalid JSON', ['.'], '{"a": '),
    ('a runtime error', ['.a + 1'], '{"a": "x"}'),
    ('halt_error with a message', ['"stop here\\n" | halt_error(5)'], 'null'),
    ('a debug message', ['debug | .a'], '{"a": 1}'),
    ('--raw-output0 with a NUL inside a string', ['--raw-output0', '.'], '"a\\u0000b"'),
    ('--seq output', ['--seq', '.'], '{"a": 1}'),
]


def runs():
    code, out, err = jq(['--version'], '')
    if code != 0 or not out.startswith('jq-'):
        fail(f'{JQ} --version did not run: exit {code}, {(out + err)[-300:]!r}')


def quiet():
    runs()
    for what, args, data in CASES:
        code, out, err = jq(args, data)
        for flag in ('-q', '--quiet'):
            qcode, qout, qerr = jq([flag, *args], data)
            if qout != '':
                fail(f'{what}: jq {flag} {" ".join(args)} printed {qout!r} on stdout')
            if qcode != code or qerr != err:
                fail(f'{what}: with {flag} exit {qcode} and stderr {qerr!r}, without it exit {code} and stderr {err!r}')
        ok(f'{what}: nothing on stdout, exit {code} as without -q' + (', same stderr' if err else ''))
    code, out, _ = jq(['-eq', '.foo'], '{"foo": "bar"}')
    code2, _, _ = jq(['-qe', '.catpants'], '{"foo": "bar"}')
    if (code, out, code2) != (0, '', 1):
        fail(f'-eq / -qe combined: got exit {code}/{code2}, stdout {out!r}')
    ok('-eq and -qe combine like other short options: exit 0 for a key that exists, 1 for a missing one')
    _, out, _ = jq(['--help'], '')
    if '-q, --quiet' not in out:
        fail('jq --help does not list -q, --quiet')
    ok('jq --help lists -q, --quiet')
    print('OK: jq -q prints nothing and keeps exit status and errors')


def stock():
    runs()
    code, out, err = jq(['-e', '.catpants'], '{"foo": "bar"}')
    if (code, out) != (1, 'null\n'):
        fail(f'without -q, jq -e .catpants should print null and exit 1, got {code} {out!r}')
    code, out, err = jq(['.'], '{"a":1}')
    if (code, out) != (0, '{\n  "a": 1\n}\n'):
        fail(f'without -q, jq . should pretty-print, got {code} {out!r}')
    code, out, err = jq(['-r', '.foo'], '{"foo": "bar"}')
    if out != 'bar\n':
        fail(f'without -q, jq -r .foo should print bar, got {out!r}')
    ok('without -q: jq ., jq -r and jq -e print and exit as before')
    print('OK: output without the option is unchanged')


if __name__ == '__main__':
    {'quiet': quiet, 'stock': stock}[sys.argv[1]]()
