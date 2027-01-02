#!/usr/bin/env python3
"""Checks that the build steps that ask an outside service (drive.py: drive times from a routing server; padus.py:
public-land status from a map service; topo_all.py --missing: old-map crops, since December 22, 2026) can never stall a build. On December 11, 2026 the check on pull request #2108 sat
in "Build the site" for 29 minutes and was cancelled at the job's 30: the pull request brought 35 places whose answers
were not in the saved files (its session could not reach either service), one of the services was slow, and each place
was allowed three waits of 40 seconds. Now each step has a time budget for all its asking (ATLAS_NET_BUDGET seconds,
240 unless set; 0 for no limit) and leaves what it did not get to for the next build, which is what both always did for
a service that was down.
   python3 tools/netsteps_test.py        (from the workspace; it works in a temporary folder and asks only this computer)"""
import sys,os,json,time,socket,threading,subprocess,tempfile,shutil,re
from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import urlparse,parse_qs
HERE=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:200]+']') if detail!='' else ''))
    if not cond: fails.append(name)
# a service that takes the call and never answers
dead=socket.socket(); dead.bind(('127.0.0.1',0)); dead.listen(64); held=[]
def hold():
    while True:
        try: c,_=dead.accept(); held.append(c)
        except OSError: return
threading.Thread(target=hold,daemon=True).start(); DEAD='http://127.0.0.1:%d'%dead.getsockname()[1]
# a service that answers as the real ones do
ASKED=[]            # how many places each question to the stand-in routing server was about
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        u=urlparse(self.path); q=parse_qs(u.query)
        if '/refused/' in u.path: self.send_response(403); self.send_header('Content-Length','0'); self.end_headers(); return
        if '/table/' in u.path:
            ns=len(q['sources'][0].split(';')); nd=len(q['destinations'][0].split(';'))
            ASKED.append(nd)
            j={'code':'Ok','durations':[[3600.0]*nd for _ in range(ns)],'distances':[[80467.0]*nd for _ in range(ns)],'destinations':[{'distance':12.0} for _ in range(nd)]}
        elif 'broken' in u.path: j={'error':{'code':500,'message':'Service is starting'}}
        else: j={'features':[{'attributes':{'Unit_Nm':'Test State Forest','MngNm_Desc':'State','Pub_Access':'OA','DesTp_Desc':'','GIS_Acres':10}}]}
        b=json.dumps(j).encode(); self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
live=HTTPServer(('127.0.0.1',0),H); threading.Thread(target=live.serve_forever,daemon=True).start(); LIVE='http://127.0.0.1:%d'%live.server_address[1]
PLACES=[dict(id='test-place-%d'%i,name='Test place %d'%i,lat=42.65+i*0.01,lon=-73.75-i*0.01,st='standing') for i in range(8)]
def run(tool,env,sites=PLACES,saved=None):
    T=tempfile.mkdtemp(); os.makedirs(T+'/build'); json.dump(sites,open(T+'/build/sites.json','w'))
    for f,j in (saved or {}).items(): json.dump(j,open(T+'/build/'+f,'w'))
    e=dict(os.environ); e.update(env); e['PYTHONPATH']=HERE; t=time.time()
    try: r=subprocess.run([sys.executable,os.path.join(HERE,tool)],cwd=T,env=e,capture_output=True,text=True,timeout=120); out=r.stdout+r.stderr; rc=r.returncode
    except subprocess.TimeoutExpired: out='STILL RUNNING AFTER 120 s'; rc=-1
    took=time.time()-t; S=json.load(open(T+'/build/sites.json')); files={f:json.load(open(T+'/build/'+f)) for f in os.listdir(T+'/build') if f.endswith('.json') and f!='sites.json'}
    shutil.rmtree(T,ignore_errors=True); return rc,out,took,S,files

