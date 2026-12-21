#!/usr/bin/env python3
"""Record when a building was begun and finished. Run from the workspace after tools/build_sites.py. tools/builtrule.py
says what counts and holds the rules (the build time and the "Seems impossible" mark are worked out, never typed).
   python3 tools/built.py set <id> [--ground D] [--stone D] [--begun D] [--done D --kind opened|dedicated|completed|occupied|consecrated]
                              --how "<the source and what it says>" [--note "<another source's version, and whose>"]
                              D is 1892, 1892-06 or 1892-06-14. --begun is the day a source says work or construction began,
                              for a source that names no cornerstone and no groundbreaking (a looser date; the page says so).
                              A place that has a row keeps it in the same file; a new
                              one goes in this workspace's own tools/built_<four letters>.py, which goes out with publish.sh
   python3 tools/built.py next [N]  the dates job (PROMPTS.md, job 10): N places (20) that wait, in a different order each time, those
                              built within a year or three first, each with what its write-up says and its sources to read
   python3 tools/built.py none <id> "<what you read, and that it gives no date>"
                              record that you looked and no source gives a date, so the place is not handed out again
   python3 tools/built.py later <id> "<which page would not open, and what it answered>"
                              a page failed (403, a reset, a timeout) and no other source gave a date: the place is NOT closed.
                              It is handed out again another day; after two such tries it rests. Never use none for this.
   python3 tools/built.py list     everything recorded, with the build time and the mark
   python3 tools/built.py find     places whose write-up names a cornerstone or a groundbreaking and that have no dates yet
Every date comes from a source opened in the session. Where sources disagree, record one and put the other in --note."""
import sys,os,re,json,glob,ast,random
HAND=25      # the most places `next` hands out at a time. It was 12 for a day (December 6, 2026), on a note of December 2-3 that runs
             # read about half of 25. The runs' own records said otherwise: 25 of 37 runs before the cut had finished all 25, and after it
             # the runs asked twice and still did about 21. Count the records before changing a batch size (GUIDE.md section 6).
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import builtrule as R, normals as NM, lookrule as L
HEAD='# When a building was begun and finished (tools/built.py writes this file; tools/builtrule.py holds the rules).\n# id: (ground broken, cornerstone laid, finished, which finish, how the dates are known, where sources disagree[, work began])\n'
def read(f):
    s=open(f,encoding='utf-8').read(); return ast.literal_eval(s[s.index('BUILT=')+6:])
def files(): return sorted(glob.glob('tools/built_*.py'))
def table(): return [(f,read(f)) for f in files()]
def allrows(): return R.merge(table())[0]      # dates win over a look, whatever the file (tools/lookrule.py)
def myfile():
    kf='tools/.built_key'
    import steady      # a helper named in ATLAS_HELPER keeps key files of its own (tools/steady.py)
    return 'tools/built_%s.py'%steady.key(kf)
def write(f,d): open(f,'w',encoding='utf-8').write(HEAD+'BUILT={\n'+''.join(' %r:%r,\n'%(k,tuple(d[k])) for k in sorted(d))+'}\n')
def put(pid,row):
    # A place whose row has dates keeps that row's file (a correction). Anything else goes in this workspace's own file: a
    # second look at a place is a second row, so the failed tries can be counted and nobody's file is rewritten for it.
    f=next((g for g in files() if pid in read(g) and R.cls(read(g)[pid])==2),None) or myfile()
    d=read(f) if os.path.exists(f) else {}; d[pid]=row; write(f,d); return f
def sites(): return json.load(open('build/sites.json',encoding='utf-8'))
_MAT=None
def material(pid):
    """the place's wall-material fact, if it has one: walls on record as wood, log or canvas carry no "Seems impossible" (builtrule.light)"""
    global _MAT
    if _MAT is None:
        import factrule; _MAT=factrule.merge(L.read('tools/facts_*.py','FACTS'))
    return (_MAT.get(pid,{}).get('material') or ('',))[0]
