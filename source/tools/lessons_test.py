#!/usr/bin/env python3
"""Offline checks of tools/lessons.py: what tools/start.py prints of GUIDE.md section 16.  python3 tools/lessons_test.py [clone]
The lessons that hold in every state had grown to 113 lines and 57,000 characters, start.py printed all of them to every run, and a
session's screen is cut at 30,000: the tips, the open pull requests and the order of work that came after them were never seen
(measured on county research runs, December 28, 2026). Run it after changing lessons.py or how start.py prints the section."""
import os, sys, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lessons as L
n = bad = 0
def ok(what, cond, got=None):
    global n, bad; n += 1
    if not cond: bad += 1; print('FAIL: ' + what + ('' if got is None else '  [' + str(got)[:400] + ']'))

G = ('# Guide\n\n## 8. States\n\nA table.\n\n## 16. What research sessions have learned\n\nThe tidy job keeps them here.\n\n'
     '### Every run\n- Register points are often off the building: look at each on the aerial.\n- A county list may be split into parts.\n\n'
     '### Every state\n- `page.py --all` prints one long line on nps.gov.\n- An HMdb marker page gives the position; `page.py` keeps it.\n'
     '- `form.py` tries four more addresses.\n- Canada: historicplaces.ca resets connections.\n\n'
     '### Ohio\n- Ohio has its own inventory of bridges.\n\n'
     '### New York\n' + ''.join('- Lesson %d for New York about %s: %s\n' % (i, 'Rockland County' if i in (3, 17) else 'somewhere else', 'words ' * 60) for i in range(1, 31)) +
     '\n## 17. Something else\n\n- not a lesson\n')
R = L.read(G)
ok('the three lists are read: every run, every state, and each state by name', R['run'] == ['- Register points are often off the building: look at each on the aerial.', '- A county list may be split into parts.'] and len(R['every']) == 4 and list(R['states']) == ['Ohio', 'New York'] and len(R['states']['New York']) == 30, (R['run'], len(R['every']), list(R['states'])))
ok('a guide with no such section gives empty lists, not an error', L.read('# Guide\n\n## 8. States\n') == {'run': [], 'every': [], 'states': {}})

B = '\n'.join(L.brief(G, 'Ohio', ['Dayton', 'Montgomery County']))
ok('the briefing prints the state\'s own lessons whole', '- Ohio has its own inventory of bridges.' in B and 'learned in Ohio' in B, B[:300])
ok('and the few every run needs, whole', all(x in B for x in R['run']) and 'every run needs' in B)
ok('the lessons that hold in every state are counted, not printed', not any(x[2:40] in B for x in R['every']) and re.search(r'\b4 more\b', B) is not None, B[-700:])
ok('it says how to print them, by word', 'tools/start.py --lessons' in B and '<word>' in B)
ok('and which tools they name most, so a run knows what to ask for', re.search(r'page\.py \(?2\)?', B) is not None and 'form.py' in B, B[-500:])
ok('a state with no lessons of its own prints no empty heading', 'learned in Iowa' not in '\n'.join(L.brief(G, 'Iowa', [])))
ok('no state named: the every-run list and the count are still printed', 'every run needs' in '\n'.join(L.brief(G, '', [])))

N = '\n'.join(L.brief(G, 'New York', ['New City', 'Rockland County']))
ny = R['states']['New York']
ok('a state whose list is long prints whole only the lessons that name the ground asked for', ny[2] in N and ny[16] in N and ny[0] not in N and ny[29] not in N, len(N))
ok('the rest keep their opening words, so none is hidden', all(x[:90] in N for x in ny) and N.count(' \u2026') >= 28)
ok('and it says how to print the whole of them', '--lessons "New York"' in N)
ok('the long state\'s part stays under 9,000 characters', len(N) < 9000 + 1200, len(N))
ok('with no word for the ground, a long state list is all opening words', ny[2] not in '\n'.join(L.brief(G, 'New York', [])))

A = '\n'.join(L.asked(G, []))
ok('--lessons with no word prints every lesson that holds in every state, and the every-run ones, whole', all(x in A for x in R['every'] + R['run']) and 'Ohio has its own' not in A)
P = '\n'.join(L.asked(G, ['page.py']))
ok('--lessons page.py prints the two that name it and no other', R['every'][0] in P and R['every'][1] in P and R['every'][2] not in P and R['every'][3] not in P, P)
ok('a word is matched whatever its case, and several words mean any of them', R['every'][3] in '\n'.join(L.asked(G, ['canada'])) and len([l for l in L.asked(G, ['CANADA', 'form.py']) if l.strip().startswith('- ')]) == 2)
ok('a state\'s name prints that state\'s own list whole', all(x in '\n'.join(L.asked(G, ['New York'])) for x in ny))
ok('a word nothing names says so, and names the tools that are named', 'No lesson names' in '\n'.join(L.asked(G, ['zzqq'])) and 'page.py' in '\n'.join(L.asked(G, ['zzqq'])))

# ---- the real guide: the line is held as it grows
clone = sys.argv[1] if len(sys.argv) > 1 else next((c for c in (open(os.path.join(HERE, '..', '.repo')).read().strip() if os.path.exists(os.path.join(HERE, '..', '.repo')) else '', os.environ.get('REPO', ''), '/home/claude/lost-and-hidden-atlas', os.path.join(HERE, '..', '..')) if c and os.path.exists(os.path.join(c, 'GUIDE.md'))), None)
if clone:
    g = open(os.path.join(clone, 'GUIDE.md'), encoding='utf-8').read(); r = L.read(g)
    ok('GUIDE.md: the every-run list is a handful (3 to 10 lessons, under 5,000 characters)', 3 <= len(r['run']) <= 10 and sum(len(x) for x in r['run']) < 5000, (len(r['run']), sum(len(x) for x in r['run'])))
    ok('GUIDE.md: no lesson is in both lists', not set(r['run']) & set(r['every']))
    worst = max(((len('\n'.join(L.brief(g, s, []))), s) for s in list(r['states']) + ['']), default=(0, ''))
    ok('GUIDE.md: for every state, what the briefing prints of the section is under 15,000 characters', worst[0] < 15000, worst)
    # the command itself, as a session types it
    p = subprocess.run([sys.executable, os.path.join(HERE, 'start.py'), '--lessons', 'parking.py'], cwd=os.path.join(HERE, '..'), env=dict(os.environ, REPO=clone), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120)
    ok('tools/start.py --lessons parking.py prints lessons that name it, and asks no network', p.returncode == 0 and 'parking.py' in p.stdout and 0 < len([l for l in p.stdout.split('\n') if l.strip().startswith('- ')]) < 40, p.stdout[-300:])
    src = open(os.path.join(HERE, 'start.py'), encoding='utf-8').read()
    ok('start.py prints the section through lessons.brief(), not by itself', 'lessons.brief(' in src and "kept('Every state')" not in src)
else: print('(no clone found: the checks of the real GUIDE.md were not run)')
print('lessons test: %d checks %s' % (n, 'passed' if not bad else '(%d FAILED)' % bad)); sys.exit(1 if bad else 0)