# padus.py
rc,out,took,S,F=run('padus.py',{'ATLAS_PADUS_URL':DEAD+'/query','ATLAS_NET_BUDGET':'4'})
ok('padus.py with a service that never answers stops asking when its budget is spent, and ends well',rc==0 and took<30,'%.0f s, exit %s: %s'%(took,rc,out[-160:]))
ok('it says how many places it did not get to',bool(re.search(r'\b[1-8] place',out)) and 'next build' in out,out[-200:])
ok('the places are all still there, with no land status made up',len(S)==8 and not any('pl' in s for s in S))
ok('nothing is saved for a place that was not answered, so the next build asks again',not any(k for k,v in F.get('padus.json',{}).items()),F.get('padus.json'))
rc,out,took,S,F=run('padus.py',{'ATLAS_PADUS_URL':LIVE+'/query','ATLAS_NET_BUDGET':'60'})
ok('padus.py with a service that answers records every place',rc==0 and all(s.get('pl')==['Test State Forest','State','OA'] for s in S) and len(F.get('padus.json',{}))==8,out[-160:])
rc,out,took,S,F=run('padus.py',{'ATLAS_PADUS_URL':LIVE+'/broken','ATLAS_NET_BUDGET':'6'})
ok('an answer that is an error message, not the service\'s own, is not kept as "not public land"',rc==0 and not F.get('padus.json') and not any('pl' in s for s in S),str(F.get('padus.json'))[:120])
rc,out,took,S,F=run('padus.py',{'ATLAS_PADUS_URL':LIVE+'/query','ATLAS_NET_BUDGET':'0'})
ok('a budget of 0 means no limit',rc==0 and all('pl' in s for s in S),out[-120:])

# drive.py
rc,out,took,S,F=run('drive.py',{'ATLAS_OSRM_URL':DEAD,'ATLAS_NET_BUDGET':'4'})
ok('drive.py with a routing server that never answers stops when its budget is spent, and ends well',rc==0 and took<30,'%.0f s, exit %s: %s'%(took,rc,out[-160:]))
ok('it warns that places got no drive times and that the next build asks again','WARNING' in out and 'next build' in out,out[-200:])
ok('the places are all still there, with no drive times made up',len(S)==8 and all(s.get('dt')=={} for s in S))
ok('nothing is saved for a place that was not answered',not F.get('drive.json',{}).get('t'),F.get('drive.json'))
rc,out,took,S,F=run('drive.py',{'ATLAS_OSRM_URL':LIVE,'ATLAS_NET_BUDGET':'60'})
ok('drive.py with a routing server that answers records drive times for every place',rc==0 and all(s.get('dt') and list(s['dt'].values())[0]==[60,50.0] for s in S) and len(F.get('drive.json',{}).get('t',{}))==8,out[-200:])

# A start city is added (December 22, 2026: Whitehorse, Yellowknife and Iqaluit). The saved answers were thrown away whole
# whenever the list of start cities changed, so adding three cities in the far north made the build ask about all 19,000
# places again, a budget's worth at a time, and the places it had not reached showed a rough estimate where they had a
# routed time the day before. Now only the places within range of an added or moved city are asked about again.
import hashlib,math
sys.path.insert(0,HERE); from states import HUBS
def miles(a,b,c,d):
    p=math.pi/180; x=math.sin((c-a)*p/2)**2+math.cos(a*p)*math.cos(c*p)*math.sin((d-b)*p/2)**2
    return 3958.8*2*math.asin(math.sqrt(x))
