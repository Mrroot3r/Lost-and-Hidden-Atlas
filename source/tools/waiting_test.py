#!/usr/bin/env python3
"""tools/waiting.py: how much each scheduled job still has to do, and the word it gives a job before it sets up.

  python3 tools/waiting_test.py        from the workspace, after a build

Why it exists (December 1, 2026): the pictures job had 11 places left of 11,115 and the videos job had no town video left,
and both went on starting every hour, doing their whole setup and finding nothing. Nobody was told.
"""
import os, sys, json, re, subprocess, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.dont_write_bytecode = True; os.chdir(W)
ok = fail = 0


def check(what, cond, more=''):
    global ok, fail
    if cond: ok += 1
    else:
        fail += 1; print('FAIL: ' + what + (('\n      ' + str(more)[-500:]) if more else ''))


def run(cmd, cwd=W):
    p = subprocess.run(cmd, shell=True, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return p.returncode, p.stdout


import waiting as Q

# --- the word a job gets
q = {'v': 1, 'jobs': {'pictures': 11, 'brick': 4176, 'videos': 0, 'hours': Q.FLOOR['hours']}}
go, line = Q.verdict(q, 'pictures')
check('a job under its floor is told to stop', go is False and line.startswith('STOP:') and '11' in line, line)
check('the stop line says what to do', 'do not set up' in line.lower() and 'one line' in line.lower(), line)
go, line = Q.verdict(q, 'brick')
check('a job with plenty is told to go', go is True and line.startswith('GO:') and '4176' in line, line)
go, line = Q.verdict(q, 'videos')
check('a job with nothing is told to stop', go is False and line.startswith('STOP:'), line)
go, line = Q.verdict(q, 'hours')
check('a job exactly at its floor goes', go is True, line)
go, line = Q.verdict(q, 'dates')
check('a job the file does not count goes (never stop on a missing number)', go is True and line.startswith('GO:'), line)
go, line = Q.verdict(None, 'pictures')
check('no file at all: go', go is True and line.startswith('GO:'), line)
go, line = Q.verdict(q, 'no-such-job')
check('a job name nobody knows goes, and says so', go is True and 'no-such-job' in line, line)
check('every job has a floor', set(Q.FLOOR) == {'pictures', 'brick', 'dates', 'architects', 'hours', 'videos', 'leads', 'oldviews', 'later', 'trails'}, Q.FLOOR)

# --- asked from a clone, before any setup: the script and the built file only
T = tempfile.mkdtemp(prefix='atlas-waiting-test-')
try:
    os.makedirs(os.path.join(T, 'source', 'tools')); os.makedirs(os.path.join(T, 'data'))
    shutil.copy(os.path.join(HERE, 'waiting.py'), os.path.join(T, 'source', 'tools', 'waiting.py'))
    json.dump(q, open(os.path.join(T, 'data', 'waiting.json'), 'w'))
    c, o = run('python3 source/tools/waiting.py check pictures', cwd=T)
    check('check in a clone: stop, with a clean exit', c == 0 and o.startswith('STOP:'), o)
    c, o = run('python3 source/tools/waiting.py check brick', cwd=T)
    check('check in a clone: go', c == 0 and o.startswith('GO:'), o)
    os.remove(os.path.join(T, 'data', 'waiting.json'))
    c, o = run('python3 source/tools/waiting.py check pictures', cwd=T)
    check('check in a clone with no file: go', c == 0 and o.startswith('GO:'), o)
    open(os.path.join(T, 'data', 'waiting.json'), 'w').write('{not json')
    c, o = run('python3 source/tools/waiting.py check pictures', cwd=T)
    check('check with a broken file: go', c == 0 and o.startswith('GO:'), o)
finally:
    shutil.rmtree(T, ignore_errors=True)

# --- the counts are the jobs' own counts (this workspace, as built)
if os.path.exists('build/sites.json'):
    n = Q.counts(W)
    c, o = run('python3 tools/brick.py'); m = re.search(r'^\s*all\s+\d+\s+\d+\s+\d+\s+(\d+)', o, re.M)
    check('brick: the count the brick tool prints', bool(m) and n.get('brick') == int(m.group(1)), (n.get('brick'), o[-200:]))
    c, o = run('python3 tools/built.py next 1'); m = re.match(r'(\d+) place', o)
    check('dates: the count the dates tool prints', bool(m) and n.get('dates') == int(m.group(1)), (n.get('dates'), o[:80]))
    c, o = run('python3 tools/archs.py next 1'); m = re.match(r'(\d+) place', o)
    check('architects: the count the architects tool prints', bool(m) and n.get('architects') == int(m.group(1)), (n.get('architects'), o[:80]))
    c, o = run('python3 tools/hours.py'); m = re.search(r'^\s*all\s+\d+\s+(\d+)\s+\|\s+\d+\s+(\d+)', o, re.M)
    check('hours: the count the hours tool prints', bool(m) and n.get('hours') == int(m.group(1)) + int(m.group(2)), (n.get('hours'), o[-120:]))
    import photo_find as P
    import loc_find as LF; _S = json.load(open('build/sites.json', encoding='utf-8')); _have, _pics = LF._state(_S)
    _q = json.load(open('tools/loc_queue.json')).get('q') if os.path.exists('tools/loc_queue.json') else {}
    check('pictures: the places the picture finder would hand out, and the ones the Library of Congress has candidates for', n.get('pictures') == len(P._waiting(_S)) + LF.waiting(_S, _have, _pics, _q), (n.get('pictures'), len(P._waiting(_S)), LF.waiting(_S, _have, _pics, _q)))
    c, o = run('python3 tools/leadq.py'); m = re.match(r'(\d+) lead', o)
    check('leads: the count the leads queue prints', (n.get('leads') is None and not os.path.exists('.repo')) or (bool(m) and n.get('leads') == int(m.group(1))), (n.get('leads'), o[:80]))
    c, o = run('python3 tools/oldview.py'); m = re.search(r'(\d+) wait\.', o)
    check('oldviews: the count the old-view tool prints', bool(m) and n.get('oldviews') == int(m.group(1)), (n.get('oldviews'), o[:120]))
    c1, o1 = run('python3 tools/built.py next 1 --tried'); c2, o2 = run('python3 tools/archs.py next 1 --tried'); m1 = re.match(r'(\d+) place', o1); m2 = re.match(r'(\d+) place', o2)
    check('later: the places behind a shut page, dates and architects together', bool(m1 and m2) and n.get('later') == int(m1.group(1)) + int(m2.group(1)), (n.get('later'), o1[:60], o2[:60]))
    c, o = run('python3 tools/facts.py hikes 1'); m = re.match(r'(\d+) hike', o)      # the trails job, through the owner's Chrome (PROMPTS.md, job 15; on a schedule since December 22, 2026)
    check('trails: the count the hikes list prints', bool(m) and n.get('trails') == int(m.group(1)), (n.get('trails'), o[:80]))
    check('videos: counted when the clone is known, a whole number', (n.get('videos') is None) or (isinstance(n['videos'], int) and n['videos'] >= 0), n.get('videos'))
    # and the build publishes them
    f = 'dist/web/data/waiting.json'
    if os.path.exists('dist/web/index.html'):
        check('the build writes data/waiting.json', os.path.exists(f))
        if os.path.exists(f):
            j = json.load(open(f))
            check('the published file holds the counts and the floors', j.get('v') == 1 and set(j.get('jobs', {})) >= {'pictures', 'brick', 'dates', 'architects', 'hours'} and j.get('floor') == Q.FLOOR, j)
            check('the published file names nothing but numbers', all(isinstance(x, int) for x in j['jobs'].values()), j['jobs'])
else:
    print('(no build in this workspace: the counts were not compared)')

print('waiting_test.py: %d checks passed, %d failed' % (ok, fail))
sys.exit(1 if fail else 0)
