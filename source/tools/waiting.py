#!/usr/bin/env python3
"""How much each scheduled job still has to do, and the word a job gets before it sets up.

   python3 source/tools/waiting.py check <job>    in a clone, BEFORE setup.sh and before reading the guide: prints one line,
                                                  "GO: ..." or "STOP: ...". On STOP the session writes that line and ends.
   python3 tools/waiting.py                       in the workspace: the counts as this workspace has them

<job> is one of: pictures, brick, dates, architects, hours, videos, leads, oldviews, later, trails.

The site build writes the counts to data/waiting.json (tools/make.py), so they are in every clone and on the site, and a
job can ask without setting anything up. Until December 1, 2026 a job found out it had nothing to do only after cloning,
reading the guide and building: the pictures job, with 11 places left of 11,115, and the videos job, with no town video
left, both started every hour for days and found nothing, and nobody was told.

A count is what the job's own tool would hand out (tools/waiting_test.py compares them). FLOOR is the fewest that make a
run worth its setup. When the file is missing, broken or silent about a job, the answer is GO: a job is never stopped on a
number nobody has.
"""
import sys, os, json, glob, ast, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.dont_write_bytecode = True

FLOOR = {'pictures': 20, 'brick': 20, 'dates': 20, 'architects': 20, 'hours': 15, 'videos': 1, 'leads': 20, 'oldviews': 8, 'later': 20, 'trails': 8}
WHAT = {'pictures': 'place(s) with no picture', 'brick': 'place(s) nobody has looked at for brick', 'dates': 'place(s) with no build dates',
        'architects': 'place(s) that name no architect or builder', 'hours': 'place(s) that take visitors and give no hours',
        'videos': 'town video(s) nobody has worked', 'leads': 'lead(s) nobody has finished',
        'oldviews': 'town(s) nobody has looked at for an old view', 'later': 'place(s) behind a page that would not open',
        'trails': 'hike(s) with no trail length that nobody has looked at'}


def verdict(q, job):
    """(go, the line to print) for a job, from the published counts (None when there is no file)"""
    if job not in FLOOR: return True, 'GO: "%s" is not a job this file counts (it knows: %s), so carry on.' % (job, ', '.join(sorted(FLOOR)))
    n = ((q or {}).get('jobs') or {}).get(job)
    if not isinstance(n, int): return True, 'GO: no count on file for the %s job, so carry on.' % job
    if n >= FLOOR[job]: return True, 'GO: %d %s wait for the %s job.' % (n, WHAT[job], job)
    return False, ('STOP: only %d %s wait for the %s job, and a run needs %d to be worth its setup. Do not set up, read further, '
                   'build or open a pull request: write this one line as your whole report and end the session.' % (n, WHAT[job], job, FLOOR[job]))


ASKS_COMMONS = ('oldviews', 'pictures')      # the jobs whose every step is a question to Wikimedia Commons


def _commons_ask():
    """One small question to Commons, not logged in: ('ok', 0), or ('busy', the seconds it says to wait)."""
    import photo_find as P
    r = P.new_session().get(P.API, params=dict(action='query', meta='siteinfo', siprop='general', format='json', formatversion='2'), timeout=40)
    if r.status_code == 200 and not P.refused(r.json()): return 'ok', 0
    ra = str(r.headers.get('Retry-After') or '').strip()
    return 'busy', int(ra) if ra.isdigit() else 0


def commons(job, login=None, ask=None, sleep=None):
    """(go, words) for a job that asks Wikimedia Commons; (True, '') for a job that does not.

    Since 2026 Wikimedia gives each network address a small allowance of questions a minute, and a cloud session shares its
    address with every other session on it. On December 22, 2026 fourteen of fourteen questions from such a session were
    refused, and the old-views job had started three times a day for three days and stopped each time after "three refusals
    in a row", its whole setup done. Logged in, the tool has an allowance of its own (tools/photo_find.py logs in by itself
    when ATLAS_COMMONS_TOKEN, or ATLAS_COMMONS_USER and ATLAS_COMMONS_PASS, is set, and waits when Wikimedia makes it), so with a login the job goes
    and nothing is asked here. With none, one small question is asked, three times at most, waiting as long as each refusal
    says (20 to 45 seconds): answered, the job goes; refused every time, it stops, and the line says why. A check that cannot ask (no network,
    nothing installed yet) never stops a job."""
    if job not in ASKS_COMMONS: return True, ''
    if login is None:      # read here, not through photo_find.login_set(): this check also runs from a bare copy, before setup
        e = lambda k: os.environ.get(k, '').strip()
        login = bool(e('ATLAS_COMMONS_TOKEN') or (e('ATLAS_COMMONS_USER') and e('ATLAS_COMMONS_PASS')))
    if login: return True, 'A Commons login is set in this environment, so the tool has its own allowance at Wikimedia.'
    import time
    ask = ask or _commons_ask; sleep = sleep or time.sleep; waited = 0; tries = 3
    try:
        for k in range(tries):
            how, ra = ask()
            if how == 'ok': return True, 'No Commons login is set in this environment; Wikimedia is answering this network for now.'
            if k < tries - 1: w = min(45, max(20, ra + 1)); waited += w; sleep(w)      # as long as it says, 20 s at least so the three are not asked in one bad moment, 45 at most so the check ends inside two minutes
    except Exception:
        return True, ''
    return False, ('STOP: Wikimedia answered "too many requests" to %d of %d small questions over about %d seconds, and no Commons login is set in this environment '
                   '(ATLAS_COMMONS_TOKEN, or ATLAS_COMMONS_USER and ATLAS_COMMONS_PASS), so the %s job could look nothing up. A cloud session shares its address\'s allowance at Wikimedia with '
                   'every other session on that address; logged in, the tool has its own. Do not set up, read further, build or open a pull request: write this one '
                   'line as your whole report and end the session.' % (tries, tries, waited, job))


