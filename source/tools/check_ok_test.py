#!/usr/bin/env python3
"""Warnings a session has looked at and accepted stop being repeated (tools/checked_ok.json).
   python3 tools/check_ok_test.py [<clone>]      run it after changing how check.py makes or silences warnings
What it holds check.py to: a warning about a place's kind or its pin just outside a state outline is printed until that
place's id is in the file with a reason; then it is not printed, the summary says how many were accepted, and an id in
the file that no longer raises any warning is reported so the file can be tidied. Errors are never silenced."""
import sys,os,json,subprocess,tempfile,re
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO=sys.argv[1] if len(sys.argv)>1 else open(os.path.join(W,'.repo')).read().strip()
fails=[]; ran=[0]
def ok(name,cond,extra=''):
    ran[0]+=1
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:160]+']') if extra!='' else ''))
    if not cond: fails.append(name)
def run(okfile):
    env=dict(os.environ,CHECKED_OK=okfile)
    return subprocess.run([sys.executable,os.path.join(W,'tools','check.py'),REPO,'--sources'],capture_output=True,text=True,env=env).stdout
d=tempfile.mkdtemp(); empty=os.path.join(d,'none.json'); open(empty,'w').write('{}')
base=run(empty); warns=re.findall(r'^warning: \S+?:([a-z0-9-]+): (.*)$',base,re.M)
kind=[i for i,t in warns if 'reads as a place of worship' in t]; edge=[i for i,t in warns if 'just outside' in t]
ok('with nothing accepted, kind warnings and state-line warnings are printed',len(kind)>0 and len(edge)>0,f'{len(kind)} kind, {len(edge)} state line')
some=os.path.join(d,'some.json'); json.dump({kind[0]:'looked at: the name is a surname',edge[0]:'on the river that is the state line','no-such-place-id':'gone'},open(some,'w'))
out=run(some); w2=[i for i,t in re.findall(r'^warning: \S+?:([a-z0-9-]+): (.*)$',out,re.M)]
ok('an accepted place is not warned about again',kind[0] not in w2 and edge[0] not in w2,f'{len(warns)} warnings before, {len(w2)} after')
ok('the others still are',all(i in w2 for i in kind[1:]+edge[1:]))
ok('the summary says how many were accepted',bool(re.search(r'2 (more )?(warnings? )?(already )?(looked at|accepted)',out)),[l for l in out.split('\n') if 'accepted' in l or 'looked at' in l][:2])
ok('an id in the file that raises no warning is pointed out',bool(re.search(r'no-such-place-id',out)))
# The warning that a bridge is not 'civic' was reworded when the kinds were split (December 21, 2026: a bridge is cat='bridge'
# now). It is a judgement about a kind like the others, and one accepted under the old words stays accepted.
brg=[i for i,t in warns if "is cat='bridge'" in t]
if brg:
    one=os.path.join(d,'brg.json'); json.dump({brg[0]:'looked at: the bridge is in the name of the branch library'},open(one,'w'))
    w3=[i for i,t in re.findall(r'^warning: \S+?:([a-z0-9-]+): (.*)$',run(one),re.M)]
    ok('an accepted warning about a bridge\'s kind is not printed again',brg[0] not in w3,f'{len(brg)} such warnings')
else: ok('(no bridge is filed under civic in the sources, so there is nothing to accept)',True)
n=lambda s:int(re.search(r'(\d+) errors',s).group(1))
ok('errors are counted the same either way',n(base)==n(out),f'{n(base)} and {n(out)}')
# A river town on the far bank of a coarse outline (the outlines come from the Census Bureau's 1:20,000,000 file: Ohio is 98 points).
# Downtown East Liverpool, Ohio is 1.1 km inside "West Virginia" by them, and until November 24, 2026 that was an error that kept a
# researched place off the map. A pin up to 3 km over a coarse line is warned about; one deep in the other state is still an error.
def where(la,lo,reg): return subprocess.run([sys.executable,os.path.join(W,'tools','check.py'),REPO,'--where',str(la),str(lo),reg],capture_output=True,text=True).stdout.strip()
el=where(40.6187,-80.5773,'oh'); ch=where(38.3498,-81.6326,'oh'); col=where(39.9612,-82.9988,'oh')
ok('state line: downtown East Liverpool, Ohio is warned about, not refused',el.startswith('warning')and 'oh' in el,el)
ok('state line: a pin in Charleston, West Virginia filed under Ohio is still an error',ch.startswith('error'),ch)
ok('state line: a pin in Columbus is simply fine',col.startswith('ok'),col)
# A light out in a lake (a research pass, December 22, 2026: Lake St. Clair Light, 42.46539, -82.75452, stands in Michigan's half of the
# lake, more than 3 km from either shore; the coarse outline of Ontario covers the spot, and the light was refused and left off the map).
# Out on the water the outlines follow no boundary at all. A place of the kind 'light' up to 25 km from its own state's outline is warned
# about, to be looked at and accepted like any state-line pin; anything else there, and a light further off than that, is still an error.
def where2(la,lo,reg,kind): return subprocess.run([sys.executable,os.path.join(W,'tools','check.py'),REPO,'--where',str(la),str(lo),reg,kind],capture_output=True,text=True).stdout.strip()
sc=where(42.46539,-82.75452,'mi'); scl=where2(42.46539,-82.75452,'mi','light'); far=where2(43.65,-79.38,'mi','light'); eh=where2(42.46539,-82.75452,'mi','house')
ok('open water: a pin in the middle of Lake St. Clair filed under Michigan, kind not given, is an error as before',sc.startswith('error'),sc)
ok('open water: the same pin for a lighthouse is warned about, not refused',scl.startswith('warning') and 'just outside' in scl and 'mi' in scl,scl)
ok('open water: a lighthouse in Toronto filed under Michigan is still an error',far.startswith('error'),far)
ok('open water: a house at that spot in the lake is still an error',eh.startswith('error'),eh)
print(f'{len(fails)} FAILED' if fails else f'check_ok test: {ran[0]} checks passed'); sys.exit(1 if fails else 0)
