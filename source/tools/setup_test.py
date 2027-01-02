#!/usr/bin/env python3
"""setup.sh with more old-map pictures than one command line can name.

  python3 tools/setup_test.py          (tries the setup.sh that lies beside it; Linux only)

What it guards (January 2, 2027): setup.sh copied the pictures with one "cp topo/*.webp", and at 25,884 pictures every
new workspace in a cloud session stopped there with "Argument list too long", half built. topo/ gains a picture for
each new place, so anything that names them all on one command line fails sooner or later.

A small stand-in repository is made in a temporary folder, and setup.sh is run with the command line's limit lowered
("ulimit -s 2048" leaves 512 KB), so that a few thousand long names pass it on any machine. Nothing here touches the
real clone or the real workspace.
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
LOW = 'ulimit -s 2048 && '
ok = fail = 0


def check(what, cond, more=''):
    global ok, fail
    if cond:
        ok += 1
    else:
        fail += 1
        print('FAIL: ' + what + (('\n      ' + str(more)[-700:]) if more else ''))


def sh(cmd):
    p = subprocess.run(['bash', '-c', cmd], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
    return p.returncode, p.stdout


def put(path, text='{}'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f: f.write(text)


def run(T):
    r, ws, ctl = os.path.join(T, 'repo'), os.path.join(T, 'ws'), os.path.join(T, 'control')
    # only what setup.sh reads
    for p in ('source/src/app.js', 'source/build/base.json', 'source/build/hubs.json', 'source/build/padus.json',
              'source/build/states.json', 'source/build/leaflet.min.css', 'leaflet.js', 'data/lines.json', 'data/leads.json'):
        put(os.path.join(r, p))
    put(os.path.join(r, 'source/build/topo-meta.json'), '{"from":"topo-meta"}')
    os.makedirs(os.path.join(r, 'source/tools'))
    shutil.copy(os.path.join(HERE, 'setup.sh'), os.path.join(r, 'source/tools/setup.sh'))
    names = ['place-%05d-%s.webp' % (i, 'x' * 180) for i in range(3000)]
    for n in names: put(os.path.join(r, 'topo', n), n)
    put(os.path.join(r, 'topo', 'not-a-picture.txt'), 'x')

    os.makedirs(ctl)
    c, o = sh(LOW + 'cp "%s"/topo/*.webp "%s"/' % (r, ctl))
    check('the limit is low enough that one cp cannot name these pictures (else this test proves nothing)',
          c != 0 and 'Argument list too long' in o, 'exit %d: %s' % (c, o[-300:]))

    c, o = sh(LOW + 'bash "%s/source/tools/setup.sh" "%s"' % (r, ws))
    check('setup.sh finishes', c == 0 and 'Workspace ready' in o, 'exit %d: %s' % (c, o))
    topo = os.path.join(ws, 'build', 'topo')
    got = sorted(os.listdir(topo)) if os.path.isdir(topo) else []
    want = sorted(names + ['meta.json'])
    check('every picture is in the workspace, and nothing else from topo/', got == want,
          '%d files there, %d expected' % (len(got), len(want)))
    wrong = [n for n in names if n in got and open(os.path.join(topo, n)).read() != n]
    check('the pictures are copied as they are', not wrong, wrong[:2])
    check('the step after the pictures ran', os.path.isfile(os.path.join(ws, 'build', 'lines.json')))


def main():
    T = tempfile.mkdtemp(prefix='atlas-setup-test-')
    try:
        run(T)
    finally:
        shutil.rmtree(T, ignore_errors=True)
    print('setup_test.py: %d checks passed, %d failed' % (ok, fail))
    sys.exit(1 if fail else 0)


if __name__ == '__main__':
    main()
