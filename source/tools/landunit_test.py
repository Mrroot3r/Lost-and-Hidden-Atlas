#!/usr/bin/env python3
"""tools/landunit.py: what the pin check says about the land under a pin, from the PAD-US service's answer.
   python3 tools/landunit_test.py
Why (a research pass, December 22, 2026): pincheck.py read a reply with no "features" in it (an error page, a busy
service) as "no public land", where padus.py had long refused such a reply; and for a unit with no public access it
printed the unit's name, which for a private easement is often the owner's surname."""
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:200]+']') if detail!='' else ''))
    if not cond: fails.append(name)
import landunit as L
F=lambda n,a:{'attributes':{'Unit_Nm':n,'Pub_Access':a}}
ok('an answer with no units in it is "no mapped land", and says so with None',L.read({'features':[]}) is None)
for bad in ({'error':{'code':500,'message':'Service is starting'}},{},None,'<html>busy</html>',[]):
    try: L.read(bad); r='answered'
    except ValueError: r='refused'
    ok('an answer that is not the service\'s own (%s) is refused, not read as "no public land"'%str(bad)[:30],r=='refused',r)
ok('open land is named with its access',L.read({'features':[F('Test State Forest','OA')]})=='Test State Forest (OA)')
ok('of several units the one people may walk on is the one named',L.read({'features':[F('Somebody Easement','XA'),F('Town Forest','RA')]})=='Town Forest (RA)')
c=L.read({'features':[F('Hendricks Family Conservation Easement','XA')]})
ok('a unit with no public access is not named: a private easement often carries its owner\'s surname',c is not None and 'Hendricks' not in c and 'XA' in c,c)
u=L.read({'features':[F('Murphy Tract','UK')]})
ok('nor is one whose access is unknown',u is not None and 'Murphy' not in u and 'UK' in u,u)
ok('a place the build already asked about is worded the same way',L.words(['Test State Forest','State','OA'])=='Test State Forest (OA)' and 'Hendricks' not in L.words(['Hendricks Family Conservation Easement','Private','XA']))
# a public body's land is named even when it is closed or its access is unknown: its name is no private person's, and "the city's
# watershed land" is what whoever checks the pin needs to know. Only land whose manager is private, a land trust or unknown is not named.
G=lambda n,a,m:{'attributes':{'Unit_Nm':n,'Pub_Access':a,'MngNm_Desc':m}}
g1=L.read({'features':[G('Fort Test Reservation','XA','Department of Defense')]}); g2=L.read({'features':[G('Rock Rift Watershed Lands','UK','City Land')]})
ok('closed land of a public body is named, and still counts as closed',g1=='Fort Test Reservation (XA)' and L.closed(g1),g1)
ok('land of a public body with unknown access is named too',g2=='Rock Rift Watershed Lands (UK)' and not L.closed(g2),g2)
ok('land with no public access held by a private owner, a land trust or nobody known is not named',all('Hendricks' not in L.read({'features':[G('Hendricks Family Conservation Easement','XA',m)]}) for m in ('Private','Non-Governmental Organization','Unknown','',None)))
ok('a place the build asked about carries its manager, and is worded by the same rule',L.words(['Fort Test Reservation','Department of Defense','XA'])=='Fort Test Reservation (XA)' and 'Hendricks' not in L.words(['Hendricks Family Conservation Easement','Unknown','UK']) and L.words(['Some Tract','Other or Unknown State Land','UK'])=='Some Tract (UK)')
ok('pincheck.py and parking.py ask the land service who manages the unit',all("MngNm_Desc" in open(os.path.join(HERE,f),encoding='utf-8').read() for f in ('pincheck.py','parking.py')))
ok('the words for closed land can still be told from the words for open land (the pin check warns on them)',L.closed(c) and not L.closed(u) and not L.closed('Test State Forest (OA)') and not L.closed(None))
src=open(os.path.join(HERE,'pincheck.py'),encoding='utf-8').read()
ok('the pin check asks landunit whether land is closed, and no longer looks for a name that ends "(XA)"',"endswith('(XA)')" not in src and 'landunit.closed(' in src)
ok('pincheck.py reads the answer with it',"landunit" in src and ".json().get('features',[])" not in src)
src=open(os.path.join(HERE,'parking.py'),encoding='utf-8').read()
ok('parking.py reads the land under a lot the same way',"landunit" in src and ".get('features',[])" not in src)
ok('parking.py ends quietly when its output is cut short (piped to head), and has a limit on its land questions',"SIGPIPE" in src and "LAND_BUDGET" in src)
# The land service that sometimes does not answer (the rocks and caves pass, December 23, 2026: "the land lookup fails at random on
# about a third of tiles"). From a machine with an open network it answered 82 of 82, so the fault is on the road to it and not in
# the question: the pin check now asks up to three times, a pause between, says what the last failure was, and draws a failed
# lookup as a failure, not in the green of public land.
slept=[]; n=[0]
def flaky():
    n[0]+=1
    if n[0]<3: raise OSError('Connection reset by peer')
    return {'features':[F('Test State Forest','OA')]}
ok('a lookup that fails twice and then answers gives the answer',L.ask(flaky,sleep=slept.append)=='Test State Forest (OA)' and n[0]==3,[n[0],slept])
ok('with a pause before each new try',len(slept)==2 and all(x>0 for x in slept),slept)
n[0]=0; del slept[:]
def dead(): n[0]+=1; raise TimeoutError('timed out')
w=L.ask(dead,sleep=slept.append)
ok('one that never answers is asked three times and then called a failed lookup, with what the last failure was',n[0]==3 and w.startswith('land lookup failed') and 'TimeoutError' in w and '3' in w,w)
ok('a failed lookup can be told from an answer, and is neither public land nor closed land',L.failed(w) and not L.failed('Test State Forest (OA)') and not L.failed(None) and not L.closed(w))
n[0]=0
def none(): n[0]+=1; return {'features':[]}
ok('"no mapped unit here" is an answer: it is taken at once and not asked again',L.ask(none,sleep=slept.append) is None and n[0]==1,n[0])
n[0]=0
def busy(): n[0]+=1; return {'error':{'code':503,'message':'Service is starting'}}
ok('a reply that is not the service\'s own is a failure too, and is asked again',L.failed(L.ask(busy,sleep=slept.append)) and n[0]==3,n[0])
src=open(os.path.join(HERE,'pincheck.py'),encoding='utf-8').read()
ok('the pin check asks through it, and tells a failed lookup from land',"landunit.ask(" in src and "landunit.failed(" in src and "except Exception: return 'land lookup failed'" not in src)
print('%d FAILED'%len(fails) if fails else 'land unit test passed'); sys.exit(1 if fails else 0)
