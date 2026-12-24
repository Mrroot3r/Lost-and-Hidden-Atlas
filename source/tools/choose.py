#!/usr/bin/env python3
"""Choose ground for a "you choose" session so that sessions started together do not pick the same place.
   python3 tools/choose.py                     show the candidates and what is taken; choose nothing
   python3 tools/choose.py --claim <clone>     pick one AT RANDOM among thin regions nobody has taken, and claim it
   python3 tools/choose.py --release <clone>   give the claim up (run it after the pull request is open)
   python3 tools/choose.py --claim <clone> --state ny     the same draw, kept to one state or province (its two-letter key),
                                                          or to several: --state qc,nb,ns,pe,nl
   python3 tools/choose.py --claim <clone> --thinnest     no draw: the state or province with the fewest places that nobody has
                                                          taken (for ONE task that runs alone; several would follow each other)
   python3 tools/choose.py --claim <clone> --state mo,ks --near 39.10,-94.58
                                                          for a task tied to a city: after the draw it names the counties
                                                          NEAREST that point that still have enough left, so the task works outward
   python3 tools/choose.py --claim <clone> --region al    no draw: claim the region you name by its code (refused while another
                                                          session holds it)
   python3 tools/choose.py --claim <clone> --region al --county "Barbour"
                                                          no draw: claim ONE county of it by name, beside whoever else works in
                                                          the state. For a coordinator that hands each of its threads a county.
   python3 tools/choose.py --dry <clone> mo "<County>" "<why>"   the county you were sent to has nothing you can use: mark it
                                                          dry for thirty days (no session is sent there again) and be given
                                                          the next counties. Twice in one session at most.
   python3 tools/choose.py --skip <clone> mo <number> gone|nosource|notwanted|onatlas "<why>"
                                                          set ONE listing aside for a year (pulled down; nothing readable;
                                                          not what the Atlas is after; already on the Atlas, give its id)
   python3 tools/choose.py --wet <clone> mo:pettis         (owner or maintainer) take a dry mark back
What is left is counted by tools/gaps.py (National Register listings the Atlas does not have, county by county); a county
with fewer than eight is never offered. Run nothing in a county the draw did not name unless you hold a source for it.
Why random: "take the thinnest region" is the same answer for every session, so four sessions started in one hour all
took the same county. A claim is one line added to claims.txt on the repository's "claims" branch, pushed at once. Git refuses the second of
two pushes made at the same moment, and that session reads again and picks other ground, so two sessions cannot hold
the same region. A claim lapses after eight hours. Ground named in an open pull request counts as taken too.
A region is thin when it has few places; regions in the states the tools know best (leaf-off imagery, LiDAR, old town
centres) are twice as likely to come up, and a state with rows waiting in LEADS.md half as likely again. After the draw it
names up to three old town centres in the region that have no Atlas place yet, drawn at random from the better half:
old centres are where the mills, depots, churches and oldest buildings are, and naming them stops every session reasoning
its way to the same county seat. After the claim, run  python3 tools/start.py "<one of those towns, or the start city>".
From a copy of the repository (a contributor's fork) the claim cannot reach the owner's repository; the draw still
works, and the open pull requests it reads are the owner's."""
import sys,os,re,json,time,random,subprocess,urllib.request,datetime
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); os.chdir(W); sys.path.insert(0,HERE)
REPO='Mrroot3r/Lost-and-Hidden-Atlas'
def api(path):
    for k in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/%s/%s'%(REPO,path),headers={'User-Agent':'lost-hidden-atlas-research/1.0','Accept':'application/vnd.github+json'}),timeout=30))
        except Exception as e: err=e; time.sleep(2+2*k)
    raise err
