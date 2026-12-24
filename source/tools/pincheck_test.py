#!/usr/bin/env python3
"""Checks for the pin check's LiDAR sheet (tools/pincheck.py --lidar, tools/lidar_dem.py). Nothing here asks the network.
   python3 tools/pincheck_test.py      run it after changing pincheck.py or lidar_dem.py
December 23, 2026: "--lidar is far too slow on a whole batch". The pin check asked the elevation service for one tile,
waited, drew it, and only then went on to the next place: a batch of 24 took 43 s without --lidar and 151 s with it, and
when the service was slow or down every tile waited through five tries. Now the tiles are asked for several at once while
the aerials are fetched, and a service that fails three times in a row is not asked again."""
import sys,os,io,json,time,threading,tempfile,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import numpy as np
import lidar_dem as L
fails=[]; n=[0]
def ok(name,cond,detail=''):
    n[0]+=1; print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:220]+']') if detail!='' else ''))
    if not cond: fails.append(name)
many=getattr(L,'many',None)
ok('the elevation fetch can be asked for many tiles at once',callable(many))
PTS=[(32.4+0.01*k,-86.4) for k in range(8)]
# 1. several at once, answers in the order asked
flight=[0]; peak=[0]; lock=threading.Lock(); calls=[]
def slow(la,lo):
    with lock: flight[0]+=1; peak[0]=max(peak[0],flight[0]); calls.append(la)
    time.sleep(0.25)
    with lock: flight[0]-=1
    return np.full((4,4),la,dtype='float32'),1.0
if callable(many):
    t=time.time(); R=many(PTS,150,420,fetch=slow); took=time.time()-t
    ok('eight tiles are asked for several at a time, not one after another',peak[0]>=3 and took<1.6,(peak[0],round(took,2)))
    ok('but no more than four at a time: the services are other people\'s',peak[0]<=4,peak[0])
    ok('each answer comes back in the place of the point it was asked for',len(R)==8 and all(not isinstance(r,Exception) and abs(float(r[0][0,0])-p[0])<1e-4 for r,p in zip(R,PTS)),[type(r).__name__ for r in R])
else:
    for x in ('eight tiles are asked for several at a time, not one after another','but no more than four at a time: the services are other people\'s','each answer comes back in the place of the point it was asked for'): ok(x,False)
# 2. one tile that fails is one grey tile: the others are still drawn
def one_bad(la,lo):
    if abs(la-PTS[2][0])<1e-6: raise OSError('the service sent nothing for this one')
    return np.zeros((4,4),dtype='float32'),1.0
if callable(many):
    R=many(PTS,150,420,fetch=one_bad)
    ok('a tile that fails is an error in its own place and stops nothing else',isinstance(R[2],Exception) and sum(1 for r in R if isinstance(r,Exception))==1,[type(r).__name__ for r in R])
else: ok('a tile that fails is an error in its own place and stops nothing else',False)
# 3. a service that is down is not asked for every tile of the batch
asked=[]
def dead(la,lo):
    with lock: asked.append(la)
    raise OSError('connection refused')
if callable(many):
    P40=[(32.0+0.01*k,-86.4) for k in range(40)]; t=time.time(); R=many(P40,150,420,fetch=dead); took=time.time()-t
    ok('after three failures in a row the rest of the batch is not asked',len(asked)<=8 and len(R)==40 and all(isinstance(r,Exception) for r in R),(len(asked),len(R)))
    ok('and each tile not asked says so',sum(1 for r in R if 'not asked' in str(r))>=32,[str(r)[:40] for r in R[-2:]])
    asked.clear(); flaky=[0]
    def recovers(la,lo):
        with lock: flaky[0]+=1; k=flaky[0]
        if k in (2,3): raise OSError('a bad moment')
        return np.zeros((4,4),dtype='float32'),1.0
    R=many(PTS,150,420,fetch=recovers)
    ok('two failures with good answers round them do not stop the batch',sum(1 for r in R if isinstance(r,Exception))==2 and not any('not asked' in str(r) for r in R),[str(r)[:30] if isinstance(r,Exception) else 'ok' for r in R])
else:
    for x in ('after three failures in a row the rest of the batch is not asked','and each tile not asked says so','two failures with good answers round them do not stop the batch'): ok(x,False)
# 4. the fetch itself can be told how patient to be: the pin check is not the sweep, and need not wait through five tries of two minutes
import inspect
sig=inspect.signature(L.dem).parameters
ok('how many times a tile is tried, and for how long, can be said',('tries' in sig and 'timeout' in sig) and sig['tries'].default==5 and sig['timeout'].default==120,list(sig))
# 5. the pin check itself, on eight made-up places, with every service replaced: the aerial, the land and the elevation
tmp=tempfile.mkdtemp(prefix='atlas-pincheck-'); os.makedirs(os.path.join(tmp,'build'))
S=[dict(id='place-%d'%k,name='Place %d'%k,lat=32.4+0.01*k,lon=-86.4,prec='exact',st='standing',acc='view',new='zz_test',reg='al') for k in range(8)]
json.dump(S,open(os.path.join(tmp,'build','sites.json'),'w'))
stub='''
import sys,time,runpy,threading
sys.path.insert(0,%r)
import numpy as np
from PIL import Image
import lidar_dem,ortho,landunit
lock=threading.Lock(); order=[]
def get(src,x,y,h,px,*a,**k):
    time.sleep(0.5)
    with lock: order.append(1)
    return (np.arange(px,dtype='float32')[None,:]*0.2+np.random.RandomState(7).rand(px,px).astype('float32')*0.3)      # sloping, rough ground: what a real 1 m survey looks like
lidar_dem._get=get
ortho.ortho=lambda la,lo,half,px: (Image.new('RGB',(px,px),'#335533'),'a made-up aerial')
landunit.ask=lambda f: ''
sys.argv=['pincheck.py','--batch','zz_test','--lidar']
runpy.run_path(%r,run_name='__main__')
'''%(HERE,os.path.join(HERE,'pincheck.py'))
t=time.time(); r=subprocess.run([sys.executable,'-c',stub],cwd=tmp,capture_output=True,text=True,timeout=120); took=time.time()-t
out=r.stdout+r.stderr
ok('the pin check runs through with --lidar',r.returncode==0 and 'wrote research/pincheck_zz_test_lidar_1.jpg' in out,out[-300:])
ok('eight LiDAR tiles of half a second each do not cost four seconds',took<3.2,round(took,2))
ok('each place still has its LiDAR line under its own line, in order',[l.split(' |')[0] for l in out.split('\n') if l.startswith('place-')]==['place-%d'%k for k in range(8)] and out.count('  LiDAR bare ground')==8,out[:300])
line=[l for l in out.split('\n') if l.startswith('LiDAR:')]
ok('and the run says how the LiDAR went, so a slow service shows in the report',bool(line) and '8 tile' in line[0],line or out[-200:])
p=os.path.join(tmp,'research','pincheck_zz_test_lidar_1.jpg')
if os.path.exists(p):
    from PIL import Image
    sh=Image.open(p); ok('the LiDAR sheet has its eight tiles',sh.size==(4*420,2*420),sh.size)
else: ok('the LiDAR sheet has its eight tiles',False,'no sheet')
print('%d FAILED'%len(fails) if fails else 'pincheck test: %d checks passed'%n[0]); sys.exit(1 if fails else 0)
