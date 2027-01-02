#!/usr/bin/env python3
"""Checks that a working folder can be set up from a repository that holds a great many old-map pictures (tools/setup.sh).

On January 2, 2027 the repository's topo/ folder passed 26,000 pictures for some hours (the old-map queue had just been cleared,
and the shelves' day of grace had not yet passed). setup.sh copied them with one command that named every picture, and in a
cloud session that is more than one command may be given (2 MB of names): "cp: Argument list too long". setup.sh stopped there,
and every session that started from then on had no working folder. GitHub's own machines allow more, so its checks saw nothing.

This test makes a stand-in repository: the real one's files by links, but a topo/ folder of its own with 40,000 small files whose
names add up to well over 2 MB. It runs the real setup.sh on it and expects a finished working folder with every picture in it.

    python3 tools/setup_test.py [<clone of the repository>]
"""
import os, shutil, subprocess, sys, tempfile
REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/lost-and-hidden-atlas')
fails = []
def ok(what, cond, got=None):
    print(('ok   ' if cond else 'FAIL ') + what + ('' if cond or got is None else '  [%s]' % (str(got)[:300],)))
    if not cond: fails.append(what)
tmp = tempfile.mkdtemp(prefix='atlas-setup-')
try:
    fake = os.path.join(tmp, 'a-repository-whose-path-is-as-long-as-the-one-on-the-build-machine'); os.makedirs(fake)
    for e in os.listdir(REPO):
        if e in ('topo', '.git'): continue
        os.symlink(os.path.join(REPO, e), os.path.join(fake, e))
    topo = os.path.join(fake, 'topo'); os.makedirs(topo); N = 40000
    for i in range(N): open(os.path.join(topo, 'a-place-with-a-long-name-like-many-on-the-register-number-%05d.webp' % i), 'wb').write(b'RIFF')
    names = sum(len(os.path.join(topo, f)) + 1 for f in os.listdir(topo))
    ok('(the stand-in holds more names than one command may be given here: %.1f MB of them)' % (names / 1e6), names > 2.2e6, names)
    W = os.path.join(tmp, 'work')
    r = subprocess.run(['bash', os.path.join(fake, 'source', 'tools', 'setup.sh'), W], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=600)
    ok('setup.sh finishes on a repository with 40,000 old-map pictures', r.returncode == 0 and 'Argument list too long' not in r.stdout, 'exit %s: %s' % (r.returncode, r.stdout[-300:]))
    have = len([f for f in os.listdir(os.path.join(W, 'build', 'topo')) if f.endswith('.webp')]) if os.path.isdir(os.path.join(W, 'build', 'topo')) else 0
    ok('every picture is in the working folder', have == N, have)
    ok('and the steps after the pictures were done too: the lines, the leads, the tools and the mark of where the folder started', all(os.path.exists(os.path.join(W, p)) for p in ('build/lines.json', 'build/leads.json', 'tools/make.py', 'src/app.js', '.setup_commit')), [p for p in ('build/lines.json', 'build/leads.json', 'tools/make.py', 'src/app.js', '.setup_commit') if not os.path.exists(os.path.join(W, p))])
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print('\n' + ('%d FAILED' % len(fails) if fails else 'setup test: all passed')); sys.exit(1 if fails else 0)
