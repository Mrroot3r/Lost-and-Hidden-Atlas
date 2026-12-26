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
# ---- a bug in the app (December 25, 2026): it comes in the way a report about a place does, and is not about a place
B = getattr(R, 'is_bug', lambda p, t: None)
ok('a bug report is known by where it says it is from', B('The Atlas app (not a place)', 'App bug: the list is empty after a search. | Atlas app 0.1.347') is True)
ok('and by its first words, whatever the place box says', B('', 'App bug: the map is grey') is True and B('Somewhere', 'Problem: App bug: nothing loads') is True)
ok('a report about a place is not one, a theatre called the Atlas included', B('Atlas Theatre, Cheyenne (atlas-theatre-cheyenne)', 'Problem: It is gone, or has changed. The app shows it standing') is False and B('Old mill', 'A bug of a place') is False)
import subprocess, tempfile, csv, json
d = tempfile.mkdtemp(); HERE = os.path.dirname(os.path.abspath(__file__))
H = ['Timestamp', 'What are you submitting?', 'Place', 'Where is it?', 'What do you know about it, or what did you find?', 'Source, or how do you know?', 'Can the public go there?', 'Name to credit?(optional)']
now = datetime.date.today().strftime('%m/%d/%Y') + ' 10:00:00'
bug = [now, 'A problem with a place', 'The Atlas app (not a place)', '', 'App bug: After a search for "mill" the list stays empty until the app is closed. | Atlas app 0.1.347, places 2612260355, Android 14, screen 412 x 915 x2.6, settings changed: units=km', '', '', '']
prob = [now, 'A problem with a place', 'Old Stone Mill (old-stone-mill)', '', 'Problem: It is gone, or has changed. Burned last winter', '', '', '']
def sheet(rows):
    with open(os.path.join(d, 'sheet.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(H); [w.writerow(x) for x in rows]
open(os.path.join(d, 'issues.json'), 'w').write('{}'); open(os.path.join(d, 'keys.txt'), 'w').write('')
env = dict(os.environ, INBOX_TEST=os.path.join(d, 'issues.json'), INBOX_SHEET=os.path.join(d, 'sheet.csv'), INBOX_KEYS=os.path.join(d, 'keys.txt'))
run = lambda *a: subprocess.run([sys.executable, os.path.join(HERE, 'inbox.py')] + list(a), capture_output=True, text=True, env=env)
sheet([bug, prob]); o = run().stdout
ok('the inbox lists it as a bug in the app, for the maintainer, and not as a problem with a place', o.count('BUG IN THE APP') == 1 and 'maintainer' in o and o.count('PROBLEM WITH A PLACE') == 1, o[-900:])
ok('and counts it apart', '1 bug report' in o and '1 problem report' in o, o[:300])
seg = (o.split('BUG IN THE APP') + [''])[1].split('\n--- ')[0]
ok('no place is looked up for it, and it is not said to be about a place of the Atlas', bool(seg) and 'looked up' not in seg and 'This is about the Atlas place' not in seg and 'App bug: After a search' in seg, seg[:500] or o[-300:])
try: items = json.loads(run('--json').stdout)
except Exception: items = []
ok('as data it is of the kind "bug"', sorted(x['kind'] for x in items) == ['bug', 'problem'], [x.get('kind') for x in items])
sheet([bug] * 6); o = run('--check').stdout
ok('bug reports alone are no reason for the inbox job to run: they wait for the maintainer', o.startswith('STOP'), o[:200])
sheet([bug] + [prob[:2] + ['Mill %d (mill-%d)' % (i, i)] + prob[3:] for i in range(5)]); o = run('--check').stdout
ok('and five reports about places still are, a bug among them or not', o.startswith('GO') and '5 ' in o, o[:200])
import shutil; shutil.rmtree(d, ignore_errors=True)
print('inboxrule_test.py: %d checks passed, %d failed' % (n - bad, bad)); sys.exit(1 if bad else 0)
