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
# ---- EXAMPLE (new_batch.py): one entry with every part named, left in by mistake
# N('zz-wscheck-example','Old Mill','Nowhere','alb','mill','ruins',42.6,-73.9,'exact','open','walk','','1840s','a','b','c','d',[]),
# ---- END OF EXAMPLE
N('zz-wscheck-test-mill','Made-up mill','Nowhere','alb','industry','ruins',42.5,-73.9,'area','public','walk','zzwrongtag','1850',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-po-sorted','Made-up Post Office','Nowhere','alb','gov','standing',42.51,-73.91,'area','view','drive','','1936',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-po-new','Second Made-up Post Office','Nowhere','alb','gov','standing',42.52,-73.92,'area','view','drive','','1937',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-late','Made-up Diner','Nowhere','alb','landmark','standing',42.53,-73.93,'area','view','drive','','1953',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-late-ok','Made-up Stone Chapel','Nowhere','alb','worship','standing',42.54,-73.94,'area','view','drive','','1950',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-late-tower','Made-up Mountain fire tower','Nowhere','alb','landmark','standing',42.55,-73.95,'area','view','drive','','1958',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-late-ruin','Made-up ski area','Nowhere','alb','amuse','ruins',42.56,-73.96,'area','view','drive','','1962–1980',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-off','Made-up Motel','Nowhere','alb','hotel','standing',42.58,-73.98,'area','view','drive','','1952',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-again','Made-up Motel','Nowhere','alb','hotel','standing',42.58,-73.98,'area','view','drive','','1952',
  'A made-up place.','Nothing.','A test.','Nowhere.',[]),
N('zz-wscheck-near','Made-up Folly','Nowhere','alb','landmark','standing',42.59,-73.99,'area','view','drive','','1890',
  'A made-up place.','Nothing.','A test.','Nowhere.',[],stars=2),
N('zz-wscheck-pct','Made-up Synagogue','Nowhere','alb','synagogue','standing',42.61,-73.97,'area','view','drive','','1890',
  'A made-up place.','Nothing.','A test.','Nowhere.',[['Wikipedia: BNai X','https://en.wikipedia.org/wiki/B%2527Nai_X']],stars=2,brick='?'),
N('zz-wscheck-pctq','Made-up Covered Bridge','Nowhere','alb','cbridge','standing',42.612,-73.972,'area','view','drive','','1880',
  'A made-up place.','Nothing.','A test.','Nowhere.',[['A bridge list row','https://example.org/rest/query?where=NAME+LIKE+%27%2518%25%27']],stars=2,brick='?'),
N('zz-wscheck-old-site','Made-up Light','Nowhere','alb','light','standing',42.57,-73.97,'area','view','drive','','1986 rebuild; station from 1784',
  'A made-up place.','Nothing.','A test.','Nowhere. Ask at info(AT)made-up-museum.org.',[]),
N('zz-wscheck-star-ok','Made-up Grange Hall','Nowhere','alb','civic','standing',42.61,-73.81,'area','view','drive','','1890',
  'A made-up place.','Nothing.','A test.','Nowhere.',[],stars=3),
N('zz-wscheck-star-bad','Made-up Tannery','Nowhere','alb','industry','ruins',42.62,-73.82,'area','view','drive','','1890',
  'A made-up place.','Nothing.','A test.','Nowhere.',[],stars=7),
N('zz-wscheck-star-five','Made-up Castle','Nowhere','alb','mansion','ruins',42.63,-73.83,'area','view','drive','','1890',
  'A made-up place.','Nothing.','A test.','Nowhere.',[],stars=5),
N('zz-wscheck-conf-word','Made-up Depot','Nowhere','alb','rail','standing',42.64,-73.84,'area','view','drive','','1890',
  'A made-up place.','Nothing.','A test.','Nowhere.',[],conf='verified'),
N('zz-wscheck-conf-mixed','Made-up Freight House','Nowhere','alb','rail','standing',42.65,-73.85,'area','view','drive','','1890',
  'A made-up place.','Nothing.','A test.','Nowhere.',[],conf='mixed'),
]
PIN_NOTES={'zz-wscheck-test-mill':'A made-up point for a test.','zz-wscheck-po-sorted':'A made-up point.','zz-wscheck-po-new':'A made-up point.',
 'zz-wscheck-off':'A made-up point.','zz-wscheck-again':'A made-up point.', 'zz-wscheck-late':'A made-up point.','zz-wscheck-late-ok':'A made-up point.','zz-wscheck-late-tower':'A made-up point.','zz-wscheck-late-ruin':'A made-up point.','zz-wscheck-old-site':'A made-up point. Looked at with standing.py as Made-up Light@42.61234,-73.71234 beside it.','zz-wscheck-pctq':'A made-up point.','zz-wscheck-pct':'A made-up point.','zz-wscheck-near':'A made-up point.',
 'zz-wscheck-star-ok':'A made-up point.','zz-wscheck-star-bad':'A made-up point.','zz-wscheck-star-five':'A made-up point.',
 'zz-wscheck-conf-word':'A made-up point.','zz-wscheck-conf-mixed':'A made-up point.'}
