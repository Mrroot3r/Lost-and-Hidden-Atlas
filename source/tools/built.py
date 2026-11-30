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
   python3 tools/built.py list     everything recorded, with the build time and the mark
   python3 tools/built.py find     places whose write-up names a cornerstone or a groundbreaking and that have no dates yet
Every date comes from a source opened in the session. Where sources disagree, record one and put the other in --note."""
import sys,os,re,json,glob,ast,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import builtrule as R, normals as NM
HEAD='# When a building was begun and finished (tools/built.py writes this file; tools/builtrule.py holds the rules).\n# id: (ground broken, cornerstone laid, finished, which finish, how the dates are known, where sources disagree[, work began])\n'
def read(f):
    s=open(f,encoding='utf-8').read(); return ast.literal_eval(s[s.index('BUILT=')+6:])
def files(): return sorted(glob.glob('tools/built_*.py'))
def allrows():
    d={}
    for f in files(): d.update(read(f))
    return d
def myfile():
    kf='tools/.built_key'
    if not os.path.exists(kf): open(kf,'w').write(''.join(random.SystemRandom().choice('abcdefghjkmnpqrstvwxyz') for _ in range(4)))
    return 'tools/built_%s.py'%open(kf).read().strip()
def write(f,d): open(f,'w',encoding='utf-8').write(HEAD+'BUILT={\n'+''.join(' %r:%r,\n'%(k,tuple(d[k])) for k in sorted(d))+'}\n')
def put(pid,row):
    f=next((g for g in files() if pid in read(g)),None) or myfile()
    d=read(f) if os.path.exists(f) else {}; d[pid]=row; write(f,d); return f
def sites(): return json.load(open('build/sites.json',encoding='utf-8'))
def mark(row,s,N):
    st=NM.nearest(N,s['lat'],s['lon']) if s else None
    return R.site(row,st[3] if st else None,st[0] if st else '')
if __name__=='__main__':
    a=sys.argv[1:]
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
        f=put(pid,row); b=mark(row,S[pid],NM.load())
        print('Recorded in %s: %s  %s%s%s. It goes out with your pull request (tools/publish.sh).'%(f,pid,b['t'],'  [fast]' if b.get('q') else '','  [SEEMS IMPOSSIBLE: cold months %s at %s]'%(b['cm'],b['st']) if b.get('i') else '')); sys.exit(0)
    if a[:1]==['none']:
        if len(a)!=3: sys.exit('python3 tools/built.py none <id> "<what you read, and that it gives no date>"')
        pid=a[1]; row=('','','','',R.LOOKED+re.sub(r'^(?:\s*looked\s*:\s*)+','',a[2].strip(),flags=re.I),'')      # a session that types "Looked:" itself does not get it twice
        if pid not in {s['id'] for s in sites()}: sys.exit('%s is not a place id'%pid)
        p=R.row_problem(row)
        if p: sys.exit('Not recorded: '+p)
        was=allrows().get(pid)
        if was and not R.looked(was): sys.exit('%s already has dates on record; left as it is.'%pid)
        print('Recorded in %s: %s  looked, no date found. It will not be handed out again.'%(put(pid,row),pid)); sys.exit(0)
    if a[:1]==['next']:
        n=int(a[1]) if len(a)>1 and a[1].isdigit() else 20
        d=allrows(); W=[s for s in sites() if R.wants(s) and s['id'] not in d]; random.shuffle(W); W.sort(key=R.rank)      # the sort keeps the shuffle inside each rank
        said=re.compile(r'[^.]*\b(corner-?stone|ground was broken|broke ground|begun|construction began|completed|finished|dedicated|consecrated|opened|built (?:in|between|from))\b[^.]*\.',re.I)
        print('%d place(s) wait for dates; %d of them were built within a year or three by their years and have a source to read. Here are %d:'%(len(W),sum(1 for s in W if R.rank(s)==0),min(n,len(W))))
        for s in W[:n]:
            t=' '.join(str(s.get(k) or '') for k in('story','look')); m=said.search(t)
            print('\n%s\n    %s, %s (%s; %s)'%(s['id'],s.get('name',''),s.get('town',''),s.get('years','') or 'no years',s.get('cat','')))
            if m: print('    the write-up: "%s"'%m.group(0).strip()[:260])
            for l in (s.get('links') or [])[:6]:
                if isinstance(l,(list,tuple)) and len(l)>1: print('    - %s: %s'%(str(l[0])[:60],l[1]))
        if not W: print('Nothing waits.')
        sys.exit(0)
    if a[:1]==['list']:
        d=allrows(); S={s['id']:s for s in sites()}; N=NM.load()
        for k in sorted(d):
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
