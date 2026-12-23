#!/usr/bin/env python3
"""Facts a source gives about a place, written down while the source is open (the rules: tools/factrule.py).

   python3 tools/facts.py                    how many places have which fact
   python3 tools/facts.py keys               the facts that are kept, and how each is written
   python3 tools/facts.py set <id> <key> "<value>" "<how it is known>" [<key> "<value>" "<how it is known>" ...]
                                             record one fact or several for a place on the map (a new place counts as soon
                                             as tools/build_sites.py has run). They go in tools/facts_<four letters>.py,
                                             this workspace's own file, which travels in your pull request.
   python3 tools/facts.py show <id>          what is known of a place
   python3 tools/facts.py hikes [state key] [N]
                                             the places that are a hike and have no trail length on file, with where the
                                             walk starts and the place's first source: the list a pass works through that
                                             fills in trail, trail_len, trail_way and trail_gain from the page of whoever
                                             manages the land (never from a map measured by hand or a hiking blog's guess)

Most of these are kept and not shown: the owner wants them in the data before anybody builds on them. So nothing here
needs looking for. Record a fact only when a source you have open says it, or a picture you are looking at plainly shows
it; "how it is known" names that source and what it says. Never from the style, the kind of building or memory, and never
a guess: a fact left out is better than one made up."""
import sys,os,json,glob,random
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import factrule as R, lookrule as L
def table(): return L.read(os.path.join(W,'tools','facts_*.py'),'FACTS')
def myfile():
    kf=os.path.join(W,'.factskey')
    import steady      # a helper named in ATLAS_HELPER keeps key files of its own (tools/steady.py)
    return os.path.join(W,'tools','facts_%s.py'%steady.key(kf))
HEAD='# Facts a source gives about a place (tools/facts.py set; the rules are in tools/factrule.py).\n# id: {key: (value, how it is known)}\n'
def put(pid,facts):
    """add {key: (value, how)} for one place to this workspace's own file; returns (file, how many places it holds)"""
    f=myfile(); cur={}
    if os.path.exists(f): cur={k:dict(v) for k,v in L.read(f,'FACTS')[0][1].items()}
    cur.setdefault(pid,{}).update(facts)
    open(f,'w',encoding='utf-8').write(HEAD+'FACTS={\n'+''.join(' %r:{%s},\n'%(k,', '.join('%r:%r'%(x,tuple(cur[k][x])) for x in sorted(cur[k]))) for k in sorted(cur))+'}\n')
    return 'tools/'+os.path.basename(f),len(cur)
# ---- for the other tools (brick.py, archs.py, built.py): facts given along with their own answer ----
def take(a):
    """(the command without them, {key: cleaned value}) for every  --fact <key> "<value>"  in a command. A fact that
    cannot be kept stops the command here, before the tool has written anything."""
    a=list(a); got={}
    while '--fact' in a:
        i=a.index('--fact')
        if len(a)<i+3: sys.exit('Nothing was recorded: --fact takes a key and a value:  --fact material "limestone"  (python3 tools/facts.py keys)')
        k,v=a[i+1],a[i+2]; del a[i:i+3]
        c=R.clean(k,v) if k in R.KEYS else None
        if c is None: sys.exit('Nothing was recorded: '+R.problem(k,(v,'x'*12))+'. Put it right or leave the --fact out, and run the command again.')
        got[k]=c
    return a,got
def put_facts(pid,got,how):
    """write the facts take() found, with the command's own words for how they are known; says so in one line"""
    if not got: return
    how=' '.join(str(how).split())
    if len(how)<12: sys.exit("Nothing was recorded: how it is known is too short ('%s', %d characters; a dozen at least). Name the source and what it says: 'Wikipedia: built of local limestone'."%(how,len(how)))
    f,n=put(pid,{k:(v,how) for k,v in got.items()})
    print('Facts recorded in %s for %s: %s.'%(f,pid,'; '.join('%s = %s'%kv for kv in got.items())))