X=HUBS[-1]                                                                      # the city "just added"
Y=max(HUBS,key=lambda h:miles(h[2],h[3],X[2],X[3]))                             # a city a long way from it
assert miles(X[2],X[3],Y[2],Y[3])>1200,'the test needs two start cities far apart'
NEARX=[dict(id='near-new-%d'%i,name='Near the new city %d'%i,lat=X[2]+0.01*i,lon=X[3]+0.01*i,st='standing') for i in range(4)]
FAR=[dict(id='far-%d'%i,name='Far from it %d'%i,lat=Y[2]+0.01*i,lon=Y[3]+0.01*i,st='standing') for i in range(4)]
K=lambda s:'%.5f,%.5f'%(s['lat'],s['lon'])
legacy=lambda L:hashlib.md5(json.dumps(L).encode()).hexdigest()[:10]
BEFORE=[h for h in HUBS if h[0]!=X[0]]
old={'hubs':legacy(BEFORE),'t':dict([(K(s),[{},0]) for s in NEARX]+[(K(s),[{Y[0]:[77,66.0]},5]) for s in FAR])}
del ASKED[:]
rc,out,took,S,F=run('drive.py',{'ATLAS_OSRM_URL':LIVE,'ATLAS_NET_BUDGET':'60'},sites=NEARX+FAR,saved={'drive.json':old})
by={s['id']:s for s in S}
ok('a start city is added: the places out of its range keep the drive times they had',rc==0 and all(by[s['id']].get('dt')=={Y[0]:[77,66.0]} for s in FAR),str([by[s['id']].get('dt') for s in FAR])[:160]+out[-120:])
ok('and only the places within its range are asked about',sum(ASKED)==4,ASKED)
ok('which then have a time from the new city',all(by[s['id']].get('dt',{}).get(X[0])==[60,50.0] for s in NEARX),str(by[NEARX[0]['id']].get('dt'))[:160])
ok('the saved file now says which start cities it was made with',F.get('drive.json',{}).get('list')==[[h[0],h[2],h[3]] for h in HUBS] and len(F.get('drive.json',{}).get('t',{}))==8,str(F.get('drive.json',{}).get('list'))[:80])
# a city taken off the list, and one that moved, in a saved file that names its cities
made=[[h[0],h[2],h[3]] for h in BEFORE]+[['zzz',Y[2]+0.5,Y[3]+0.5],[X[0],X[2]+6.0,X[3]]]
old={'hubs':'whatever','list':made,'t':dict([(K(s),[{X[0]:[11,9.0]},3]) for s in NEARX]+[(K(s),[{Y[0]:[77,66.0],'zzz':[20,15.0]},5]) for s in FAR])}
del ASKED[:]
rc,out,took,S,F=run('drive.py',{'ATLAS_OSRM_URL':LIVE,'ATLAS_NET_BUDGET':'60'},sites=NEARX+FAR,saved={'drive.json':old})
by={s['id']:s for s in S}
ok('a start city is taken off the list: its times go from every place, and the other times stay',rc==0 and all(by[s['id']].get('dt')=={Y[0]:[77,66.0]} for s in FAR),str(by[FAR[0]['id']].get('dt'))[:160]+out[-120:])
ok('a start city that moved: the places within range of where it is now are asked about again, and no others',sum(ASKED)==4 and all(by[s['id']].get('dt',{}).get(X[0])==[60,50.0] for s in NEARX),str(ASKED)+str(by[NEARX[0]['id']].get('dt'))[:120])
# a saved file whose list of cities cannot be worked out is still thrown away whole
old={'hubs':'0000000000','t':dict([(K(s),[{Y[0]:[77,66.0]},5]) for s in NEARX+FAR])}
del ASKED[:]
rc,out,took,S,F=run('drive.py',{'ATLAS_OSRM_URL':LIVE,'ATLAS_NET_BUDGET':'60'},sites=NEARX+FAR,saved={'drive.json':old})
ok('a saved file made with a list of cities that cannot be worked out is not trusted: every place is asked about',rc==0 and sum(ASKED)==8 and all(list(s['dt'].values())[0]==[60,50.0] for s in S),ASKED)
# nothing changed: nothing is asked
del ASKED[:]
rc,out,took,S,F2=run('drive.py',{'ATLAS_OSRM_URL':LIVE,'ATLAS_NET_BUDGET':'60'},sites=NEARX+FAR,saved={'drive.json':F['drive.json']})
ok('and a build with the same cities and the same places asks nothing',rc==0 and sum(ASKED)==0 and F2.get('drive.json')==F.get('drive.json'),ASKED)

# topo_all.py --missing: the old-map crop for each place that has none. It asks the Geological Survey's list of maps for every such place and then
# fetches a map. It had no budget: each place was allowed four waits of 60 seconds, so on a day the list answered 504 a pull request of 78 places
# sat in "Build the site" until the check's 30 minutes ran out (pull request #2556, December 22, 2026). Now it has one (ATLAS_TOPO_BUDGET seconds,
# 600 unless set, 0 for no limit), it stops asking after three places in a row got no answer, and what it did not get to waits for the next build.
class G(BaseHTTPRequestHandler):
    hits=0
    def log_message(self,*a): pass
    def do_GET(self):
        G.hits+=1
        if 'gone' in self.path: self.send_response(504); self.send_header('Content-Length','0'); self.end_headers(); return
        b=json.dumps({'items':[]}).encode(); self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
