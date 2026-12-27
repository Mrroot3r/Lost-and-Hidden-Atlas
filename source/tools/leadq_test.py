#!/usr/bin/env python3
"""tools/leadq.py and tools/leadrule.py: the queue of leads for the scheduled leads job, tried on a made-up repository.

  python3 tools/leadq_test.py

Why the queue exists (December 3, 2026): leads were only worked when a session happened to research the same town. About
2,260 rows waited in LEADS.md, 736 session notes held more, and the video records some 2,000 names marked "not checked".
"""
import os, sys, json, re, subprocess, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.dont_write_bytecode = True
ok_n = [0]; fails = []


def ok(what, cond, more=''):
    ok_n[0] += 1
    if not cond: fails.append(what); print('FAIL: ' + what + (('\n      ' + str(more)[-600:]) if more != '' else ''))


import leadrule as R

# ---- the rules
ok('one lead has one key whatever the capitals and spaces', R.key('Hagaman Mill Dam', 'Hagaman, NY') == R.key(' hagaman  mill dam ', 'HAGAMAN,  NY ') and R.key('Hagaman mill dam', 'Hagaman, NY') != R.key('Hagaman mill dam', 'Amsterdam, NY'))
# start.py "Johnson City, Texas" listed leads in Johnson City, Tennessee: a town's name was matched and the state, written out in full,
# was not looked at (a research pass, December 27, 2026).
ok('a lead that names another state, by its letters or in full, is elsewhere',R.elsewhere('Johnson City, Tennessee','tx') and R.elsewhere('Johnson City, TN','tx') and R.elsewhere('near Johnson City (Washington County), Tennessee','tx'),[R.elsewhere(w,'tx') for w in ('Johnson City, Tennessee','Johnson City, TN')])
ok('one that names the state asked for, or none, is not',not R.elsewhere('Johnson City, Texas','tx') and not R.elsewhere('Johnson City, TX','tx') and not R.elsewhere('Johnson City, on the square','tx') and not R.elsewhere('Virginia, Illinois','il') and not R.elsewhere('Kansas City, Missouri','mo'))
ok('a lead with no state in its words belongs to the state of the note that holds it',R.elsewhere('Johnson City, on the square','tx','tn') and not R.elsewhere('Johnson City, on the square','tx','tx') and not R.elsewhere('Johnson City, on the square','tx',''))
ok('a key is a short word a session can type', re.fullmatch(r'L[0-9a-f]{10}', R.key('A', 'B')) is not None, R.key('A', 'B'))
ok('a row left out on purpose is parked, not a lead to chase', R.parked('Left out on purpose: the tribe asks for no visitors') and R.parked('Nothing known to be left; add only as `gone` if a series wants it') and not R.parked('A second source and a coordinate'))
ok('the owner\'s spots come first, then names from videos, then leads that miss one small thing',
   R.rank(dict(name='Spot 3 (owner, Nov 29)', missing='Everything', src='leads', where='42.1, -73.2')) < R.rank(dict(name='Elks Club', missing='x', src='video 2026.md', where='Springfield, Illinois'))
   < R.rank(dict(name='A mill', missing='A coordinate', src='leads', where='X, NY')) < R.rank(dict(name='A mill', missing='What survives, the owner, access and a second source for all of it', src='leads', where='X, NY')))
