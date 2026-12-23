#!/usr/bin/env python3
"""Checks for the name search (tools/nom.py) under a service that is refusing (HTTP 429 or 629), as helpers working side
by side met it in the iron furnace passes (December 2026): nom.py waited out three refusals for EVERY name it was given,
ran past the session's two minutes and was killed with nothing printed; parking.py asked the same service on its own
clock and was refused twice. Nothing here asks the network.
   python3 tools/nom_test.py"""
import sys,os,io,urllib.error,contextlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import nom
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:220]+']') if detail!='' else ''))
    if not cond: fails.append(name)
def refuse(code=629): raise urllib.error.HTTPError('https://nominatim.openstreetmap.org/search',code,'refused',{},None)
slept=[]; paced=[]; nom.pace=lambda: paced.append(1)
HIT=[{'lat':'42.65','lon':'-73.75','category':'building','type':'yes','display_name':'Test Hall, Albany'}]
# 1. one name: refusals are waited out and the name is asked again
calls=[]
def ask1(q):
    calls.append(q)
    if len(calls)<3: refuse()
    return HIT
nom.ask=ask1; del slept[:]
ok('a name refused twice is waited out and answered on the third try',nom.patient('Test Hall',sleep=slept.append)==HIT and slept==[5,15],slept)
# 2. several names while the service refuses everything: the waiting is done once, not once a name
nom.ask=lambda q: refuse(); del slept[:]; out=io.StringIO()
with contextlib.redirect_stdout(out): nom.main(['A Hall','B Hall','C Hall','D Hall','E Hall'],sleep=slept.append)
t=out.getvalue()
ok('five names against a refusing service wait about a minute in all, not a minute each',sum(slept)<=60,sum(slept))
ok('every name gets its line, and the lines say the search is refusing and what to use instead',t.count('-> ERROR')==5 and 'refusing' in t and 'osmnear.py' in t,t[:200])
ok('the lines after the first say they were not waited for',t.count('not waited for')==4,t[-200:])
# 3. a refusal for one name does not cost the names after it once the service answers again
seq=iter([629,629,629,629]+[0]*10)
def ask3(q):
    c=next(seq)
    if c: refuse(c)
    return HIT
nom.ask=ask3; del slept[:]; out=io.StringIO()
with contextlib.redirect_stdout(out): nom.main(['A Hall','B Hall','C Hall'],sleep=slept.append)
t=out.getvalue()
ok('once the service answers again the next names are found',t.count('42.65,-73.75')==2 and t.count('-> ERROR')==1,t[:260])
# 4. parking.py asks the same service through the same clock and the same patience
got=[]
def fake_open(req,timeout=0):
    got.append(req.full_url)
    if len(got)<2: refuse(629)
    return io.BytesIO(b'[{"lat":"42.65","lon":"-73.75"}]')
nom.urllib.request.urlopen=fake_open; del slept[:]; del paced[:]
j=nom.search({'q':'[parking]','format':'jsonv2','limit':30},sleep=slept.append)
ok('nom.search() paces itself, waits out a refusal and answers',j==[{'lat':'42.65','lon':'-73.75'}] and slept==[5] and len(paced)==2 and 'q=%5Bparking%5D' in got[0],[slept,len(paced)])
s=open(os.path.join(HERE,'parking.py'),encoding='utf-8').read()
ok('parking.py asks the name service through nom.search(), not on a clock of its own','nom.search(' in s and "get('https://nominatim.openstreetmap.org" not in s)
# an answer in another state than the one asked for (a research pass, December 22, 2026: "Cape Hatteras Lighthouse, Buxton, North
# Carolina" came back as a copy of the lighthouse at Lake Havasu, Arizona, first in the list)
AZ={'lat':'34.47','lon':'-114.35','category':'man_made','type':'lighthouse','display_name':'Cape Hatteras Lighthouse, Lake Havasu City, Mohave County, Arizona, United States'}
NC={'lat':'35.25','lon':'-75.53','category':'man_made','type':'lighthouse','display_name':'Cape Hatteras Lighthouse, Buxton, Dare County, North Carolina, 27920, United States'}
nom.ask=lambda q:[AZ,NC]; buf=io.StringIO()
with contextlib.redirect_stdout(buf): nom.main(['Cape Hatteras Lighthouse, Buxton, North Carolina'],sleep=slept.append)
t=buf.getvalue()
ok('an answer in the state asked for is printed before one in another state',0<=t.find('35.25')<t.find('34.47'),t[:300])
ok('and the one in another state says so',t.count('NOT IN North Carolina')==1 and t.find('NOT IN North Carolina')>t.find('34.47'),t[:400])
nom.ask=lambda q:[AZ]; buf=io.StringIO()
with contextlib.redirect_stdout(buf): nom.main(['Cape Hatteras Lighthouse, Buxton, NC'],sleep=slept.append)
ok('the state may be given by its two letters',buf.getvalue().count('NOT IN North Carolina')==1,buf.getvalue()[:300])
nom.ask=lambda q:[NC,AZ]; buf=io.StringIO()
with contextlib.redirect_stdout(buf): nom.main(['Cape Hatteras Lighthouse'],sleep=slept.append)
ok('a name given with no state is printed as it comes, with nothing flagged',buf.getvalue().count('NOT IN')==0 and buf.getvalue().find('35.25')<buf.getvalue().find('34.47'),buf.getvalue()[:300])
# a long list of names (the rocks and caves pass, December 23, 2026): at one question a second and more, forty names ran past the two
# minutes a session's command is allowed and the tool was killed, with nothing to say which names were never asked. It now stops
# itself when its time is up and hands back the names left, as a command to run next.
nom.ask=lambda q: HIT; T=[0.0]
def clock(): T[0]+=4.0; return T[0]      # every look at the clock is four seconds on
out=io.StringIO()
with contextlib.redirect_stdout(out): nom.main(['Name %d'%k for k in range(60)],sleep=slept.append,clock=clock,budget=100)
t=out.getvalue(); done=t.count('-> 42.65')
ok('with sixty names it stops when its time is up, before the session would kill it',0<done<60,done)
ok('it says how many names were not asked',str(60-done) in t and 'not asked' in t.lower(),t[-400:])
ok('and gives them back as a command to run next, the first of them first','python3 tools/nom.py' in t and '"Name %d"'%done in t and '"Name 59"' in t and '"Name 0"' not in t.split('python3 tools/nom.py')[-1],t[-300:])
out=io.StringIO(); T[0]=0.0
with contextlib.redirect_stdout(out): nom.main(['A Hall','B Hall'],sleep=slept.append,clock=clock,budget=100)
ok('a short list is asked in full and nothing is said about time',out.getvalue().count('-> 42.65')==2 and 'not asked' not in out.getvalue().lower())
ok('the time allowed can be set for a session that has longer (ATLAS_NOM_BUDGET)','ATLAS_NOM_BUDGET' in open(os.path.join(HERE,'nom.py'),encoding='utf-8').read())
print('%d FAILED'%len(fails) if fails else 'name search test passed'); sys.exit(1 if fails else 0)
