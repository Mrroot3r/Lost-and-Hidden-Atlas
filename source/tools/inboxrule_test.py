#!/usr/bin/env python3
"""The word the inbox job gets before it sets up (tools/inboxrule.py): run after changing it.  python3 tools/inboxrule_test.py
The owner, December 5, 2026: "Once a day, unless there's 5 or more ... or after a certain amount of time"."""
import sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import inboxrule as R
n = bad = 0
def ok(what, cond, got=None):
    global n, bad; n += 1
    if not cond: bad += 1; print('FAIL', what, '' if got is None else '[%s]' % (got,))
T = datetime.date(2026, 12, 5)
ok('a day reads from GitHub\'s form and from the sheet\'s', R.day('2026-11-28') == datetime.date(2026, 11, 28) and R.day('11/28/2026') == datetime.date(2026, 11, 28) and R.day('5/3/2026 1') == datetime.date(2026, 5, 3) and R.day('') is None and R.day('soon') is None)
go, line = R.verdict(['2026-12-05'] * 5, T)
ok('five waiting: go', go and line.startswith('GO: ') and '5 ' in line, line)
go, line = R.verdict(['2026-12-05'] * 4, T)
ok('four from today: stop, in one line that says to end', (not go) and line.startswith('STOP: ') and '4 ' in line and 'end the session' in line and '\n' not in line, line)
go, line = R.verdict(['12/02/2026', '2026-12-05'], T)
ok('two, the older three days old: go, and it says why', go and line.startswith('GO: ') and '3 days' in line, line)
go, line = R.verdict(['12/03/2026', '2026-12-05'], T)
ok('two, the older two days old: stop', not go, line)
go, line = R.verdict([], T)
ok('nothing waiting: stop', (not go) and 'Nothing' in line, line)
go, line = R.verdict(['', 'soon', '2026-12-05'], T)
ok('a day that cannot be read does not count as old', not go, line)
go, line = R.verdict([], T, unread=['the form\'s sheet (timed out)'])
ok('the inbox could not be read: stop, and the line says what failed', (not go) and line.startswith('STOP: ') and 'could not be read' in line and 'timed out' in line, line)
go, line = R.verdict(['2026-12-05'] * 5, T, unread=['GitHub issues (403)'])
ok('one door shut but five came through the other: go, and it says a door was shut', go and '403' in line, line)
print('inboxrule_test.py: %d checks passed, %d failed' % (n - bad, bad)); sys.exit(1 if bad else 0)
