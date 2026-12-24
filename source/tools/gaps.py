#!/usr/bin/env python3
"""What is left to add, county by county: National Register listings the Atlas does not have.
   python3 tools/gaps.py mo                       Missouri: how many listings are left in each county, most first
   python3 tools/gaps.py mo "Pettis"              the listings left in Pettis County (name, kind, town, point, reference)
   python3 tools/gaps.py mo --near 39.10,-94.58   the counties nearest that point with enough left to work, nearest first
   python3 tools/gaps.py mo --districts 12        the historic districts left in the state, a town's own centre first (the towns job)
Run it BEFORE researching, right after the claim (tools/choose.py prints the same table for the state it drew). It takes
under a minute and stands in for the comparison several sessions wrote for themselves; one spent an hour on it.
A listing counts as left unless the Atlas has it: a place of the same name within 3 km; a place on the listing's own point
(15 m); a place within 300 m whose name agrees with it once the words every building shares and the town's name are taken
out (all of one name's words among the other's, or two in common; one is enough within 50 m); for a district, the town's own
entry within 300 m; or a place within 3 km that cites the listing's reference number. Being near another place is not having
it (until December 23, 2026 it was, and in a downtown that hid most of what was left). The rule is has() in tools/dry.py.
Archaeological sites are left out. Fewer than eight left in a county: do not start there. Counties marked DRY were given
up by a session in the last thirty days (tools/choose.py --dry) and are passed over.
The Register is not the only source (a town's walking tour, Clio, a county survey, the old town centres start.py
prints): a county with few listings left may still be worth a batch if you have such a source IN HAND, never on the hope
of finding one. Many listings are plain houses and apartment blocks: take what is worth a visit.
The Canadian provinces have no such list here, so nothing can be counted for them."""
import sys,os,re,json,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); os.chdir(W); sys.path.insert(0,HERE)
import dry
from states import STATES
def claim_lines():
    """the lines of claims.txt on the repository's "claims" branch (claims, dry counties, listings set aside), or []"""
    try:
        import base64,urllib.request
        j=json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/Mrroot3r/Lost-and-Hidden-Atlas/contents/claims.txt?ref=claims',headers={'User-Agent':'lost-hidden-atlas-research/1.0'}),timeout=30))
        return base64.b64decode(j['content']).decode().split('\n')
    except Exception: return []
def state_says_gone(st,reg):
    """reference numbers the state's own index marks demolished or delisted (Missouri's does, beside each listing)"""
    if st!='mo': return set()
    try:
        import form
        ix=[e for e in form.mo_index() if re.search(r'demolish|delist|removed|razed|destroyed',e['rest'],re.I)]
        if not ix: return set()
        by={}
        for r in reg: by.setdefault(form._words(r['n']),[]).append(str(r.get('ref','')))
        return {x for e in ix for x in by.get(form._words(e['name']),[])}
    except Exception: return set()
def set_aside(st,lines,folder=None,now=None):
    """the reference numbers of this state's listings that a session set aside within the year (choose.py --skip): those on the
    claims branch (lines) and those in the sessions' own tools/skip_*.py, which reach every session when a pull request merges"""
    both=dict(dry.skipped(lines,now)); both.update(dry.skipped_files(folder or HERE,now))
    return {k.split(':',1)[1] for k in both if k.startswith(st+':')}
def atlas():
    """the places the Atlas has for this count: those on the map, and those taken off it (tools/off.py; build/off.json),
    so that a listing the owner did not want is not handed out as missing and researched a second time"""
    S=json.load(open('build/sites.json',encoding='utf-8'))
    return S+(json.load(open('build/off.json',encoding='utf-8')) if os.path.exists('build/off.json') else [])