def mark(row,s,N):
    st=NM.nearest(N,s['lat'],s['lon']) if s else None
    return R.site(row,st[3] if st else None,st[0] if st else '',material(s['id']) if s else '')
if __name__=='__main__':
    a=sys.argv[1:]
    import facts as _F
    a,_FACTS=_F.take(a)      # --fact <key> "<value>": a fact the same source gives (a fire, who laid the cornerstone, the cost) rides along
    if a[:1]==['set'] and len(a)>=2:
        pid=a[1]; o={'--ground':'','--stone':'','--done':'','--kind':'','--how':'','--note':'','--begun':''}; i=2
        while i<len(a):
            if a[i] not in o or i+1>=len(a): sys.exit(__doc__)
            o[a[i]]=a[i+1].strip(); i+=2
        row=(o['--ground'],o['--stone'],o['--done'],o['--kind'] if o['--done'] else '',o['--how'],o['--note'])+((o['--begun'],) if o['--begun'] else ())
        S={s['id']:s for s in sites()}
        if pid not in S: sys.exit('%s is not a place id (run tools/build_sites.py first if it is new)'%pid)
        p=R.row_problem(row)
        if p: sys.exit('Not recorded: '+p)
        f=put(pid,row); b=mark(row,S[pid],NM.load()); _F.put_facts(pid,_FACTS,o['--how'])
        print('Recorded in %s: %s  %s%s%s. It goes out with your pull request (tools/publish.sh).'%(f,pid,b['t'],'  [fast]' if b.get('q') else '','  [SEEMS IMPOSSIBLE: cold months %s at %s]'%(b['cm'],b['st']) if b.get('i') else '')); sys.exit(0)
    if a[:1]==['none']:
        if len(a)!=3: sys.exit('python3 tools/built.py none <id> "<what you read, and that it gives no date>"')
        pid=a[1]; row=('','','','',R.LOOKED+re.sub(r'^(?:\s*looked\s*:\s*)+','',a[2].strip(),flags=re.I),'')      # a session that types "Looked:" itself does not get it twice
        if pid not in {s['id'] for s in sites()}: sys.exit('%s is not a place id'%pid)
        p=R.row_problem(row)
        if p: sys.exit('Not recorded: '+p)
        if L.failed(a[2]): sys.exit('Not recorded: this says a page would not open. A place is closed only when its sources were READ and give no date; a page that failed is no reason to skip the place for good. Try its next source or a web search for another. If nothing can be read today:\n   python3 tools/built.py later %s "<which page would not open, and what it answered>"'%pid)
        was=allrows().get(pid)
        if was and not R.looked(was): sys.exit('%s already has dates on record; left as it is.'%pid)
        f=put(pid,row); _F.put_facts(pid,_FACTS,a[2]); print('Recorded in %s: %s  looked, no date found. It will not be handed out again.'%(f,pid)); sys.exit(0)
    if a[:1]==['later']:
        if len(a)!=3: sys.exit('python3 tools/built.py later <id> "<which page would not open, and what it answered>"')
        pid=a[1]; row=('','','','',R.LATER+re.sub(r'^(?:\s*(?:later|looked)\s*:\s*)+','',a[2].strip(),flags=re.I),'')
        if pid not in {s['id'] for s in sites()}: sys.exit('%s is not a place id'%pid)
        p=R.row_problem(row)
        if p: sys.exit('Not recorded: '+p)
        rows,tries=R.merge(table()); was=rows.get(pid)
        if was and R.cls(was)==2: sys.exit('%s already has dates on record; left as it is.'%pid)
        if was and R.cls(was)==1: sys.exit('%s was read before and gave no date; left as it is.'%pid)
        f=put(pid,row); n=R.merge(table())[1].get(pid,1)
        print('Recorded in %s: %s  a page would not open. %s'%(f,pid,'It will be handed out again another day.' if n<L.TRIES else 'That is the second time, so it will not be handed out again.')); sys.exit(0)
    if a[:1]==['next']:
        n=min(int(a[1]) if len(a)>1 and a[1].isdigit() else 12,HAND)
        d=allrows(); only='--tried' in a      # --tried: only the places behind a page that would not open, the ones left to rest after two tries too
        W=R.tried(sites(),table()) if only else R.waiting(sites(),table()); random.shuffle(W); _tr=R.merge(table())[1] if only else {}
        W.sort(key=lambda s:(_tr.get(s['id'],0) if only else (s['id'] in d),R.rank(s)))      # the sort keeps the shuffle inside each rank; a place tried before comes after the fresh ones, and with --tried the fewest failed tries come first
        said=re.compile(r'[^.]*\b(corner-?stone|ground was broken|broke ground|begun|construction began|completed|finished|dedicated|consecrated|opened|built (?:in|between|from))\b[^.]*\.',re.I)
        if only: print('%d place(s) wait behind a page that would not open. Here are %d:'%(len(W),min(n,len(W))))
        else: print('%d place(s) wait for dates; %d of them were built within a year or three by their years and have a source to read. Here are %d:'%(len(W),sum(1 for s in W if R.rank(s)==0),min(n,len(W))))
        for s in W[:n]:
            t=' '.join(str(s.get(k) or '') for k in('story','look')); m=said.search(t)
            print('\n%s\n    %s, %s (%s; %s)'%(s['id'],s.get('name',''),s.get('town',''),s.get('years','') or 'no years',s.get('cat','')))
            if m: print('    the write-up: "%s"'%m.group(0).strip()[:260])
            if s['id'] in d: print('    tried before, and a page would not open: "%s". Try another road to it, or another source.'%re.sub(r'^(?:Later|Looked): ','',d[s['id']][4])[:240])
            for l in (s.get('links') or [])[:6]:
                if isinstance(l,(list,tuple)) and len(l)>1: print('    - %s: %s'%(str(l[0])[:60],l[1]))
        if len(W)>n: print('\nThat is %d, the most handed out at a time. Read these, then ask again: the list comes in a new order and leaves out what you recorded.'%n)
        if not W: print('Nothing waits.')
        else: print('\nWhile a source is open, what it says of a FIRE, of who laid the cornerstone, of Masons and of the cost can ride along with set or none:  --fact fire "1871 rebuilt" (rebuilt|damaged|replaced|ruin) --fact laid_by "<who>" --fact masonic cornerstone --fact cost "$85,000" --fact floors 3  (python3 tools/facts.py keys). Only what the source says.')
        sys.exit(0)
    if a[:1]==['list']:
        d=allrows(); S={s['id']:s for s in sites()}; N=NM.load()
        for k in sorted(d):
            if R.later(d[k]): print('%-44s to try again: a page would not open'%k[:44]); continue
            if R.looked(d[k]): print('%-44s looked, no date found'%k[:44]); continue
            b=mark(d[k],S.get(k),N); print('%-44s %s%s%s'%(k[:44],b['t'],'  [fast]' if b.get('q') else '','  [seems impossible]' if b.get('i') else ''))
        print('%d place(s).'%len(d)); sys.exit(0)
    if a[:1]==['find']:
        d=allrows(); n=0
        for s in sites():
            if s['id'] in d: continue
            t=' '.join(str(s.get(k) or '') for k in('story','look')); m=re.search(r'[^.]*\b(corner-?stone (?:was )?laid|laid the corner-?stone|ground was broken|broke ground|groundbreaking)\b[^.]*\.',t,re.I)
            if m: n+=1; print('%s  (%s, %s; %s)\n    "%s"'%(s['id'],s['name'][:50],s.get('town',''),s.get('years',''),m.group(0).strip()[:300]))
        print('%d place(s) whose write-up names a cornerstone laying or a groundbreaking and that have no dates yet.'%n); sys.exit(0)
    sys.exit(__doc__)