lst=HTTPServer(('127.0.0.1',0),G); threading.Thread(target=lst.serve_forever,daemon=True).start(); LIST='http://127.0.0.1:%d'%lst.server_address[1]
TP=[dict(id='topo-place-%d'%i,name='Topo place %d'%i,lat=42.65+i*0.01,lon=-73.75-i*0.01,st='standing',cat='industry',tags=[],prec='exact') for i in range(8)]
KEPT={'b':[1,2,3,4],'y':1903,'q':'Troy','sc':62500}
def topo(env,old=None):
    """run the step on eight places; old: ids that already have a crop on file. Returns exit code, output, seconds, meta.json, none.json"""
    T=tempfile.mkdtemp(); os.makedirs(T+'/build/topo'); json.dump(TP,open(T+'/build/sites.json','w'))
    if old: json.dump({i:KEPT for i in old},open(T+'/build/topo/meta.json','w'))
    e=dict(os.environ); e.update(env); e['PYTHONPATH']=HERE; t=time.time()
    try: r=subprocess.run([sys.executable,os.path.join(HERE,'topo_all.py'),'--missing'],cwd=T,env=e,capture_output=True,text=True,timeout=100); out=r.stdout+r.stderr; rc=r.returncode
    except subprocess.TimeoutExpired: out='STILL RUNNING AFTER 100 s'; rc=-1
    took=time.time()-t; rd=lambda f:json.load(open(T+'/build/topo/'+f)) if os.path.exists(T+'/build/topo/'+f) else None
    topo.kept=sorted(os.listdir(T+'/cache/topo')) if os.path.isdir(T+'/cache/topo') else []      # the maps still on disk when the step ended
    m,n=rd('meta.json'),rd('none.json'); shutil.rmtree(T,ignore_errors=True); return rc,out,took,m,n
# (The three cases below are about the map-list service, which since January 2027 is asked only when the Survey's own list file
# cannot be had: ATLAS_HTMC_URL is left empty in them. The cases after them are about the list file.)
rc,out,took,M,N=topo({'ATLAS_HTMC_URL':'','ATLAS_TNM_URL':DEAD+'/products','ATLAS_TOPO_BUDGET':'5'},old=['topo-place-0','topo-place-7'])
ok('topo_all.py with a map list that never answers stops asking when its budget is spent, and ends well',rc==0 and took<40,'%.0f s, exit %s: %s'%(took,rc,out[-200:]))
ok('it says how many places it did not get to, and that the next build asks again',bool(re.search(r'\b[1-6] place',out)) and 'next build' in out,out[-240:])
ok('the crops already on file are all kept, the last place\'s too, though the step stopped before reaching it',M=={'topo-place-0':KEPT,'topo-place-7':KEPT},M)
ok('nothing is remembered as "no old map" for a place whose question got no answer',not N,N)
G.hits=0; rc,out,took,M,N=topo({'ATLAS_HTMC_URL':'','ATLAS_TNM_URL':LIST+'/gone','ATLAS_TOPO_BUDGET':'0'})
ok('a list that answers 504 at once: after three places in a row it stops asking, budget or no budget',rc==0 and 0<G.hits<=12 and took<60,'%d questions in %.0f s, exit %s: %s'%(G.hits,took,rc,out[-160:]))
ok('and says so','next build' in out and not N,out[-200:])
G.hits=0; rc,out,took,M,N=topo({'ATLAS_HTMC_URL':'','ATLAS_TNM_URL':LIST+'/products','ATLAS_TOPO_BUDGET':'60'})
ok('a list that answers, with no map for the spot: every place is asked about once and remembered, so it is not asked again',rc==0 and G.hits==8 and len(N or {})==8,'%d questions, %s remembered: %s'%(G.hits,len(N or {}),out[-120:]))

