#!/usr/bin/env python3
"""The queue of leads: places somebody read about and did not add. Run from the workspace after tools/build_sites.py.
tools/leadrule.py holds the rules and says where leads are written down.
   python3 tools/leadq.py                 how many leads wait, and where they come from
   python3 tools/leadq.py next [N]        N leads (12) that wait, in a different order each time: the owner's spots first, then
                                          names from videos, then leads that miss one small thing. Each with what is known, what
                                          is missing, where it was written down, and any place already on the map at that spot
   python3 tools/leadq.py done <key> added <place id>        you researched it and it is on the map now (build first)
   python3 tools/leadq.py done <key> onmap <place id>        it was on the map already
   python3 tools/leadq.py done <key> gone "<what you read>"      nothing is left to see
   python3 tools/leadq.py done <key> dropped "<why>"             not for the Atlas, or no lawful way to see it
   python3 tools/leadq.py done <key> nosource "<what you read>"  what there is was read and cannot carry an entry
   python3 tools/leadq.py later <key> "<which page would not open, and what it answered>"
                                          a page failed and nothing else could be read: the lead is NOT closed; it is handed out
                                          again another day, twice at most. Never use done for this.
   python3 tools/leadq.py list            everything recorded
Outcomes go in this workspace's own tools/lead_<four letters>.py, which goes out with publish.sh. LEADS.md is not edited."""
import sys, os, re, json, glob, ast, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import leadrule as R, lookrule as L
HEAD = "# What came of leads (tools/leadq.py writes this file; tools/leadrule.py holds the rules).\n# key: (outcome, place id or '', the lead's name, where, why)\n"
def repo():
    if not os.path.exists('.repo'): sys.exit('leadq.py: run it from the workspace (it reads .repo to find the clone)')
    return open('.repo').read().strip()
def table(): return L.read('tools/lead_*.py', 'LEAD')
def myfile():
    kf = 'tools/.lead_key'
    if not os.path.exists(kf): open(kf, 'w').write(''.join(random.SystemRandom().choice('abcdefghjkmnpqrstvwxyz') for _ in range(4)))
    return 'tools/lead_%s.py' % open(kf).read().strip()
def put(k, row):
    f = myfile(); d = {}
    if os.path.exists(f):
        s = open(f, encoding='utf-8').read(); d = ast.literal_eval(s[s.index('LEAD=') + 5:])
    d[k] = row; open(f, 'w', encoding='utf-8').write(HEAD + 'LEAD={\n' + ''.join(' %r:%r,\n' % (x, tuple(d[x])) for x in sorted(d)) + '}\n'); return f
def sites(): return json.load(open('build/sites.json', encoding='utf-8'))
def _m(a, b, c, d):
    p = math.radians; x = math.sin(p(c - a) / 2) ** 2 + math.cos(p(a)) * math.cos(p(c)) * math.sin(p(d - b) / 2) ** 2; return 12742000 * math.asin(math.sqrt(x))
