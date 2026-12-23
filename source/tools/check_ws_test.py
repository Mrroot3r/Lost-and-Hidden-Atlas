#!/usr/bin/env python3
"""check.py --workspace: the place lists are checked where a session writes them, before publish.sh has made a branch.

  python3 tools/check_ws_test.py        (from the workspace)

What it guards (December 21, 2026): check.py read a clone and nothing else, so a session saw its mistakes only after
publish.sh had copied its files into the clone and made the branch, and then had to undo that. With --workspace the same
checks run on the workspace's own tools/ and src/.

Nothing here touches the real workspace: its files are linked into a temporary folder and one made-up list is added there.
"""
import os, subprocess, sys, tempfile, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
W0 = os.path.dirname(HERE)
ok = fail = 0


def check(what, cond, more=''):
    global ok, fail
    if cond: ok += 1
    else:
        fail += 1; print('FAIL: ' + what + (('\n      ' + str(more)[-700:]) if more else ''))


BAD = '''from data_b import N
BATCH={'key':'zz_wscheck','label':'a made-up list for a test','added':'2099-01-01 00:00'}
PLACES=[
N('zz-wscheck-test-mill','Made-up mill','Nowhere','alb','industry','ruins',42.5,-73.9,'area','public','walk','zzwrongtag','1850',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-po-sorted','Made-up Post Office','Nowhere','alb','gov','standing',42.51,-73.91,'area','view','drive','','1936',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-po-new','Second Made-up Post Office','Nowhere','alb','gov','standing',42.52,-73.92,'area','view','drive','','1937',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
]
PIN_NOTES={'zz-wscheck-test-mill':'A made-up point for a test.','zz-wscheck-po-sorted':'A made-up point.','zz-wscheck-po-new':'A made-up point.'}
'''
# one of the two made-up post offices has been sorted since it was written: the fact "kind" says so
FACTS = "FACTS={\n 'zz-wscheck-po-sorted':{'kind':('post', 'its name says what it was built as')},\n}\n"


def run(ws, *args):
    p = subprocess.run([sys.executable, os.path.join(ws, 'tools', 'check.py')] + list(args), cwd=ws, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return p.returncode, p.stdout


def main():
    T = tempfile.mkdtemp(prefix='atlas-checkws-test-')
    try:
        ws = os.path.join(T, 'ws'); os.makedirs(os.path.join(ws, 'tools'))
        for f in os.listdir(HERE):
            if os.path.isfile(os.path.join(HERE, f)): os.symlink(os.path.join(HERE, f), os.path.join(ws, 'tools', f))
        for d in ('src', 'build', 'lidar'):
            if os.path.isdir(os.path.join(W0, d)): os.symlink(os.path.join(W0, d), os.path.join(ws, d))
        links = lambda: sorted(d for d in os.listdir(tempfile.gettempdir()) if d.startswith('atlas-check-'))
        before = links()
        c, o = run(ws, '--workspace')
        check('the workspace as it stands is checked, with no clone named', 'place ids' in o and 'errors' in o, o)
        check('it says the lists are the workspace\'s own and what is left for publishing', 'workspace' in o and 'publish' in o, o[-500:])
        check('and it passes there, as the same lists do in a clone', c == 0, o)
        with open(os.path.join(ws, 'tools', 'data_zz_wscheck.py'), 'w') as f: f.write(BAD)
        with open(os.path.join(ws, 'tools', 'facts_zzws.py'), 'w') as f: f.write(FACTS)
        c, o = run(ws, '--workspace')
        # A place whose name reads as another kind is warned about, so that it is written with its kind from the start. Post offices
        # became a kind on December 23, 2026, and the day's own batches had them under 'gov': once the sorting tool has given such a
        # place its kind (the fact "kind", which the build lays over cat), the warning has been answered and is not printed again.
        kindw = [l for l in o.split('\n') if "the name reads as cat='post'" in l]
        check('a new place written as a government building whose name says post office is warned about', any('zz-wscheck-po-new' in l for l in kindw), o[-900:])
        check('and one that has been sorted into its kind since is not', not any('zz-wscheck-po-sorted' in l for l in kindw), kindw)
        check('a mistake in a list that is only in the workspace is found', c != 0 and 'zz-wscheck-test-mill' in o and 'zzwrongtag' in o, o)
        check('the folder of links it works in is cleared away afterwards', links() == before, links())
        check('nothing was written into the workspace beside the made-up list', sorted(os.listdir(ws)) == ['build', 'lidar', 'src', 'tools'] or sorted(os.listdir(ws)) == sorted(d for d in ('build', 'lidar', 'src', 'tools') if os.path.exists(os.path.join(ws, d))), os.listdir(ws))
        c, o = run(ws)
        check('with no clone and no --workspace the message names both ways to run it', c != 0 and '--workspace' in o and '--sources' in o, o)
    finally:
        shutil.rmtree(T, ignore_errors=True)
    print('check_ws_test.py: %d checks passed, %d failed' % (ok, fail))
    sys.exit(1 if fail else 0)


if __name__ == '__main__':
    main()