# The Survey's own list of its historical maps, one file (historicaltopo.zip, 17 MB, renewed daily). On January 2, 2027 the map-list
# service answered 504 after half a minute for most questions: a site build got about 12 old maps out of its ten minutes, 1,100 new
# places were waiting, and every build took 15 to 20 minutes. topo_all.py now reads the list file once a run and finds a place's
# maps in it by their corners; the service is asked only when the file cannot be had. A small list stands in for it here: two maps
# that cover the first four places (1903 at 1:62,500 and 1950 at 1:24,000), one at 1:250,000 that covers them all and is too
# coarse to use, and nothing else for the last four.
import zipfile, csv as _csv, io as _io
def listfile(rows):
    d=tempfile.mkdtemp(); p=os.path.join(d,'historicaltopo.zip'); b=_io.StringIO(); w=_csv.writer(b)
    w.writerow(['scan_id','map_name','primary_state','westbc','eastbc','northbc','southbc','date_on_map','map_scale','geotiff_url'])
    for r in rows: w.writerow(r)
    with zipfile.ZipFile(p,'w') as z: z.writestr('historicaltopo_readme.txt','about'); z.writestr('historicaltopo.csv',b.getvalue())
    return 'file://'+p
class H(BaseHTTPRequestHandler):
    asked=[]
    def log_message(self,*a): pass
    def do_GET(self):
        H.asked.append(self.path); b=b'not a map, only something to fetch'      # the step then cannot cut a picture from it and goes on: what is checked here is which map it asked for
        self.send_response(200); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
tif=HTTPServer(('127.0.0.1',0),H); threading.Thread(target=tif.serve_forever,daemon=True).start(); TIF='http://127.0.0.1:%d'%tif.server_address[1]
ROWS=[['1','Troy','New York','-73.80','-73.70','42.75','42.60','1903','62500',TIF+'/GeoTIFF/NY/NY_Troy_129001_1903_62500_geo.tif'],
      ['2','Troy South','New York','-73.80','-73.70','42.75','42.60','1950','24000',TIF+'/GeoTIFF/NY/NY_Troy%20South_129002_1950_24000_geo.tif'],
      ['3','Albany','New York','-74.00','-72.00','43.00','42.00','1947','250000',TIF+'/GeoTIFF/NY/NY_Albany_129003_1947_250000_geo.tif'],
      ['4','No Picture','New York','-73.80','-73.70','42.75','42.60','1899','62500','']]
TP2=[dict(id='list-place-%d'%i,name='List place %d'%i,lat=42.65+i*0.02,lon=-73.75-i*0.02,st='standing',cat='industry',tags=[],prec='exact') for i in range(8)]      # the first three are inside the two maps' corners, the other five outside
_TP=TP; TP=TP2
G.hits=0; H.asked=[]; rc,out,took,M,N=topo({'ATLAS_HTMC_URL':listfile(ROWS),'ATLAS_TNM_URL':LIST+'/products','ATLAS_TOPO_BUDGET':'60'})
ok('with the Survey\'s list file the map-list service is asked nothing',rc==0 and G.hits==0,'%d questions, exit %s: %s'%(G.hits,rc,out[-200:]))
ok('a place\'s map is found in the list by its corners, and the rule picks the newest up to 1936: the 1903 sheet, not the 1950 one, and never the 1:250,000',H.asked and all('NY_Troy_129001_1903_62500_geo.tif' in a for a in H.asked),H.asked)
ok('one map that several places share is fetched once',len(H.asked)==1,H.asked)
ok('a place no map in the list covers is remembered as having none, and a place whose map could not be cut is not',sorted(N or {})==['list-place-%d'%i for i in range(3,8)],sorted(N or {}))
ok('the whole step takes seconds, not a wait per place',took<30,'%.0f s'%took)
G.hits=0; rc,out,took,M,N=topo({'ATLAS_HTMC_URL':DEAD+'/historicaltopo.zip','ATLAS_TNM_URL':LIST+'/products','ATLAS_TOPO_BUDGET':'60'})
ok('when the list file cannot be had, the map-list service is asked as before',rc==0 and G.hits==8 and len(N or {})==8 and took<60,'%d questions in %.0f s: %s'%(G.hits,took,out[-160:]))
G.hits=0; rc,out,took,M,N=topo({'ATLAS_HTMC_URL':listfile([['x','y']]),'ATLAS_TNM_URL':LIST+'/products','ATLAS_TOPO_BUDGET':'60'})
ok('a list file that cannot be read is not trusted: the service is asked, and nothing is remembered from the file',rc==0 and G.hits==8,'%d questions: %s'%(G.hits,out[-160:]))
# The maps fetched are kept on disk for the other places of the same sheet, about 8 MB each. A build that catches up on a thousand
# places would fill the disk, so past ATLAS_TOPO_CACHE_MB megabytes (2000 unless set) the oldest are thrown away.
ROWS2=ROWS+[['5','Cohoes','New York','-73.90','-73.80','42.85','42.60','1898','62500',TIF+'/GeoTIFF/NY/NY_Cohoes_129005_1898_62500_geo.tif']]      # covers the places after the third
H.asked=[]; rc,out,took,M,N=topo({'ATLAS_HTMC_URL':listfile(ROWS2),'ATLAS_TNM_URL':LIST+'/products','ATLAS_TOPO_BUDGET':'60'})
ok('two sheets were needed, and both are still on disk at the end',rc==0 and len(H.asked)==2 and len(topo.kept)==2,[H.asked,topo.kept])
H.asked=[]; rc,out,took,M,N=topo({'ATLAS_HTMC_URL':listfile(ROWS2),'ATLAS_TNM_URL':LIST+'/products','ATLAS_TOPO_BUDGET':'60','ATLAS_TOPO_CACHE_MB':'0'})
ok('with no room allowed for them, only the sheet in use is kept: the older one is thrown away',rc==0 and len(H.asked)==2 and topo.kept==['NY_Cohoes_129005_1898_62500_geo.tif'],[H.asked,topo.kept])
TP=_TP

