#!/usr/bin/env python3
"""A place with no pin note stops the build, and the message says what to do about it.

  python3 tools/pinnote_test.py        (from the workspace)

What it guards (December 21, 2026): a session's batch had PIN_NOTES={} and the build stopped with "place '...' has no pin
note" and nothing more. It read as a fault in the tool: "build_sites.py stops when PIN_NOTES is empty". It is the rule
(every place says in one sentence where its coordinate came from), so the message now says so, shows the line to add and
names the guide's section.

Nothing here touches the real workspace: the tools are linked into a temporary folder and one made-up list is added there.
"""
import os, subprocess, sys, tempfile, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ok = fail = 0


def check(what, cond, more=''):
    global ok, fail
    if cond: ok += 1
    else:
        fail += 1; print('FAIL: ' + what + (('\n      ' + str(more)[-600:]) if more else ''))


LIST = '''from data_b import N
BATCH={'key':'zz_pinnote','label':'a made-up list for a test','added':'2020-01-01 00:00'}
PLACES=[
N('zz-pinnote-test-mill','Made-up mill','Nowhere','alb','industry','%s',42.5,-73.9,'area','public','walk','','1850',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
]
PIN_NOTES=%s
'''


def build(T, notes, st='ruins'):
    with open(os.path.join(T, 'tools', 'data_zz_pinnote.py'), 'w') as f: f.write(LIST % (st, notes))
    p = subprocess.run([sys.executable, 'tools/build_sites.py'], cwd=T, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                       env=dict(os.environ, ATLAS_BUILD_LOCKED='1'))
    return p.returncode, p.stdout


def main():
    T = tempfile.mkdtemp(prefix='atlas-pinnote-test-')
    try:
        os.makedirs(os.path.join(T, 'tools')); os.makedirs(os.path.join(T, 'build'))
        for f in os.listdir(HERE):
            src = os.path.join(HERE, f)
            if not os.path.isfile(src): continue
            if f == 'build_sites.py': shutil.copy(src, os.path.join(T, 'tools', f))      # the script itself is a real file, so python looks beside it in the scratch folder
            else: os.symlink(src, os.path.join(T, 'tools', f))
        c, o = build(T, '{}')
        check('a place with no pin note stops the build and is named', c != 0 and "zz-pinnote-test-mill" in o and 'data_zz_pinnote.py' in o, o)
        check('the message says what a pin note is: one sentence on where the coordinate came from', 'where its coordinate came from' in o, o)
        check('the message names PIN_NOTES and shows the line to add', "PIN_NOTES" in o and "'zz-pinnote-test-mill':" in o, o)
        check('the message names the guide\'s section', 'GUIDE.md section 4' in o, o)
        check('the message is one plain line, not a traceback', 'Traceback' not in o, o)
        # with the sentence added the build goes on to the next thing it looks at; a made-up state stops it there, before anything is built
        c, o = build(T, "{'zz-pinnote-test-mill':'A made-up point for a test.'}", st='nonsense')
        check('with the sentence added the build goes past that check', c != 0 and 'has no pin note' not in o and "st='nonsense'" in o, o)
    finally:
        shutil.rmtree(T, ignore_errors=True)
    print('pinnote_test.py: %d checks passed, %d failed' % (ok, fail))
    sys.exit(1 if fail else 0)


if __name__ == '__main__':
    main()