def git(clone,*a): return subprocess.run(['git','-C',clone]+list(a),capture_output=True,text=True)
if not os.path.exists('build/sites.json'): subprocess.run([sys.executable,'tools/build_sites.py'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
from states import STATES
S=json.load(open('build/sites.json')); cnt={}
for s in S: cnt[s['reg']]=cnt.get(s['reg'],0)+1
DEEP={'ny','ma','vt','ct','nh','ri','nj','pa','me'}
REG=[(c,l,st['name'],st['k']) for st in STATES for c,l in st['regions']]
BR='claims'      # one long-lived branch holding claims.txt: "region  UTC time  tag" a line. Pushing to it is the lock:
                 # git refuses the second of two pushes made from the same state, and that session reads again and re-picks.
def read_claims(clone):
    """(lines, parent commit or None), fresh from the remote"""
    git(clone,'fetch','-q','origin','+refs/heads/%s:refs/remotes/origin/%s'%(BR,BR))
    par=git(clone,'rev-parse','-q','--verify','refs/remotes/origin/'+BR).stdout.strip() or None
    txt=git(clone,'show','refs/remotes/origin/%s:claims.txt'%BR).stdout if par else ''
    return [l for l in txt.split('\n') if l.strip()],par
def write_claims(clone,lines,par,msg):
    blob=subprocess.run(['git','-C',clone,'hash-object','-w','--stdin'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.strip()
    tree=subprocess.run(['git','-C',clone,'mktree'],input='100644 blob %s\tclaims.txt\n'%blob,capture_output=True,text=True).stdout.strip()
    com=git(clone,'-c','user.name=atlas-session','-c','user.email=noreply@anthropic.com','commit-tree',tree,*(['-p',par] if par else []),'-m',msg).stdout.strip()
    return git(clone,'push','origin','%s:refs/heads/%s'%(com,BR))
def live(lines):
    """claims made in the last 8 hours and not released: ground -> [who]. Ground is a region's code or, for a claim made by name
    on one county, '<state key>:<county>' (tools/dry.py live_claims, test tools/claim_test.py)"""
    import dry
    return dry.live_claims(lines)
def open_prs():
    r=subprocess.run(['gh','api','repos/%s/pulls?state=open&per_page=50'%REPO],capture_output=True,text=True) if subprocess.run(['which','gh'],capture_output=True).returncode==0 else None
    if r is not None and r.returncode==0: return json.loads(r.stdout)
    return api('pulls?state=open&per_page=50')
def taken(clone=None):
    """region code -> why it is taken"""
    out={}
    if clone: out=live(read_claims(clone)[0])
    else:
        try:
            import base64; out=live(base64.b64decode(api('contents/claims.txt?ref='+BR)['content']).decode().split('\n'))
        except Exception: pass
    try:
        import claims_pr      # which regions a title and a branch name take: tools/claims_pr.py (test tools/choose_test.py)
        for p in open_prs():
            for c in claims_pr.regions_named(p['title'],p['head']['ref'],STATES): out.setdefault(c,[]).append('open pull request #%d'%p['number'])
    except Exception as e: print('(The open pull requests could not be listed: %s. Look at them on GitHub before trusting this list.)'%str(e)[:60])
    return out
def lead_states(clone):
    """states with rows waiting in LEADS.md: the two-letter state at the end of a row's "Where" column"""
    out=set(); ks={st['k'] for st in STATES}
    try:
        for l in open(os.path.join(clone,'LEADS.md'),encoding='utf-8') if clone else ():
            col=l.split('|')
            if len(col)>3:
                for m in re.findall(r',\s*([A-Z]{2})\b',col[2]):
                    if m.lower() in ks: out.add(m.lower())
    except Exception: pass
    return out
def pick(tk,leads=()):
    cand=[(c,l,sn,k) for c,l,sn,k in REG if c not in tk and (not ONLY or k in ONLY.split(','))]
    if not cand: sys.exit('Every region of %s is taken just now (%s). Wait for a claim to lapse, or work on leads or pins there instead.'%(ONLY.upper(),', '.join(sorted(c for c,l,sn,k in REG if k in ONLY.split(',')))))
    if THIN:      # the state or province with the fewest places of all, and in it the region with the fewest; a tie is settled by lot
        tot={}
        for c,l,sn,k in REG: tot[k]=tot.get(k,0)+cnt.get(c,0)
        r=random.SystemRandom(); return min(cand,key=lambda x:(tot[x[3]],cnt.get(x[0],0),r.random()))
    w=[(2.0 if k in DEEP else 1.0)*(1.5 if k in leads else 1.0)/(cnt.get(c,0)+3) for c,l,sn,k in cand]
    return random.SystemRandom().choices(cand,weights=w,k=1)[0]
def km(a,b,c,d):
    import math
    return math.hypot((a-c)*111.2,(b-d)*111.2*math.cos(math.radians(a)))
def centres(reg,st):
    """up to three old town centres (tools/pockets.py) in this region with no Atlas place within 4 km, at random from the
    better half by score. In a state with several regions a centre counts for the region of the nearest Atlas place."""
    try: P=json.load(open('build/pockets.json',encoding='utf-8'))['k']
    except Exception: return []
    mine=[s for s in S if s['reg']==reg]; same=[s for s in S if any(c==s['reg'] for c,l,sn,k in REG if k==st)]
    multi=sum(1 for c,l,sn,k in REG if k==st)>1
    out=[]
    for r in P:
        if r[8]!=st or r[10]!='c': continue
        if multi:
            if not same: continue
            near=min(same,key=lambda s:km(r[0],r[1],s['lat'],s['lon']))
            if near['reg']!=reg: continue
        if any(abs(s['lat']-r[0])<0.05 and km(r[0],r[1],s['lat'],s['lon'])<4 for s in S): continue
        out.append(r)
    out.sort(key=lambda r:-r[11]); out=out[:max(3,len(out)//2)]
    return random.SystemRandom().sample(out,min(3,len(out)))
a=sys.argv[1:]
ONLY=''
NEAR=None
if '--near' in a:
    i=a.index('--near')
    try: NEAR=tuple(float(x) for x in a[i+1].split(','))
    except Exception: sys.exit('--near wants a point as  lat,lon  with no space, such as 39.10,-94.58')
    del a[i:i+2]
import dry
def counties(st,lines):
    """what tools/gaps.py says of this state, as lines to print, and the counties offered"""
    try:
        import gaps
        g,name=gaps.left(st,lines)
        if g is None: return ['What is left could not be counted for this ground ('+name+') Judge it from start.py and the sources you can open in the first ten minutes.'],None
        pf=os.path.join(W,'.passed'); passed=open(pf).read().split() if os.path.exists(pf) else []
        held={k:v for k,v in dry.live_claims(lines).items() if k.startswith(st+':')}      # counties another session claimed by name: not offered
        ls,nx=gaps.table_lines(st,g,dry.dry_regions(lines),NEAR,passed=passed+sorted(held))
        if held:
            names={dry.key(st,c):c for c in dry.county_table(g)}
            ls.append('Held by name just now by another session (do not go there): '+'; '.join('%s (%s)'%(names.get(k,k.split(':',1)[1]),', '.join(v)) for k,v in sorted(held.items())))
        return ls,nx
    except Exception as e: return ['(What is left could not be counted: %s.)'%str(e)[:80]],None
def state_of(reg): return next(k for c,l,sn,k in REG if c==reg)
if a[:1]==['--wet']:
    clone,k=a[1],a[2].lower()
    for i in range(5):
        lines,par=read_claims(clone)
        if write_claims(clone,lines+['wet %s %s owner'%(k,datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S'))],par,'wet '+k).returncode==0: print('Taken back: %s is no longer marked dry.'%k); sys.exit(0)
        time.sleep(1+i)
    sys.exit('The change could not be pushed.')
if a[:1]==['--skip']:
    if len(a)<6 or a[4] not in dry.KINDS or not re.fullmatch(r'\d{8,9}',a[3]) or len(a[5].strip())<4: sys.exit('Set one listing aside:  python3 tools/choose.py --skip <clone> <state key> <reference number> gone|nosource|notwanted|onatlas "<why: what says it is gone / what you tried / why not wanted / the Atlas id it already has>"')
    clone,st,ref,kind,why=a[1],a[2].lower(),a[3],a[4],a[5]; sf=os.path.join(W,'.skips'); done=int(open(sf).read().strip() or 0) if os.path.exists(sf) else 0
    if not dry.may_skip(done): sys.exit('This session has set %d listings aside, which is the most one session may. Leave the rest for the next.'%done)
    now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S'); tag=(open(os.path.join(W,'.claim')).read().split()[2] if os.path.exists(os.path.join(W,'.claim')) else 'none')
    # First into this session's own tools/skip_<four letters>.py, which goes out with its pull request: a session that may not
    # push to the claims branch (a thread of a project) used to lose the record here. Then to the claims branch as before, where
    # the session may push there, so that others see it at once.
    import steady
    mine=os.path.join(W,'tools','skip_%s.py'%steady.key(os.path.join(W,'.skipkey')))
    dry.write_skip(mine,'%s:%s'%(st,ref),(kind,now,re.sub(r'\s+',' ',why).strip()[:200])); open(sf,'w').write(str(done+1))
    print('Set aside for a year: %s %s (%s). It no longer counts as left.'%(st.upper(),ref,kind))
    print('Recorded in tools/%s, which goes out with your pull request (publish.sh takes it) and counts for every session once that merges.'%os.path.basename(mine))
    pushed=False; said=''
    for i in range(5):
        lines,par=read_claims(clone)
        r=write_claims(clone,lines+['skip %s:%s %s %s %s %s'%(st,ref,now,tag,kind,re.sub(r'\s+','_',why)[:140])],par,'skip %s:%s'%(st,ref))
        if r.returncode==0: pushed=True; break
        said=(r.stderr.strip().split('\n') or [''])[-1][:90]
        if not ('fetch first' in r.stderr or 'non-fast-forward' in r.stderr or '[rejected]' in r.stderr): break      # refused outright ("[remote rejected]"), not beaten to it by another session: asking again changes nothing
        time.sleep(1+i)
    print('Also recorded on the "claims" branch, so other sessions see it at once.' if pushed else 'The "claims" branch could not be pushed from this session (%s), so other sessions see the skip when your pull request merges and not before. There is nothing more to do.'%(said or 'no reason given'))
    sys.exit(0)
if a[:1]==['--dry']:
    LEAVE='--leave' in a
    if LEAVE: a.remove('--leave')
    if len(a)<5 or not any(k==a[2].lower() for c,l,sn,k in REG): sys.exit('Say which state, which county and why:  python3 tools/choose.py --dry <clone> <state key> "<County>" "<what you tried and why nothing came of it>"   (the state key is two letters, mo or ks; Jackson County is in both Missouri and Kansas, and a mark once went on the wrong one)')
    clone,st,county,why=a[1],a[2].lower(),a[3].replace(' County','').replace(' county',''),a[4]; f=os.path.join(W,'.claim'); rf=os.path.join(W,'.redraws')
    if not os.path.exists(f): sys.exit('No claim is recorded in this workspace: claim ground first.')
    if NEAR is None and os.path.exists(os.path.join(W,'.near')): NEAR=tuple(float(x) for x in open(os.path.join(W,'.near')).read().split(','))
    reg,stamp,tag=open(f).read().split(); done=int(open(rf).read().strip() or 0) if os.path.exists(rf) else 0
    if not dry.may_redraw(done): sys.exit('This session has already given ground up %d times. Do not draw again: publish what you have if it is one place or more, or stop with nothing, and say in your report that three pieces of ground in a row came up empty and which they were.'%done)
    import gaps
    lines0=read_claims(clone)[0]; g,name=gaps.left(st,lines0); n=None if g is None else sum(1 for r in g if (r.get('county') or '').lower()==county.lower())
    if n is not None and not dry.can_mark(n):
        if not LEAVE: sys.exit('%s County, %s still has %d listings the Atlas does not have: that is not dry ground, so it is not marked. Before you leave it, read about them:  python3 tools/gaps.py %s "%s"  then  python3 tools/form.py <number> <number> ...  (the Park Service\'s record always answers, and most of Missouri\'s forms read at the state\'s new address). Set aside each one that is gone, unreadable or not wanted with  --skip , so the count comes down for everyone. If you have done that and still cannot make a batch, leave WITHOUT marking: run this same command again with  --leave  at the end.'%(county,name,n,st,county))
        open(os.path.join(W,'.passed'),'a').write(dry.key(st,county)+'\n'); open(rf,'w').write(str(done+1))
        print('Left without a mark: %s County, %s (%d listings still there for a session with better sources). Say in your note what you tried.'%(county,name,n))
        ls,nx=counties(st,lines0)
        for l in ls: print(l)
        if not nx: print('Nothing is left to offer in this state. Release and draw again:  python3 tools/choose.py --release %s   then   python3 tools/choose.py --claim %s'%(clone,clone))
        sys.exit(0)
    now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S'); k=dry.key(st,county)
    for i in range(5):
        lines,par=read_claims(clone)
        if write_claims(clone,lines+['dry %s %s %s %s %s'%(k,now,tag,'?' if n is None else n,re.sub(r'\s+','_',why)[:120])],par,'dry '+k).returncode==0: break
        time.sleep(1+i)
    else: sys.exit('The mark could not be pushed. Leave the county all the same and say so in your note.')
    open(rf,'w').write(str(done+1))
    print('Marked dry for %d days: %s County, %s (%s left).'%(dry.DAYS,county,name,'?' if n is None else n))
    print('Write one line about it in your note under Tips. Throw away nothing you already wrote up: a place with its sources read still goes in your batch.')
    ls,nx=counties(st,read_claims(clone)[0])
    for l in ls: print(l)
    if not nx: print('Nothing is left to offer in this state. Release and draw again:  python3 tools/choose.py --release %s   then   python3 tools/choose.py --claim %s'%(clone,clone))
    elif not dry.may_redraw(done+1): print('That was this session\'s last change of ground.')
    sys.exit(0)
THIN='--thinnest' in a
if THIN: a.remove('--thinnest')
REGION=COUNTY=None      # ground named by the session, not drawn: --region <code> [--county "<County>"]
for _o in ('--region','--county'):
    if _o in a:
        i=a.index(_o)
        if i+1>=len(a): sys.exit('%s wants a name after it:  --region al   --county "Barbour"'%_o)
        if _o=='--region': REGION=a[i+1].lower()
        else: COUNTY=a[i+1]
        del a[i:i+2]
if COUNTY and not REGION: sys.exit('Say which region the county is in:  python3 tools/choose.py --claim <clone> --region <code> --county "%s"   (the code is the state\'s two letters where the state is one region)'%COUNTY)
if '--state' in a:
    i=a.index('--state'); ONLY=a[i+1].lower(); del a[i:i+2]
    for _k in ONLY.split(','):
        if not any(k==_k for c,l,sn,k in REG): sys.exit('No state or province has the key "%s". Keys are two letters, such as ny, ma, pa, on; several are joined with commas (qc,nb,ns).'%_k)
if a[:1]==['--release']:
    clone=a[1]; f=os.path.join(W,'.claim')
    if not os.path.exists(f): sys.exit('No claim is recorded in this workspace.')
    reg,stamp,tag=open(f).read().split()
    for k in range(5):
        lines,par=read_claims(clone)
        if write_claims(clone,lines+['released %s %s'%(stamp,tag)],par,'release '+reg).returncode==0: os.remove(f); print('Released the claim on '+reg+'.'); sys.exit(0)
        time.sleep(1+k)
    print('The release could not be pushed; the claim lapses by itself eight hours after it was made.'); sys.exit(0)
if a[:1]==['--claim'] and REGION:
    # Ground claimed by name (December 23, 2026): no draw. A coordinator that hands each of its threads a county had no way to
    # have them say so: the draw gave other ground, and a state of one region could be held by one session at a time.
    clone=a[1]
    if os.path.exists(os.path.join(W,'.claim')): sys.exit('This workspace already holds a claim: '+open(os.path.join(W,'.claim')).read().strip()+'. Work on that, or --release it first.')
    REGS={c:(l,sn,k) for c,l,sn,k in REG}; known=None; g=None
    if REGION in REGS:
        try:
            import gaps
            g,_nm=gaps.left(REGS[REGION][2],read_claims(clone)[0]); known=None if g is None else sorted(k for k in dry.county_table(g) if k!='?')
        except Exception: g=None; known=None
    pushed=False; said=''
    for attempt in range(8):
        lines,par=read_claims(clone); ground,why=dry.claim_by_name(REGS,taken(clone),REGION,COUNTY,known if COUNTY else None)
        if not ground: sys.exit(why)
        stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S'); tag='%04x'%random.SystemRandom().randrange(65536)
        r=write_claims(clone,lines+['%s %s %s'%(ground,stamp,tag)],par,'claim '+ground)
        if r.returncode==0: pushed=True; break
        said=(r.stderr.strip().split('\n') or [''])[-1][:90]
        if not ('fetch first' in r.stderr or 'non-fast-forward' in r.stderr or '[rejected]' in r.stderr): break      # refused outright ("[remote rejected]"), not beaten to it by another session: asking again changes nothing
        time.sleep(random.SystemRandom().uniform(0.5,2.5))      # another session wrote first: read again, and the ground may now be theirs
    l,sn,k=REGS[REGION]
    open(os.path.join(W,'.claim'),'w').write('%s %s %s'%(REGION,stamp,tag))      # kept even when the push was refused, so --dry and --release know the ground
    if os.path.exists(os.path.join(W,'.near')): os.remove(os.path.join(W,'.near'))
    cname=None if ':' not in ground else next((c for c in (known or []) if dry.key(k,c)==ground),re.sub(r'(?i)\s+county$','',COUNTY.strip()))
    nleft=None if (g is None or cname is None) else sum(1 for x in g if (x.get('county') or '')==cname)
    print('CLAIMED BY NAME: region %s = %s, %s (%d places so far)%s.'%(REGION,l,sn,cnt.get(REGION,0),'' if cname is None else ', %s County'%cname+('' if nleft is None else ' (%d National Register listing(s) the Atlas does not have)'%nleft)))
    if pushed: print('Claimed on the "claims" branch. Run  python3 tools/choose.py --release %s  once your pull request is open.'%clone)
    else: print('The claim could not be recorded on the "claims" branch from this session (%s), so no other session can see it: whoever gave you this ground is the only one who knows you have it. Work it all the same.'%(said or 'no reason given'))
    if cname is None:
        ls,nx=counties(k,read_claims(clone)[0])
        print('WHAT IS LEFT in %s (National Register listings the Atlas does not have; tools/gaps.py):'%sn)
        for x in ls: print('  '+x)
        if nx: print('  Work in ONE of those counties. See its listings:  python3 tools/gaps.py %s "<County>"   If after the first ten minutes fewer than %d of them have a source you can read, give it up:  python3 tools/choose.py --dry %s %s "<County>" "<why>"'%(k,dry.LIMIT,clone,k))
    else:
        if g is None: print('  What is left there could not be counted (no National Register list for %s in this workspace): judge the county from start.py and the sources you can open in the first ten minutes.'%sn)
        print('  See its listings:  python3 tools/gaps.py %s "%s"   If after the first ten minutes fewer than %d of them have a source you can read, tell whoever gave you the county, or give it up:  python3 tools/choose.py --dry %s %s "%s" "<why>"'%(k,cname,dry.LIMIT,clone,k,cname))
    print('  Read about a listing by every road at once:  python3 tools/form.py <number> ...   One that is gone, unreadable, not wanted or already on the Atlas:  python3 tools/choose.py --skip %s %s <number> gone|nosource|notwanted|onatlas "<why>"'%(clone,k))
    print('Wanted: interesting old buildings and what is left of them, of any kind and any age (the 1700s and earlier are welcome), standing as much as ruined. Take what is most worth a visit there, not one kind of thing.')
    print('Before researching run  python3 tools/start.py "<Town, %s>"  for a town in it: a place takes the region code its neighbours already carry, which start.py prints.'%sn)
    print('Use a file name and batch key that start with the region code and end in four random letters, such as data_%s_%s.py with key %s_xxxx.'%(REGION,''.join(random.SystemRandom().choice('abcdefghjkmnpqrstvwxyz') for _ in range(4)),REGION))
    sys.exit(0)
if a[:1]==['--claim']:
    clone=a[1]
    if os.path.exists(os.path.join(W,'.claim')): sys.exit('This workspace already holds a claim: '+open(os.path.join(W,'.claim')).read().strip()+'. Work on that, or --release it first.')
    pushed=False
    for attempt in range(8):
        lines,par=read_claims(clone); tk=taken(clone); c,l,sn,k=pick(tk,lead_states(clone))
        stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S'); tag='%04x'%random.SystemRandom().randrange(65536)
        r=write_claims(clone,lines+['%s %s %s'%(c,stamp,tag)],par,'claim '+c)
        if r.returncode==0: pushed=True; open(os.path.join(W,'.claim'),'w').write('%s %s %s'%(c,stamp,tag)); break
        if 'rejected' in r.stderr or 'fetch first' in r.stderr or 'non-fast-forward' in r.stderr: time.sleep(random.SystemRandom().uniform(0.5,2.5)); continue     # another session wrote first: read again and pick again
        print('The claim could not be pushed (%s). Chosen at random all the same.'%(r.stderr.strip().split('\n')[-1][:90])); break
    if NEAR: open(os.path.join(W,'.near'),'w').write('%s,%s'%NEAR)      # kept for --dry, which offers the next counties nearest the same point
    elif os.path.exists(os.path.join(W,'.near')): os.remove(os.path.join(W,'.near'))
    hubs=[h for h in json.load(open('build/hubs.json')) if h.get('st')==k] if os.path.exists('build/hubs.json') else []
    print('CHOSEN: region %s = %s, %s (%d places so far).'%(c,l,sn,cnt.get(c,0)))
    if pushed: print('Claimed on the "claims" branch. Run  python3 tools/choose.py --release %s  once your pull request is open.'%clone)
    ls,nx=counties(k,read_claims(clone)[0])
    print('WHAT IS LEFT in %s (National Register listings the Atlas does not have; tools/gaps.py):'%sn)
    for l in ls: print('  '+l)
    if nx: print('  A place takes the region code its neighbours already carry (start.py prints it for the town you pick), which may not be the code drawn here: a claim holds a turn in the state, the county is where you work.')
    if nx: print('  Work in ONE of those counties. See its listings:  python3 tools/gaps.py %s "<County>"   If after the first ten minutes fewer than %d of them have a source you can read, give it up:  python3 tools/choose.py --dry %s %s "<County>" "<why>"'%(k,dry.LIMIT,clone,k))
    if nx: print('  Read about a listing by every road at once:  python3 tools/form.py <number> ...   One that is gone, unreadable, not wanted or already on the Atlas:  python3 tools/choose.py --skip %s %s <number> gone|nosource|notwanted|onatlas "<why>"'%(clone,k))
    tc=centres(c,k)
    if tc: print('Old town centres there with no Atlas place yet (drawn at random; take one, or the country round it): '+'; '.join('%s (%.3f, %.3f)'%(r[7],r[0],r[1]) for r in tc))
    print('Wanted: interesting old buildings and what is left of them, of any kind and any age (the 1700s and earlier are welcome), standing as much as ruined. Take what is most worth a visit there, not one kind of thing.')
    print('Work anywhere inside that region: pick a town or county in it and run  python3 tools/start.py "<Town, %s>"'%sn+(('   (start cities in the state: '+', '.join(h['name'] for h in hubs[:3])+')') if hubs else ''))
    print('Use reg=\'%s\', and a file name and batch key that start with it and end in four random letters, such as data_%s_%s.py with key %s_xxxx.'%(c,c,''.join(random.SystemRandom().choice('abcdefghjkmnpqrstvwxyz') for _ in range(4)),c))
    sys.exit(0)
tk=taken()
print('Regions, thinnest first (x2 = twice as likely to be drawn; TAKEN = claimed or in an open pull request):')
for c,l,sn,k in sorted(REG,key=lambda r:cnt.get(r[0],0))[:45]: print('  %-6s %-34s %-16s %3d %s %s'%(c,l[:34],sn[:16],cnt.get(c,0),'x2' if k in DEEP else '  ','TAKEN: '+', '.join(tk[c])[:60] if c in tk else ''))
try:
    import base64; _d=dry.dry_regions(base64.b64decode(api('contents/claims.txt?ref='+BR)['content']).decode().split('\n'))
    if _d: print('Counties marked dry (passed over for %d days): '%dry.DAYS+'; '.join('%s (%s)'%(k,v) for k,v in sorted(_d.items())))
except Exception: pass
if tk: print('Taken now: '+'; '.join('%s (%s)'%(c,', '.join(v)[:50]) for c,v in tk.items()))
print('To choose and claim one at random:  python3 tools/choose.py --claim <path to the clone>   To claim ground you were given by name:  --claim <clone> --region <code> [--county "<County>"]')