def onmap(l, S):
    """places already on the map where this lead is: within 300 m of its position, or under the very same name"""
    at = R.coord(l['where']); n = R.fold(l['name'])
    hit = [(_m(at[0], at[1], s['lat'], s['lon']), s) for s in S if abs(s['lat'] - at[0]) < 0.01 and abs(s['lon'] - at[1]) < 0.01] if at else []
    out = ['%s (%s, %d m away)' % (s['id'], s.get('name', ''), d) for d, s in sorted(hit, key=lambda x: x[0]) if d <= 300][:3]
    return out or ['%s (%s, %s: the same name)' % (s['id'], s.get('name', ''), s.get('town', '')) for s in S if R.fold(s.get('name')) == n][:3]
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        G = R.gather(repo()); FR = table(); W = R.waiting(G, FR); c = lambda p: sum(1 for l in W if l['src'].startswith(p))
        print('%d lead(s) wait: %d from the leads list, %d from session notes, %d named in videos. %d more are parked on purpose; %d are closed.' % (len(W), c('leads'), c('note'), c('video'), sum(1 for l in G if l['parked']), len(R.closed(FR)))); sys.exit(0)
    if a[:1] == ['next']:
        n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 12
        G = R.gather(repo()); FR = table(); rows = R.merge(FR)[0]; W = R.waiting(G, FR); random.shuffle(W); W = R.pick(W, len(W), set(rows))
        S = sites() if os.path.exists('build/sites.json') else []
        print('%d lead(s) wait. Here are %d:' % (len(W), min(n, len(W))))
        for l in W[:n]:
            print('\n%s   %s\n    where:   %s\n    known:   %s\n    missing: %s\n    written: %s' % (l['key'], l['name'], l['where'], l['known'][:600], l['missing'][:400], l['src']))
            for h in onmap(l, S): print('    on the map already? %s' % h)
            if l['key'] in rows: print('    tried before, and a page would not open: "%s". Try another road to it, or another source.' % rows[l['key']][4][:240])
        if not W: print('Nothing waits.')
        sys.exit(0)
    if a[:1] in (['done'], ['later']):
        later = a[0] == 'later'; lost = None
        if '--lost' in a:      # for gone: when the place was lost and how, when a source says ('1964 demolished')
            i = a.index('--lost'); lost = a[i + 1] if len(a) > i + 1 else ''; del a[i:i + 2]
            if later or len(a) < 3 or a[2] != 'gone': sys.exit('--lost goes with gone only: it says when the place was lost and how.')
            if R.lost_head(lost) is None: sys.exit('Not recorded: --lost "%s" cannot be read. Write the year and how, as the source has it: "1964 demolished", "c1930 fire", "1938-03 flood"; how is one of demolished, fire, flood, storm, collapse, moved, other.' % lost)
        if (later and len(a) != 3) or (not later and len(a) not in (4, 5)): sys.exit(__doc__)
        k = a[1]; G = {l['key']: l for l in R.gather(repo())}
        if k not in G: sys.exit('%s is not the key of a lead (python3 tools/leadq.py next prints them)' % k)
        l = G[k]; rows, tries = R.merge(table()); was = rows.get(k)
        if was and R.cls(was) == 2: sys.exit('%s is closed already (%s); left as it is.' % (k, was[0]))
        if later: row = ('later', '', l['name'], l['where'], a[2].strip())
        else:
            o = a[2]
            if o in R.NEEDS_PLACE:
                row = (o, a[3].strip(), l['name'], l['where'], a[4].strip() if len(a) > 4 else '')
                if row[1] not in {s['id'] for s in sites()}: sys.exit('%s is not a place id (run tools/build_sites.py first if the place is new)' % row[1])
            else:
                if len(a) != 4: sys.exit(__doc__)
                row = (o, '', l['name'], l['where'], (R.lost_head(lost) if lost else '') + a[3].strip())
                if L.failed(a[3]): sys.exit('Not recorded: this says a page would not open. A lead is closed only when what there is was READ; a page that failed is no reason to drop the lead for good. Try another source or a web search. If nothing can be read today:\n   python3 tools/leadq.py later %s "<which page would not open, and what it answered>"' % k)
        p = R.row_problem(row)
        if p: sys.exit('Not recorded: ' + p)
        f = put(k, row)
        if later:
            n = R.merge(table())[1].get(k, 1)
            print('Recorded in %s: %s  a page would not open. %s' % (f, l['name'], 'It will be handed out again another day.' if n < L.TRIES else 'That is the second time, so it will not be handed out again.'))
        else: print('Recorded in %s: %s  %s%s. It goes out with your pull request (tools/publish.sh); LEADS.md is not edited.' % (f, l['name'], row[0], ' ' + row[1] if row[1] else ''))
        sys.exit(0)
    if a[:1] == ['list']:
        n = 0
        for f, d in table():
            for k in sorted(d): n += 1; print('%s  %-9s %-34s %-28s %s' % (k, d[k][0], d[k][2][:34], d[k][1][:28] or d[k][3][:28], d[k][4][:60]))
        print('%d lead(s) recorded.' % n); sys.exit(0)
    sys.exit(__doc__)
