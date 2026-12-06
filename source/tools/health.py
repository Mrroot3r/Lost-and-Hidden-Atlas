#!/usr/bin/env python3
"""One line a scheduled job: is it working? (The owner, December 5, 2026: "Something for scheduled tasks to be good." A job that
is stuck, or runs every hour and does nothing, should show up the same day.)

   python3 tools/health.py              the last 24 hours, as text
   python3 tools/health.py --md         the same as Markdown (the daily workflow posts it to one issue, .github/workflows/health.yml)

What it reads: the repository's pull requests (each job opens them on a branch named for it: leads-, dates-, architects-,
brick-, hours-, pics-, videos-, inbox-) and the published counts of waiting work (data/waiting.json, tools/waiting.py).
What it cannot see: a run that stopped at the door because too little waits, or that failed before it opened a pull request.
GitHub shows only pull requests; the app that runs the schedules keeps the rest. So a job is marked LOOK when
  - it opened nothing in 24 hours although enough work waits for a run,
  - one of its pull requests has been open for more than three hours (a research pull request merges by itself in minutes),
  - one of its pull requests was closed without merging.
Test: tools/health_test.py."""
import datetime, json, os, re, sys, urllib.request

REPO = 'Mrroot3r/Lost-and-Hidden-Atlas'
JOBS = ['leads', 'dates', 'architects', 'brick', 'hours', 'pictures', 'videos', 'submissions']
PREFIX = [('leads', r'leads[-_]'), ('dates', r'dates[-_]'), ('architects', r'architects?[-_]|archs[-_]'), ('brick', r'bricks?[-_]'), ('hours', r'hours[-_]'),
          ('pictures', r'pics[-_]|pictures?[-_]|photos?[-_]'), ('videos', r'videos?[-_]'), ('submissions', r'inbox[-_]|submissions?[-_]')]
OPEN_H = 3

def job(ref):
    """the scheduled job a branch belongs to, or None"""
    for j, p in PREFIX:
        if re.match(p, ref or ''): return j
    return None

def _t(s): return datetime.datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc) if s else None

def rows(prs, waiting, now):
    """[{job, made, merged, open, unmerged, last_h, wait, floor, flags}] for the 24 hours before now"""
    W = (waiting or {}).get('jobs') or {}; F = (waiting or {}).get('floor') or {}; out = []
    for j in JOBS:
        mine = [p for p in prs if job((p.get('head') or {}).get('ref')) == j]
        day = [p for p in mine if (now - _t(p['created_at'])).total_seconds() <= 86400]
        r = {'job': j, 'made': len(day), 'merged': sum(1 for p in day if p.get('merged_at')), 'open': 0, 'unmerged': 0, 'last_h': None, 'wait': W.get(j), 'floor': F.get(j), 'flags': []}
        if mine: r['last_h'] = round(min((now - _t(p['created_at'])).total_seconds() for p in mine) / 3600)
        for p in mine:
            age = (now - _t(p['created_at'])).total_seconds() / 3600
            if p.get('state') == 'open':
                r['open'] += 1
                if age > OPEN_H: r['flags'].append('#%d has been open %d h: it did not merge by itself' % (p['number'], round(age)))
            elif not p.get('merged_at') and p in day:
                r['unmerged'] += 1; r['flags'].append('#%d was closed without merging' % p['number'])
        if not day and isinstance(r['wait'], int) and isinstance(r['floor'], int) and r['wait'] >= r['floor']:
            r['flags'].append('nothing opened in 24 hours though %s wait%s' % (format(r['wait'], ','), '' if r['last_h'] is None else ' (its last pull request was %d h ago)' % r['last_h']))
        out.append(r)
    return out

def text(R, now, md=False):
    bad = [r for r in R if r['flags']]
    L = [('LOOK: %d of %d scheduled jobs need a look' % (len(bad), len(R)) if bad else 'OK: all %d scheduled jobs look healthy' % len(R)) + ', %s UTC, the 24 hours before.' % now.strftime('%B %d, %Y %H:%M').replace(' 0', ' '),
         'Not seen here: a run that stopped at the door because too little waits, or that failed before opening a pull request.', '']
    for r in R:
        w = '?' if r['wait'] is None else format(r['wait'], ',')
        idle = isinstance(r['wait'], int) and isinstance(r['floor'], int) and r['wait'] < r['floor']
        s = '%-12s %2d pull request%s in 24 h' % (r['job'], r['made'], '' if r['made'] == 1 else 's')
        if r['made']: s += ' (%d merged%s%s)' % (r['merged'], ', %d open' % r['open'] if r['open'] else '', ', %d closed unmerged' % r['unmerged'] if r['unmerged'] else '')
        s += '   newest %s' % ('never seen' if r['last_h'] is None else '%d h ago' % r['last_h']) + '   %s wait' % w + (' (too few for a run: stopping is right)' if idle else '')
        L.append(('- `' + s + '`') if md else s)
        for f in r['flags']: L.append(('  - **LOOK:** ' if md else '      LOOK: ') + f)
    return '\n'.join(L)

def _get(u):
    h = {'User-Agent': 'lost-hidden-atlas-health/1.0', 'Accept': 'application/vnd.github+json'}
    t = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if t: h['Authorization'] = 'Bearer ' + t
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=40).read().decode('utf-8'))

if __name__ == '__main__':
    now = datetime.datetime.now(datetime.timezone.utc); prs = []
    for page in (1, 2, 3):
        got = _get('https://api.github.com/repos/%s/pulls?state=all&sort=created&direction=desc&per_page=100&page=%d' % (REPO, page)); prs += got
        if not got or (now - _t(got[-1]['created_at'])).total_seconds() > 3 * 86400: break
    waiting = None
    for f in (os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'waiting.json'), os.path.join(os.getcwd(), 'data', 'waiting.json')):
        if os.path.exists(f): waiting = json.load(open(f)); break
    if waiting is None:
        try: waiting = _get('https://mrroot3r.github.io/Lost-and-Hidden-Atlas/data/waiting.json')
        except Exception: waiting = {}
    print(text(rows(prs, waiting, now), now, md='--md' in sys.argv))