ok('a video name he said was gone, or that nobody could put a building to, comes last', R.rank(dict(name='Elks Club building', known='A video named it ("Elks Club"); he said: gone: he believed demolished', src='video x.md', where='X')) == 5 and R.rank(dict(name='an orphans\' home (not identified)', known='he said: not said', src='video x.md', where='X')) == 5 and R.rank(dict(name='Hotel Imperial', known='he said: not said', src='video x.md', where='X')) == 1)
_v = lambda n, known='he said: not said': R.rank(dict(name=n, known=known, src='video x.md', where='X'))
ok('a video name with no building to it comes last: "not named", "which one not known", or only "a hotel"', all(_v(n) == 5 for n in ('a high school, not named', 'an armory', 'a Presbyterian church', 'an old Victoria post office (which one not known)', 'not named further; perhaps a Colt building with domes', 'another high school with the tower')), [(n, _v(n)) for n in ('a high school, not named', 'an armory', 'a Presbyterian church', 'an old Victoria post office (which one not known)', 'not named further; perhaps a Colt building with domes', 'another high school with the tower')])
ok('a name that only says nobody knows which is vague; a real name with "which one not said" after it is still a name',
   all(_v(n) == 5 for n in ('not clear which Presbyterian church', 'unclear which building', 'not clear which')) and all(_v(n) == 1 for n in ('Washburn house, Minneapolis (which one not said)', 'YWCA building, Boston (which one not known)')),
   [(n, _v(n)) for n in ('not clear which Presbyterian church', 'unclear which building', 'Washburn house, Minneapolis (which one not said)', 'YWCA building, Boston (which one not known)')])
ok('a named guess is still a name: a question mark or an initial does not make it vague', all(_v(n) == 1 for n in ('Overholser Opera House?', 'A. T. Stewart store', 'Petroleum Building?', 'Lewis Academy (later a YMCA)', 'Another Chance Mission')), [(n, _v(n)) for n in ('Overholser Opera House?', 'A. T. Stewart store', 'Another Chance Mission')])
def _mk(tag, rank_, i):
    d = dict(key='K%s%d' % (tag, i), name='%s%d' % (tag, i), known='he said: not said', where='X, NY', src='leads', missing='What survives, the owner, access and a second source for all of it', parked=False)
    if rank_ == 0: d['name'] = 'Spot %d (owner, Nov 29)' % i
    if rank_ == 1: d['src'] = 'video x.md'
    if rank_ == 2: d['missing'] = 'A coordinate'
    if rank_ == 3: d['where'] = 'X, NY (42.5000, -73.5000)'
    if rank_ == 5: d['src'] = 'video x.md'; d['name'] = 'a hotel, not named'
    return d
_W = [_mk('v', 1, i) for i in range(1, 9)] + [_mk('s', 2, i) for i in (1, 2, 3)] + [_mk('p', 3, i) for i in (1, 2, 3)] + [_mk('r', 4, 1), _mk('g', 5, 1), _mk('o', 0, 1)]
_n = lambda L_: [l['key'][1:] for l in L_]
ok('a batch is a mix: the owner\'s spots, then in turns two video names, one lead missing one small thing and one with a position',
   _n(R.pick(_W, 12)) == ['o1', 'v1', 'v2', 's1', 'p1', 'v3', 'v4', 's2', 'p2', 'v5', 'v6', 's3'], _n(R.pick(_W, 12)))
ok('when a kind runs out the others carry on; the rest and the vague come after them',
   _n(R.pick(_W, 99)) == ['o1', 'v1', 'v2', 's1', 'p1', 'v3', 'v4', 's2', 'p2', 'v5', 'v6', 's3', 'p3', 'v7', 'v8', 'r1', 'g1'], _n(R.pick(_W, 99)))
ok('a lead whose page failed before comes after every fresh one', _n(R.pick(_W, 99, {'Kv1', 'Ko1'}))[-2:] == ['o1', 'v1'] and _n(R.pick(_W, 3, {'Kv1'})) == ['o1', 'v2', 'v3'], _n(R.pick(_W, 99, {'Kv1', 'Ko1'})))
ok('a lead closed as gone may say when the place was lost and how, at the head of its reason',
   R.lost(('gone', '', 'Old Mill', 'X, NY', 'Lost 1964 demolished. The county history: torn down in 1964 for the bypass')) == (1964, False, 'demolished')
   and R.lost(('gone', '', 'Old Mill', 'X, NY', 'Lost c1930 fire. A marker says it burned about 1930')) == (1930, True, 'fire')
   and R.lost(('gone', '', 'Old Mill', 'X, NY', 'The county history says nothing is left')) is None and R.lost(('nosource', '', 'Old Mill', 'X, NY', 'Lost 1964 demolished. x')) is None)