def left(st,lines=None):
    """(listings left in the state, or None when it cannot be measured; the state's name or why not).
    Listings a session set aside (choose.py --skip) and those the state's index marks demolished are not counted."""
    S=next((s for s in STATES if s['k']==st),None)
    if S is None: return None,'No state has the key "%s" (two letters, such as mo, ks, ny).'%st
    f='cache/nrhp/%s.json'%st; _why=''
    if not os.path.exists(f):      # the download's failure used to be thrown away, so a session saw "no list" with no reason (the asylum pass, November 28, 2026)
        try:
            _r=subprocess.run([sys.executable,'tools/nrhp_state.py',S['name'].upper(),st],capture_output=True,text=True,timeout=600)
            if _r.returncode: _why=([l for l in ((_r.stderr or '')+(_r.stdout or '')).strip().split('\n') if l.strip()] or [''])[-1][:160]
        except Exception as _e: _why=str(_e)[:160]
    if not os.path.exists(f): return None,'There is no National Register list for %s here: a Canadian province, or the Park Service\'s map service did not answer from this workspace%s. The count by county cannot be made this session; work from tools/start.py and the open leads, and say so in your note.'%(S['name'],' ('+_why+')' if _why else '')
    if not os.path.exists('build/sites.json'): subprocess.run([sys.executable,'tools/build_sites.py'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    reg=json.load(open(f,encoding='utf-8')); lines=claim_lines() if lines is None else lines
    skip=set_aside(st,lines)|state_says_gone(st,reg)
    return dry.gaps(reg,atlas(),None,skip=skip),S['name']
def table_lines(st,g,dry_now,near=None,n=3,passed=()):
    """the lines choose.py and this tool print: where to go, and where not to"""
    t=dry.county_table(g); out=[]
    nx=dry.next_counties(t,st,dict(dry_now,**{k:'left by this session' for k in passed}),near=near,n=n)
    if nx: out.append(('Nearest counties with enough left: ' if near else 'Counties to take (drawn by lot among those with enough left): ')+'; '.join('%s (%d left, round %.2f,%.2f)'%(c,v['left'],v['lat'],v['lon']) for c,v in nx))
    else: out.append('NO county of this state has %d or more listings left that is not marked dry. Draw other ground.'%dry.LIMIT)
    thin=sorted(c for c,v in t.items() if v['left']<dry.LIMIT); dd=sorted(c for c in t if dry.key(st,c) in dry_now)
    if dd: out.append('Marked DRY (given up in the last %d days; do not go there): '%dry.DAYS+', '.join(dd))
    out.append('Counties not named here have fewer than %d left or none: do not start a batch in one of them on Register lists alone.'%dry.LIMIT)
    return out,nx
CORE=re.compile(r'(?i)\b(downtown|commercial|business|main street|courthouse|public square|town square|square|village|town|townsite|central|old town)\b')
NOTTOWN=re.compile(r'(?i)\b(farm|farmstead|ranch|plantation|hospital|sanatorium|school|college|university|campus|cemetery|mill|mills|mine|mines|mining|camp|park|fort|estate|church|mission|parish|flats|apartments?|homestead|station|depot|bridge|dam|works|plant|factory|company|brewery|quarry|fairgrounds?|airport|arsenal|prison|penitentiary|asylum|orphanage|lodge|resort|hotel|library|suburb|subdivision|addition|parks|boulevards?|parkway)\b')
SMALL=10      # a district that is not a town's centre is listed only with this many buildings on record: fewer is a farm, a row of flats, one street of houses
def districts(g):
    """the historic districts among the listings left, for the towns job (PROMPTS.md, job 14). The Register calls a town's old centre a
    district, and a farm with four barns, and a suburb of four thousand houses. A town's own centre comes first: a district named
    for its town, or for a downtown, a main street, a square, a village, and not for a farm, a hospital, a mill. The rest follow when
    they are big enough to be a place and not a property. Each group is in a fresh order every time, so two runs seldom start alike."""
    import random
    a=[]; b=[]
    for r in g:
        if r.get('k')!='district' or re.search(r'(?i)\((boundary|additional documentation)',str(r.get('n') or '')): continue      # a boundary increase is a change to a district, not another one
        n=str(r.get('n') or ''); town=re.sub(r'\s*\(.*\)\s*$','',str(r.get('town') or '')).strip(); cb=r.get('cb')
        named=bool(town) and re.search(r'(?i)(?<![a-z])'+re.escape(town)+r'(?![a-z])',n) is not None
        core=(named or bool(CORE.search(n))) and not NOTTOWN.search(n)
        if core: a.append(dict(r,core=True))
        elif isinstance(cb,(int,float)) and cb>=SMALL: b.append(dict(r,core=False))
    random.shuffle(a); random.shuffle(b); return a+b
def district_lines(st,name,g,n=12):
    """what `gaps.py <state> --districts` prints"""
    D=districts(g); out=['%s: %d historic district(s) the Atlas does not have, %d of them a town\'s own centre. Here are %d:'%(name,len(D),sum(1 for r in D if r['core']),min(n,len(D)))]
    for r in D[:n]: out.append('  %-9s %-52s %s, %s County  %s  %.5f,%.5f  nearest Atlas place %.1f km%s'%(r.get('ref',''),str(r['n'])[:52],(r.get('town') or '?')[:22],r.get('county') or '?','%d buildings'%r['cb'] if isinstance(r.get('cb'),(int,float)) else 'size not on record',r['lat'],r['lon'],(r.get('far') or 0)/1000,'   TOWN CENTRE' if r['core'] else ''))
    out.append('Read about one with  python3 tools/form.py <number>  (the record, the form, the state\'s copy). Check its name and its town against the place lists before writing (grep the id too): the town may be on the map already under another name.')
    out.append('One that is not a place to walk (a farm, a campus), is gone, has nothing readable, or is on the Atlas already:  python3 tools/choose.py --skip <clone> %s <number> gone|nosource|notwanted|onatlas "<why or the Atlas id>"  and take the next.'%st)
    return out
if __name__=='__main__':
    a=sys.argv[1:]; near=None
    if '--near' in a:
        i=a.index('--near'); near=tuple(float(x) for x in a[i+1].split(',')); del a[i:i+2]
    if not a: sys.exit(__doc__)
    st=a[0].lower(); g,name=left(st)
    if g is None: print(name); print('NOT COUNTED. Judge the ground from what start.py prints and the sources you can open in the first ten minutes.'); sys.exit(0)
    if '--districts' in a:
        i=a.index('--districts'); n=int(a[i+1]) if len(a)>i+1 and a[i+1].isdigit() else 12
        print('\n'.join(district_lines(st,name,g,n))); sys.exit(0)
    dn=dry.dry_regions(claim_lines())
    if len(a)>1:
        rows=[r for r in g if (r.get('county') or '').lower()==a[1].lower().replace(' county','')]
        print('%s County, %s: %d National Register listing(s) the Atlas does not have.%s'%(a[1],name,len(rows),'  (marked DRY: '+dn[dry.key(st,a[1])]+')' if dry.key(st,a[1]) in dn else ''))
        for r in rows: print('  %-9s %-48s %-9s %-18s %.5f,%.5f  nearest Atlas place %.1f km'%(r.get('ref',''),r['n'][:48],r['k'],(r.get('town') or '')[:18],r['lat'],r['lon'],r['far']/1000))
        if dry.is_dry(len(rows)): print('Fewer than %d: do not start a batch here on these alone.'%dry.LIMIT)
        else: print('Read about them with  python3 tools/form.py <number> [<number> ...]  (the record, the form, the state\'s copy). Check each name against the place lists before writing (grep the id too): a Register point can be 300 m off the pin. One that is gone, unreadable, not wanted or already on the Atlas:  python3 tools/choose.py --skip <clone> %s <number> gone|nosource|notwanted|onatlas "<why or the Atlas id>"'%st)
        sys.exit(0)
    t=dry.county_table(g)
    print('%s: %d National Register listing(s) the Atlas does not have, in %d counties.'%(name,len(g),len(t)))
    for c,v in sorted(t.items(),key=lambda x:-x[1]['left'])[:30]: print('  %-22s %4d%s'%(c,v['left'],'   DRY' if dry.key(st,c) in dn else ''))
    for l in table_lines(st,g,dn,near)[0]: print(l)