'''
# one of the two made-up post offices has been sorted since it was written: the fact "kind" says so
FACTS = "FACTS={\n 'zz-wscheck-po-sorted':{'kind':('post', 'its name says what it was built as')},\n 'zz-wscheck-off':{'off':('late', 'A test: a motel of 1952, after the year line')},\n 'zz-wscheck-near':{'off':('nearmiss', 'A test: an old folly that is an odd fit, written up and taken off in the same batch')},\n}\n"


def run(ws, *args, **env):
    p = subprocess.run([sys.executable, os.path.join(ws, 'tools', 'check.py')] + list(args), cwd=ws, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=dict(os.environ, **env))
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
        # The build's own check of an entry's tags (tools/build_sites.py). It is tried in a folder of its own with an empty build/, so nothing
        # can reach the real one. Tags joined by a space were called "years" (December 27, 2026).
        ws2 = os.path.join(T, 'ws2'); os.makedirs(os.path.join(ws2, 'tools')); os.makedirs(os.path.join(ws2, 'build'))
        for f in os.listdir(HERE):
            if os.path.isfile(os.path.join(HERE, f)): os.symlink(os.path.join(HERE, f), os.path.join(ws2, 'tools', f))
        with open(os.path.join(ws2, 'tools', 'data_aaa_wstags.py'), 'w') as f: f.write("from data_b import N\nBATCH={'key':'aaa_wstags','label':'a made-up list for a test','added':'2099-01-01 00:00'}\nPLACES=[\nN('zz-wstags-one','Made-up Depot','Nowhere','alb','rail','standing',42.5,-73.9,'area','view','drive','stations towers','1890',\n  'A made-up place.','Nothing.','A test.','Nowhere.',[]),\n]\nPIN_NOTES={'zz-wstags-one':'A made-up point.'}\n")
        p2 = subprocess.run([sys.executable, os.path.join(ws2, 'tools', 'build_sites.py')], cwd=ws2, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=600)
        check('tags joined by a space stop the build with what to write, and are not called years', p2.returncode != 0 and 'zz-wstags-one' in p2.stdout and 'comma' in p2.stdout and 'looks like years' not in p2.stdout, p2.stdout[-500:])
        with open(os.path.join(ws, 'tools', 'data_zz_wscheck.py'), 'w') as f: f.write(BAD.replace('(AT)', '@'))      # the address is put together here: written out in this file it would itself be refused
        with open(os.path.join(ws, 'tools', 'facts_zzws.py'), 'w') as f: f.write(FACTS)
        c, o = run(ws, '--workspace')
        # A point is written name@lat,lon for pincheck.py and standing.py: that is no email address, and a real one still is (December 28, 2026)
        _mail = [l for l in o.split('\n') if 'email address' in l]
        check('a point written name@lat,lon is not taken for an email address (a number is no mail domain)', not any('42.61234' in l for l in _mail), _mail[:3])
        check('an email address in a list is still refused', any('made-up-museum.org' in l for l in _mail), _mail[:3])
        # A place whose name reads as another kind is warned about, so that it is written with its kind from the start. Post offices
        # became a kind on December 23, 2026, and the day's own batches had them under 'gov': once the sorting tool has given such a
        # place its kind (the fact "kind", which the build lays over cat), the warning has been answered and is not printed again.
        kindw = [l for l in o.split('\n') if "the name reads as cat='post'" in l]
        check('a new place written as a government building whose name says post office is warned about', any('zz-wscheck-po-new' in l for l in kindw), o[-900:])
        check('and one that has been sorted into its kind since is not', not any('zz-wscheck-po-sorted' in l for l in kindw), kindw)
        # The year line (December 23, 2026; tools/agerule.py): a new standing place whose every date is after 1945 is warned about,
        # unless it is a fire tower or a covered bridge, or what is left of something; one somebody has looked at and recorded as a
        # late building in an old style is not warned about again.
        latew = [l for l in o.split('\n') if 'after 1945' in l]
        check('a new standing place of 1953 is warned about', any('zz-wscheck-late:' in l for l in latew), o[-1200:])
        check('a fire tower, a ruin and a rebuilt light on an old station are not', not any(x in l for l in latew for x in ('zz-wscheck-late-tower', 'zz-wscheck-late-ruin', 'zz-wscheck-old-site')), latew)
        # A place taken off the map (the fact "off": tools/off.py) keeps its entry, so a second entry on the same spot is still
        # refused, and the line says why: it was taken off, and is not to be added again.
        again = [l for l in o.split('\n') if 'zz-wscheck-again' in l and 'zz-wscheck-off' in l]
        check('a new entry on the spot of a place that was taken off is refused, and the line says it was taken off', any('taken off the map' in l for l in again), again or o[-900:])
        # A near miss (December 26, 2026) is written up and taken off in the same batch: the new entry and its fact "off" arrive together.
        near = [l for l in o.split('\n') if 'nearmiss' in l or 'facts_zzws' in l or ('zz-wscheck-near' in l and ('after 1945' in l or 'off the map' in l))]
        check('a new entry and the fact that takes it off as a near miss arrive in one batch without a word', not near, near)
        check('a link whose address was encoded twice (%25 in it) is warned about, with what to write', any('zz-wscheck-pct' in l and '%25' in l and 'twice' in l for l in o.split('\n')), [l for l in o.split('\n') if 'zz-wscheck-pct' in l])
        check('a query that holds %25 honestly is not', not any('zz-wscheck-pctq' in l and 'twice' in l for l in o.split('\n')), [l for l in o.split('\n') if 'zz-wscheck-pctq' in l])
        check('a list that still holds new_batch.py\'s example entry is told to delete it', any('data_zz_wscheck' in l and 'example entry' in l and 'delete' in l for l in o.split('\n')), [l for l in o.split('\n') if 'example' in l][:3])
        check('a place that is off already is not warned about for its date', not any('zz-wscheck-off:' in l for l in latew), latew)
        okf = os.path.join(T, 'ok.json')
        with open(okf, 'w') as f: f.write('{"zz-wscheck-late-ok": "old style: a stone chapel in the Gothic manner, says the nomination"}')
        check('a late place nobody has spoken for is warned about', any('zz-wscheck-late-ok:' in l for l in latew), latew)
        c2, o2 = run(ws, '--workspace', CHECKED_OK=okf)
        late2 = [l for l in o2.split('\n') if 'after 1945' in l]
        check('and one recorded as a late building in an old style is not warned about again', not any('zz-wscheck-late-ok:' in l for l in late2) and any('zz-wscheck-late:' in l for l in late2), late2)
        # Stars (December 25, 2026; tools/starrule.py): how exciting a place is to find, 1 to 5. A new place that gives none is
        # warned about, because the session that read about it judges better than the build's first guess; one that is not 1 to 5
        # is refused, and so is a 5 that does not say why.
        starw = [l for l in o.split('\n') if 'no stars=' in l]
        check('a new place that gives no stars= is warned about, and the line says the scale', any('zz-wscheck-late-tower:' in l and '1 to 5' in l for l in starw), starw[:2] or o[-900:])
        check('and one that gives them is not', not any('zz-wscheck-star-ok:' in l or 'zz-wscheck-star-five:' in l for l in starw), starw)
        check('stars=7 is refused', any('zz-wscheck-star-bad:' in l and 'stars=' in l and '1 to 5' in l for l in o.split('\n')) and c != 0, [l for l in o.split('\n') if 'star-bad' in l])
        check('a 5 that does not say why is refused', any('zz-wscheck-star-five:' in l and 'starsw' in l for l in o.split('\n')), [l for l in o.split('\n') if 'star-five' in l])
        # conf= says how far an entry is sourced: empty when it is, 'mixed' or 'lead' otherwise (GUIDE.md section 4). 'verified' is what
        # empty means, and check.py took it without a word (the Schoharie County pass, December 26, 2026; fifty entries had it by
        # then). It does no harm, so it is a warning and not a refusal: leave the field out.
        confw = [l for l in o.split('\n') if "conf='verified'" in l]
        check("a new place that writes conf='verified' is warned about, and the line says to leave it empty", any('zz-wscheck-conf-word:' in l and 'empty' in l for l in confw), confw[:2] or o[-600:])
        check("and one that says 'mixed' is not", not any('zz-wscheck-conf-mixed:' in l and 'leave conf empty' in l for l in o.split('\n')) and any('leave conf empty' in l for l in confw), [l for l in o.split('\n') if 'conf-mixed' in l and 'leave conf' in l])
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