ok('the words that head it are made in one place', R.lost_head('1964 demolished') == 'Lost 1964 demolished. ' and R.lost_head('1964 exploded') is None and R.lost_head('demolished') is None)
good = ('gone', '', 'Old City Hall', 'Springfield, IL', 'Wikipedia says it was demolished in 1960')
ok('an outcome row is (outcome, place id, name, where, why)', R.row_problem(good) is None and R.row_problem(('added', 'a-mill', 'A mill', 'X, NY', '')) is None)
ok('added and onmap name a place; the others say why', bool(R.row_problem(('added', '', 'A', 'B', ''))) and bool(R.row_problem(('gone', '', 'A', 'B', 'gone'))) and bool(R.row_problem(('finished', '', 'A', 'B', 'a dozen characters at least'))) and bool(R.row_problem(('gone', '', 'A', 'B'))))
ok('a later row says which page failed', R.row_problem(('later', '', 'A', 'B', 'the county page answered 403')) is None and bool(R.row_problem(('later', '', 'A', 'B', 'x'))))

import glob as _g
ok('no tool or test is named like a record file (lead_<four letters>.py), so nothing reads one as data', not [f for f in _g.glob(os.path.join(HERE, 'lead_*.py')) if not re.fullmatch(r'lead_[a-z]{4}\.py', os.path.basename(f))], _g.glob(os.path.join(HERE, 'lead_*.py')))
# ---- a made-up repository and workspace
T = tempfile.mkdtemp(prefix='atlas-leadq-test-'); repo = os.path.join(T, 'repo'); ws = os.path.join(T, 'ws')
os.makedirs(os.path.join(repo, 'notes')); os.makedirs(os.path.join(repo, 'source', 'videos')); os.makedirs(os.path.join(ws, 'tools')); os.makedirs(os.path.join(ws, 'build'))
open(os.path.join(repo, 'LEADS.md'), 'w').write('''# Leads not yet added

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hagaman mill dam | Hagaman, NY (42.97583, -74.15139 per a waterfall site) | A 10-foot dam beside an old mill building | A second source for the mill and the dam, the owner and whether the bank is public |
| Warren powerhouse ruins | Warren, RI | Named in passing | A coordinate |
| Shawnee Indian Cemetery | Shawnee, KS (39.0210, -94.7121) | Register form read | Left out on purpose: a place the tribe declared sacred |
| Stone arch bridge | Smithville, NY (42.5000, -73.5000) | HMdb marker read | Whether it still stands |
''')
open(os.path.join(repo, 'notes', 'wy_shqn.md'), 'w').write('''# Wyoming batch
state: WY

## What this batch is
Six places.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sheridan Flouring Mills | Sheridan, WY (44.7742, -106.9417) | Register 97001533, mill built 1920-21 | The form is a scan with no text |
| Warren powerhouse ruins | Warren, RI | Named in passing | A coordinate |

## Tips
None.
''')
open(os.path.join(repo, 'source', 'videos', '20261120_abc.md'), 'w').write('''# Video: Old World Springfield Illinois

- Address: https://www.youtube.com/watch?v=abc
- Place: Springfield, Illinois
- Worked: 2026-11-29, batch springil_xhfr

| Name as said | Likely name | He said | At | Outcome |
|---|---|---|---|---|
| State armory | Illinois State Arsenal | gone: burned 1934 | 6:16 | gone; the present armory on the same ground was not checked |
| Myers Brothers | Myers Brothers clothiers | not said | 9:23 | not checked |
| Episcopal church | Christ Episcopal Church | not said | 10:25 | added christ-episcopal-church-springfield-il |
| Elks Club | Elks Club building | gone: he believed demolished | 13:07 | not checked |
''')
open(os.path.join(repo, 'source', 'videos', 'README.md'), 'w').write('# Records\n\n| Name as said | Likely name | He said | At | Outcome |\n|---|---|---|---|---|\n| x | y | z | 1:00 | not checked |\n')
json.dump([dict(id='smithville-stone-arch-bridge', name='Smithville Stone Arch Bridge', town='Smithville', st='standing', cat='landmark', lat=42.5001, lon=-73.5001),
           dict(id='a-new-mill', name='Sheridan Flouring Mills', town='Sheridan', st='standing', cat='industry', lat=44.7742, lon=-106.9417)], open(os.path.join(ws, 'build', 'sites.json'), 'w'))