# The state's Register list, which form.py's search by name sends for (a research pass, December 22, 2026: the search "fails or
# hangs when mapservices.nps.gov answers 403", and "hangs for Alabama"). The downloader asked a refused page five times with
# waits between, each allowed three minutes, and form.py ran it with no limit and threw its words away.
def run2(args,env,limit=60):
    T=tempfile.mkdtemp(); e=dict(os.environ); e.update(env); e['PYTHONPATH']=HERE; t=time.time()
    try: r=subprocess.run([sys.executable]+args,cwd=T,env=e,capture_output=True,text=True,timeout=limit); out=r.stdout+r.stderr; rc=r.returncode
    except subprocess.TimeoutExpired: out='STILL RUNNING AFTER %d s'%limit; rc=-1
    took=time.time()-t; made=os.path.exists(T+'/cache/nrhp/al.json'); shutil.rmtree(T,ignore_errors=True); return rc,out,took,made
rc,out,took,made=run2([os.path.join(HERE,'nrhp_state.py'),'al'],{'ATLAS_NRHP_URL':LIVE+'/refused/'})
ok('the Register list from a service that refuses (403) ends at once, with no list written',rc!=0 and took<15 and not made,'%.0f s, exit %s: %s'%(took,rc,out[-160:]))
ok('and says it was refused, which waiting does not cure','403' in out and 'refus' in out.lower(),out[-200:])
rc,out,took,made=run2([os.path.join(HERE,'nrhp_state.py'),'al'],{'ATLAS_NRHP_URL':DEAD+'/','ATLAS_NRHP_BUDGET':'6'})
ok('from a service that never answers it gives up when its time is spent',rc!=0 and took<40 and not made,'%.0f s, exit %s: %s'%(took,rc,out[-160:]))
# A quick give-up (a research pass, December 26, 2026: "choose.py --claim and gaps.py hang where the Register map service is refused"). In a
# cloud session the service is often not answered at all: each of five tries then waited three minutes, ten minutes in all, and the next
# tool to ask waited ten more. Until a first page has come the downloader now waits ATLAS_NRHP_FIRST seconds (30) and asks twice; and it
# remembers a failure for half an hour (cache/nrhp/<state>.failed), so the next asker is told at once.
def run3(T,env,limit=60):
    e=dict(os.environ); e.update(env); e['PYTHONPATH']=HERE; t=time.time()
    try: r=subprocess.run([sys.executable,os.path.join(HERE,'nrhp_state.py'),'al'],cwd=T,env=e,capture_output=True,text=True,timeout=limit); out=r.stdout+r.stderr; rc=r.returncode
    except subprocess.TimeoutExpired: out='STILL RUNNING AFTER %d s'%limit; rc=-1
    return rc,out,time.time()-t
