#!/usr/bin/env python3
"""Test of tools/health.py: one line a scheduled job, from the pull requests it opened and the work that waits.
   python3 tools/health_test.py"""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import health as H
fails = []
def ok(name, cond, extra=''):
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(extra)[:500]))
    if not cond: fails.append(name)
NOW = datetime.datetime(2026, 12, 6, 12, 0, tzinfo=datetime.timezone.utc)
ago = lambda h: (NOW - datetime.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%SZ')
def pr(n, ref, made, merged=None, closed=None): return {'number': n, 'head': {'ref': ref}, 'created_at': ago(made), 'merged_at': ago(merged) if merged is not None else None, 'closed_at': ago(closed if closed is not None else merged) if (closed is not None or merged is not None) else None, 'state': 'closed' if (closed is not None or merged is not None) else 'open'}
ok('a branch is known for its job', [H.job(x) for x in ('leads-abcd', 'architects-wxyz', 'dates-zxwq-b', 'brick-zpdf-2', 'hours-yggw-2026-12-05', 'hours-museums-vtdm-2026-12-05', 'inbox-2026-12-05-albany', 'pics-abcd', 'pictures-abcd', 'videos-abcd', 'log-tab-short', 'claude/project-thread-15aji3')] ==
   ['leads', 'architects', 'dates', 'brick', 'hours', 'hours', 'submissions', 'pictures', 'pictures', 'videos', None, None])
P = [pr(1, 'leads-aaaa', 2, 1.8), pr(2, 'leads-bbbb', 5, 4.7), pr(3, 'leads-cccc', 30, 29),        # two today, one before
     pr(4, 'dates-aaaa', 9),                                                                        # open nine hours: did not merge by itself
     pr(5, 'brick-aaaa', 3, closed=2.5),                                                           # closed without merging
     pr(6, 'architects-aaaa', 40, 39),                                                             # nothing in the last day
     pr(7, 'log-tab-short', 1, 0.5)]
W = {'jobs': {'leads': 4759, 'dates': 6970, 'brick': 3141, 'architects': 3381, 'hours': 4, 'pictures': 17, 'videos': 0}, 'floor': {'leads': 20, 'dates': 20, 'brick': 20, 'architects': 20, 'hours': 15, 'pictures': 20, 'videos': 1}}
R = {r['job']: r for r in H.rows(P, W, NOW)}
ok('every job the counts know has a row, and the submissions job too', set(R) >= {'leads', 'dates', 'brick', 'architects', 'hours', 'pictures', 'videos', 'submissions'}, sorted(R))
ok('a job\'s pull requests of the last day are counted, merged and not', R['leads']['made'] == 2 and R['leads']['merged'] == 2 and R['leads']['open'] == 0, R['leads'])
ok('and how long ago its newest one was', R['leads']['last_h'] == 2, R['leads'])
ok('a pull request open for hours is a thing to look at', R['dates']['open'] == 1 and any('#4' in f and 'open' in f for f in R['dates']['flags']), R['dates'])
ok('so is one closed without merging', R['brick']['unmerged'] == 1 and any('#5' in f for f in R['brick']['flags']), R['brick'])
ok('a job with work waiting and nothing opened in a day is flagged as quiet', any('nothing' in f for f in R['architects']['flags']) and R['architects']['made'] == 0, R['architects'])
ok('a job with too little waiting to be worth a run is not flagged for being quiet: stopping is right', R['hours']['flags'] == [] and R['pictures']['flags'] == [] and R['videos']['flags'] == [], [R['hours'], R['pictures']])
ok('how much waits is on the row', R['leads']['wait'] == 4759 and R['hours']['wait'] == 4)
T = H.text(H.rows(P, W, NOW), NOW)
ok('the printed report has a line a job and marks the ones to look at', T.count('\n') >= 8 and 'leads' in T and 'LOOK' in T and '#4' in T, T)
ok('and says what it cannot see', 'not seen here' in T.lower(), T[:300])
ok('a healthy day says so in one word at the top', H.text(H.rows([pr(1, 'leads-aaaa', 2, 1.8)], {'jobs': {'leads': 4759}, 'floor': {'leads': 20}}, NOW), NOW).splitlines()[0].startswith('OK'), H.text(H.rows([pr(1, 'leads-aaaa', 2, 1.8)], {'jobs': {'leads': 4759}, 'floor': {'leads': 20}}, NOW), NOW).splitlines()[0])
ok('and a day with something to look at says how many', T.splitlines()[0].startswith('LOOK: 3'), T.splitlines()[0])
print('%d FAILED' % len(fails) if fails else 'health test passed'); sys.exit(1 if fails else 0)