open(os.path.join(ws, '.repo'), 'w').write(repo)
for f in ('steady.py', 'leadq.py', 'leadrule.py', 'lookrule.py', 'factrule.py'): shutil.copy(os.path.join(HERE, f), os.path.join(ws, 'tools'))


def run(*a):
    p = subprocess.run([sys.executable, os.path.join(ws, 'tools', 'leadq.py')] + list(a), capture_output=True, text=True, cwd=ws); return p.returncode, p.stdout + p.stderr


try:
    G = R.gather(repo); names = sorted(l['name'] for l in G)
    ok('leads come from the list, the notes and the video records; one written twice is one lead; a video\'s "gone" and "added" rows and its README are not leads',
       names == ['Elks Club building', 'Hagaman mill dam', 'Myers Brothers clothiers', 'Shawnee Indian Cemetery', 'Sheridan Flouring Mills', 'Stone arch bridge', 'Warren powerhouse ruins'], names)
    by = {l['name']: l for l in G}
    ok('a video lead carries its town and that a video is only a tip', by['Myers Brothers clothiers']['where'] == 'Springfield, Illinois' and 'video' in by['Myers Brothers clothiers']['src'] and 'tip' in by['Myers Brothers clothiers']['missing'].lower(), by['Myers Brothers clothiers'])
    ok('a lead says where it was written down', by['Sheridan Flouring Mills']['src'] == 'note wy_shqn' and by['Hagaman mill dam']['src'] == 'leads')

    c, o = run()
    ok('with no arguments it counts what waits and what is parked', c == 0 and re.search(r'\b6 lead', o) is not None and re.search(r'\b1 .*parked', o) is not None, o)
    c, o = run('next', '9')
    ok('next hands out the leads that wait, never a parked one', c == 0 and all(n in o for n in ('Hagaman mill dam', 'Warren powerhouse ruins', 'Sheridan Flouring Mills', 'Myers Brothers clothiers')) and 'Shawnee' not in o, o)
    ok('a named video lead leads the batch, and the video name he said was gone comes last', o.find('Myers Brothers') < min(o.find(x) for x in ('Warren powerhouse', 'Hagaman mill dam', 'Sheridan Flouring', 'Stone arch bridge')) and o.find('Elks Club') > max(o.find(x) for x in ('Warren powerhouse', 'Hagaman mill dam', 'Sheridan Flouring', 'Stone arch bridge')), o)
    ok('each lead shows its key, what is known, what is missing and where it was written', all(x in o for x in (by['Hagaman mill dam']['key'], 'A 10-foot dam beside an old mill building', 'A second source for the mill', 'note wy_shqn')), o)
    ok('a lead that sits on a place already on the map says so', re.search(r'Stone arch bridge.*?on the map.*?smithville-stone-arch-bridge', o, re.S) is not None and re.search(r'Sheridan Flouring Mills.*?on the map.*?a-new-mill', o, re.S) is not None, o)

    k = lambda n: by[n]['key']
    c, o = run('done', k('Stone arch bridge'), 'onmap', 'smithville-stone-arch-bridge')
    fs = [f for f in os.listdir(os.path.join(ws, 'tools')) if re.fullmatch(r'lead_[a-z]{4}\.py', f)]
    ok('done records an outcome in this workspace\'s own file', c == 0 and len(fs) == 1 and "'onmap'" in open(os.path.join(ws, 'tools', fs[0])).read(), o)
    c, o = run('done', k('Sheridan Flouring Mills'), 'added', 'no-such-place'); ok('added needs a real place id', c != 0, o)
    c, o = run('done', k('Sheridan Flouring Mills'), 'added', 'a-new-mill'); ok('added with the new place\'s id is taken', c == 0, o)
    c, o = run('done', k('Elks Club building'), 'gone', 'Wikipedia says the Elks Club was demolished in 1971'); ok('gone says what was read', c == 0, o)
    c, o = run('done', k('Elks Club building'), 'gone', 'x'); ok('a why of one letter is refused', c != 0, o)
    c, o = run('done', 'L0000000000', 'gone', 'Wikipedia says it was demolished long ago'); ok('a key that is no lead is refused', c != 0, o)
    c, o = run('done', k('Warren powerhouse ruins'), 'nosource', 'The town page answered 403 and nothing else was read')
    ok('a page that would not open does not close a lead: done refuses and names the other command', c != 0 and 'leadq.py later' in o, o)
    c, o = run('later', k('Warren powerhouse ruins'), 'The town page answered 403; no other source found'); ok('later records the failed page', c == 0 and 'again' in o, o)
    c, o = run('next', '9')
    ok('closed leads are not handed out again; the one whose page failed is, last, with what failed', c == 0 and 'Stone arch bridge' not in o and 'Sheridan Flouring' not in o and 'Elks Club' not in o and 'tried before' in o and o.find('Hagaman mill dam') < o.find('Warren powerhouse'), o)
    open(os.path.join(ws, 'tools', '.lead_key'), 'w').write('zzzz')
    c, o = run('later', k('Warren powerhouse ruins'), 'The town page timed out again')
    ok('a second failure by another session rests the lead', c == 0 and 'not be handed out' in o and 'Warren powerhouse' not in run('next', '9')[1], o)
    c, o = run(); ok('the count follows', c == 0 and re.search(r'\b2 lead', o) is not None, o)
    import lookrule as L
    FR = L.read(os.path.join(ws, 'tools', 'lead_*.py'), 'LEAD')
    ok('the rule module counts the same from the files', len(R.waiting(G, FR)) == 2 and sorted(l['name'] for l in R.waiting(G, FR)) == ['Hagaman mill dam', 'Myers Brothers clothiers'], [l['name'] for l in R.waiting(G, FR)])
    ok('every recorded row passes the check', all(R.row_problem(v) is None for f, d in FR for v in d.values()), [(k2, R.row_problem(v)) for f, d in FR for k2, v in d.items() if R.row_problem(v)])
    ok('closed leads can be listed for the briefing to hide', R.closed(FR) >= {k('Stone arch bridge'), k('Sheridan Flouring Mills'), k('Elks Club building')} and k('Hagaman mill dam') not in R.closed(FR))
    c, o = run('list'); ok('list shows what was recorded', c == 0 and 'onmap' in o and 'Elks Club' in o, o)
    c, o = run('done', k('Myers Brothers clothiers'), 'gone', 'Read the city history: the store came down for the bank', '--lost', '1938 exploded'); ok('a --lost that cannot be read is refused, and names how to write it', c != 0 and 'demolished' in o, o)
    c, o = run('done', k('Myers Brothers clothiers'), 'nosource', 'Nothing that was read names the building at all', '--lost', '1938 fire'); ok('--lost goes only with gone', c != 0, o)
    c, o = run('done', k('Hagaman mill dam'), 'gone', 'The town history: the dam went out in the flood of 1938', '--lost', '1938 flood')
    rw = [v for f, d in L.read(os.path.join(ws, 'tools', 'lead_*.py'), 'LEAD') for k2, v in d.items() if k2 == k('Hagaman mill dam')]
    ok('gone with --lost keeps the year and how at the head of the reason', c == 0 and len(rw) == 1 and R.lost(rw[0]) == (1938, False, 'flood') and R.row_problem(rw[0]) is None and 'flood of 1938' in rw[0][4], (o, rw))
finally:
    shutil.rmtree(T, ignore_errors=True)
print('%d FAILED' % len(fails) if fails else 'leadq test: %d checks passed' % ok_n[0]); sys.exit(1 if fails else 0)