def word(q, job, login=None, ask=None, sleep=None):
    """The one line `check <job>` prints: the count's verdict, and for a job that asks Wikimedia, whether Wikimedia is answering."""
    go, line = verdict(q, job)
    if not go: return line
    go2, more = commons(job, login=login, ask=ask, sleep=sleep)
    if not go2: return more
    return line + (' ' + more if more else '')


def counts(W, repo=None):
    """{job: how many wait}, worked out in the workspace W from its build/sites.json. A job that cannot be counted is left out."""
    here = os.getcwd(); os.chdir(W); n = {}
    try:
        S = json.load(open('build/sites.json', encoding='utf-8'))
        def lm(s): return s['id'].startswith('lm-')
        def tryit(job, fn):
            try: n[job] = int(fn())
            except Exception as ex: sys.stderr.write('waiting.py: the %s job could not be counted (%s)\n' % (job, str(ex)[:120]))
        def brick():      # brick.py waiting(): nobody has an answer, and nobody has looked and found no picture can settle it
            import brickrule as B; park = B.parked(B.read('tools'))
            return sum(1 for s in S if s['st'] in ('standing', 'ruins', 'traces') and 'bk' not in s and not lm(s) and s['id'] not in park)
        tryit('brick', brick)
        def dates():
            import builtrule as R, lookrule as L; return len(R.waiting(S, L.read('tools/built_*.py', 'BUILT')))      # a place whose page failed once waits again
        tryit('dates', dates)
        def archs():
            import archrule as A, lookrule as L; return len(A.waiting(S, L.read('tools/archs_*.py', 'ARCH')))
        tryit('architects', archs)
        def later():      # behind a page that would not open, however often tried: the job that reads through the owner's own browser (PROMPTS.md, job 13)
            import builtrule as R, archrule as A, lookrule as L; return len(R.tried(S, L.read('tools/built_*.py', 'BUILT'))) + len(A.tried(S, L.read('tools/archs_*.py', 'ARCH')))
        tryit('later', later)
        def trails():      # facts.py hikes: a hike with no trail length on file that nobody has looked at and recorded as such (trail_look)
            import factrule as F, lookrule as L; M = F.merge(L.read(os.path.join('tools', 'facts_*.py'), 'FACTS'))
            return sum(1 for s in S if s.get('eff') == 'hike' and not (M.get(s['id']) or {}).get('trail_len') and not (M.get(s['id']) or {}).get('trail_look'))
        tryit('trails', trails)
        def hours():      # hours.py is a script with no importable part: its own table is read (the last line, "all")
            o = subprocess.run([sys.executable, 'tools/hours.py'], capture_output=True, text=True, timeout=120).stdout
            m = re.search(r'^\s*all\s+\d+\s+(\d+)\s+\|\s+\d+\s+(\d+)', o, re.M); return int(m.group(1)) + int(m.group(2))
        tryit('hours', hours)
        def pictures():
            import photo_find as P; n = len(P._waiting(S))
            try:      # and the places the Library of Congress has candidates for (tools/loc_find.py): the pictures job looks at those too
                import loc_find as L; qf = os.path.join(W, 'tools', 'loc_queue.json')
                if os.path.exists(qf):
                    have, pics = L._state(S); n += L.waiting(S, have, pics, json.load(open(qf)).get('q'))
            except Exception: pass
            return n
        tryit('pictures', pictures)
        def videos():
            import videos as V
            r = repo or open('.repo').read().strip(); rows = []
            for f in sorted(glob.glob(os.path.join(r, 'source', 'videos', 'index', '*.csv'))): rows += V.read_index(open(f, encoding='utf-8-sig').read().split('\n'))
            free = V.sort_out(rows, V.done(r), set(), set())[0]
            return sum(1 for v in free if v['state'] and v['town'])      # a town in a named state or province: what the job takes
        tryit('videos', videos)
        def leads():      # places somebody read about and did not add (tools/leadq.py hands them out)
            import leadrule as LR, lookrule as L
            return len(LR.waiting(LR.gather(repo or open('.repo').read().strip()), L.read('tools/lead_*.py', 'LEAD')))
        tryit('leads', leads)
        def oldviews():      # the green town dots nobody has looked at for an old view (tools/oldview.py)
            import oldview as O; return len(O.waiting(S, O.all_old(os.path.join(W, 'tools'))))
        tryit('oldviews', oldviews)
    finally:
        os.chdir(here)
    return n


def build(W, repo=None):
    """What goes in data/waiting.json. No date in it: the file must not change when nothing else has."""
    return {'v': 1, 'jobs': counts(W, repo), 'floor': FLOOR}


def _published():
    for p in (os.path.join(HERE, '..', '..', 'data', 'waiting.json'), os.path.join(HERE, '..', 'dist', 'web', 'data', 'waiting.json')):
        if os.path.exists(p):
            try: return json.load(open(p, encoding='utf-8'))
            except Exception: return None
    return None


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['check'] and len(a) == 2:
        print(word(_published(), a[1])); sys.exit(0)
    if a: sys.exit(__doc__)
    n = counts(os.path.dirname(HERE))
    for job in FLOOR:
        print('%-11s %6s waiting   (a run needs %d)%s' % (job, n.get(job, '?'), FLOOR[job], '' if n.get(job, FLOOR[job]) >= FLOOR[job] else '   NOT WORTH A RUN'))