T3=tempfile.mkdtemp()
rc,out,took=run3(T3,{'ATLAS_NRHP_URL':DEAD+'/','ATLAS_NRHP_FIRST':'3'})
ok('a service that never answers the first question: it gives up after two short waits, with the full time still in hand',rc!=0 and took<25 and 'Traceback' not in out,'%.0f s, exit %s: %s'%(took,rc,out[-200:]))
ok('and says it did not answer, and what to do instead','did not answer' in out and 'reference number' in out,out[-260:])
ok('it leaves a note that it failed, and no list',os.path.exists(T3+'/cache/nrhp/al.failed') and not os.path.exists(T3+'/cache/nrhp/al.json'),os.listdir(T3+'/cache/nrhp') if os.path.isdir(T3+'/cache/nrhp') else 'no folder')
rc,out,took=run3(T3,{'ATLAS_NRHP_URL':DEAD+'/','ATLAS_NRHP_FIRST':'3'})
ok('asked again within the half hour it answers at once, from the note, and says how to ask anyway',rc!=0 and took<3 and 'ATLAS_NRHP_AGAIN' in out and 'did not answer' in out,'%.1f s, exit %s: %s'%(took,rc,out[-260:]))
rc,out,took=run3(T3,{'ATLAS_NRHP_URL':LIVE+'/refused/','ATLAS_NRHP_AGAIN':'1'})
ok('told to ask again it does, and a refusal is remembered the same way',rc!=0 and '403' in out and 'refus' in out.lower() and '403' in open(T3+'/cache/nrhp/al.failed').read(),out[-200:])
G5=[]
class H5(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        G5.append(1); self.send_response(502); self.send_header('Content-Length','0'); self.end_headers()
five=HTTPServer(('127.0.0.1',0),H5); threading.Thread(target=five.serve_forever,daemon=True).start()
rc,out,took=run3(T3,{'ATLAS_NRHP_URL':'http://127.0.0.1:%d/'%five.server_address[1],'ATLAS_NRHP_AGAIN':'1'},limit=90)
ok('a service that answers 502 each time is asked three times and no more, and ends with words, not a fault',rc!=0 and len(G5)==3 and took<45 and 'Traceback' not in out and '502' in out,'%d questions in %.0f s, exit %s: %s'%(len(G5),took,rc,out[-200:]))
os.makedirs(T3+'/cache/nrhp',exist_ok=True); open(T3+'/cache/nrhp/al.failed','w').write(json.dumps({'at':time.time()-3600,'why':'an hour ago'}))
rc,out,took=run3(T3,{'ATLAS_NRHP_URL':LIVE+'/refused/'})
ok('a note older than half an hour is not believed: the service is asked again','an hour ago' not in out and '403' in out,out[-200:])
shutil.rmtree(T3,ignore_errors=True)
sys.path.insert(0,HERE); import form as _form
def _slow(*a,**k): raise subprocess.TimeoutExpired(a[0] if a else 'gaps.py',k.get('timeout',0))
ok('form.py has its own way to send for the list',callable(getattr(_form,'state_list',None)))
if callable(getattr(_form,'state_list',None)):
    T=tempfile.mkdtemp(); here=os.getcwd(); os.chdir(T)
    try:
        rows,why=_form.state_list('al',run=_slow)
        ok('a list that does not come in time: the search by name stops and says so, and what to do instead',rows is None and 'reference number' in why and 'did not come' in why,why)
        class _R: stdout='  retry HTTP Error 403: Forbidden\nThe Park Service refused (HTTP 403)'; stderr=''; returncode=1
        rows,why=_form.state_list('al',run=lambda *a,**k:_R)
        ok('a list that was refused: the search says the Park Service refused, in its own words',rows is None and '403' in why,why)
        os.makedirs('cache/nrhp'); json.dump([{'ref':'85000942','n':'Test Mill','town':'Testville'}],open('cache/nrhp/al.json','w'))
        called=[]
        rows,why=_form.state_list('al',run=lambda *a,**k:called.append(1))
        ok('a list already here is read, and nothing is sent for',rows and rows[0]['ref']=='85000942' and not called,(rows,why))
    finally: os.chdir(here); shutil.rmtree(T,ignore_errors=True)
print('%d FAILED'%len(fails) if fails else 'network steps test passed'); sys.exit(1 if fails else 0)