HINT='While the source is open, a fact it gives can ride along:  --fact <key> "<value>"  (any number; keys: %s; python3 tools/facts.py keys).'
def main():
    os.chdir(W)
    if not os.path.exists('build/sites.json'): os.system(sys.executable+' tools/build_sites.py > /dev/null')
    BY={s['id']:s for s in json.load(open('build/sites.json',encoding='utf-8'))}
    a=sys.argv[1:]
    if not a:
        M=R.merge(table()); n={}
        for row in M.values():
            for k in row: n[k]=n.get(k,0)+1
        print('%d place(s) have a fact on file.'%len(M)+(' By fact: '+', '.join('%s %d'%(k,n[k]) for k in R.KEYS if k in n)+'.' if n else ''))
        sys.exit(0)
    if a[0]=='keys':
        print('The facts the Atlas keeps (python3 tools/facts.py set <id> <key> "<value>" "<how it is known>"):')
        for k,v in R.KEYS.items(): print('  %-9s %s'%(k,v))
        print('Each from a source you have open or a picture you are looking at; "how it is known" names it and says what it says.')
        sys.exit(0)
    if a[0]=='show' and len(a)==2:
        row=R.merge(table()).get(a[1])
        if a[1] not in BY: sys.exit('No such place id: '+a[1])
        print('%s (%s): %s'%(BY[a[1]].get('name',''),a[1],'no facts on file' if not row else ''))
        for k in R.KEYS:
            if row and k in row: print('  %-9s %s   [%s]'%(k,row[k][0],str(row[k][1])[:160]))
        sys.exit(0)
    if a[0]=='hikes':
        from states import STATES
        want=None; n=40; looked='--looked' in a
        for x in a[1:]:
            if x=='--looked': continue
            if x.isdigit(): n=int(x)
            else:
                want=next((st for st in STATES if st['k']==x.lower()),None)
                if not want: sys.exit('No state or province has the key %r (tools/states.py has the list).'%x)
        regs={c for c,l in want['regions']} if want else None
        M=R.merge(table())
        H=[s for s in BY.values() if s.get('eff')=='hike' and not (M.get(s['id']) or {}).get('trail_len') and (regs is None or s.get('reg') in regs)]
        # A hike somebody looked at and could record no length for (trail_look) is not handed out again: the list had the same places
        # at its head every time, the ones nobody can settle first (December 21, 2026, when the job went on a schedule).
        seen=[s for s in H if (M.get(s['id']) or {}).get('trail_look')]; H=[s for s in H if not (M.get(s['id']) or {}).get('trail_look')]
        if looked:
            print('%d hike(s)%s were looked at and have no trail length:'%(len(seen),' in '+want['name'] if want else ''))
            for s in sorted(seen,key=lambda s:s['id'])[:n]: print('  %s  %s, %s · %s'%(s['id'],s.get('name',''),s.get('town',''),M[s['id']]['trail_look'][0]))
            sys.exit(0)
        random.shuffle(H); H.sort(key=lambda s:not s.get('th'))      # a different order each time, so two sessions seldom meet; the ones with a parking point first: they group on the map today
        print('%d hike(s)%s have no trail length on file%s'%(len(H),' in '+want['name'] if want else '','.' if not H else ' (the first %d):'%min(n,len(H))))
        for s in H[:n]:
            src=' , '.join([l[1] for l in (s.get('links') or []) if isinstance(l,(list,tuple)) and len(l)>1 and str(l[1]).startswith('http')][:6]) or 'no source link on the place'
            print('  %s  %s, %s [%s] · %s · %s'%(s['id'],s.get('name',''),s.get('town',''),s.get('reg',''),('walk starts at '+(s.get('thn') or 'the parking point')) if s.get('th') else 'no parking point yet (tools/parking.py)',src))
        if H: print('For each: open the page of whoever manages the land, and record only what it says:\n  python3 tools/facts.py set <id> trail "<trail name, blaze colour if given>" "<the page and its words>" trail_len "2.5 mi" "<same>" trail_way "one way" "<same>" trail_gain "1400 ft" "<same>"\nA fact the page does not give is left out. A hike whose page from the manager gives no length, or has no page you could read:\n  python3 tools/facts.py set <id> trail_look "Looked: <the page, and that it gives no length>" "<how it was read>"   (or "Later: <which page, and what it showed>")\nso that it is not handed out again (facts.py hikes --looked lists those). Ruins reached by one trail share one parking point (th=): the place page then lists them together.')
        sys.exit(0)
    if a[0]=='set':
        if len(a)<5 or (len(a)-2)%3: sys.exit('usage: facts.py set <id> <key> "<value>" "<how it is known>" [<key> "<value>" "<how it is known>" ...]')
        if a[1] not in BY: sys.exit('No such place id: %s (a new place counts once tools/build_sites.py has run)'%a[1])
        facts={}
        for i in range(2,len(a),3):
            k,v,h=a[i],a[i+1],' '.join(a[i+2].split())
            if k not in R.KEYS: sys.exit('Not recorded: '+R.problem(k,(v,h)))
            c=R.clean(k,v)
            why=R.problem(k,(c if c is not None else v,h))
            if why: sys.exit('Not recorded (nothing was written): '+why)
            facts[k]=(c,h)
        f,n=put(a[1],facts)
        print('Recorded in %s for %s: %s (%d place(s) in this file).'%(f,a[1],'; '.join('%s = %s'%(k,v[0]) for k,v in facts.items()),n))
        sys.exit(0)
    sys.exit(__doc__)
if __name__=='__main__': main()
