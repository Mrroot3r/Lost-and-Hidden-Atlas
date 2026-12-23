# look a named feature up in OpenStreetMap (Nominatim), one request a second:  python3 tools/nom.py "name, town, state" ...
# A long list stops itself after about 100 seconds (ATLAS_NOM_BUDGET sets another number) and prints the names it did not reach as
# the next command to run.
# Give several names in ONE command: the pause between them is kept here. Run one command a name, back to back, and the
# service answers HTTP 429 after about ten. When a name finds nothing, find the thing by what it is and where:
#   python3 tools/osmnear.py <lat> <lon> 800 buildings tourism -g 'ruins|bunker|museum|historic'
import sys,re,json,time,urllib.parse,urllib.request,urllib.error
UA={'User-Agent':'lost-hidden-atlas-research/1.0 (personal research tool)'}
def ask(q):
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode({'q':q,'format':'jsonv2','limit':3,'countrycodes':'us,ca'})
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
# The service refuses a caller who asks faster than about once a second, with HTTP 429 or, as a dozen sessions met in November 2026,
# HTTP 629. The pause is kept across commands too (a file holds the time of the last question), and a refusal is waited out and
# asked again, up to three times, before the tool gives up on a name.
import os
LAST=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cache','nom_last')
def pace():
    try: w=1.3-(time.time()-float(open(LAST).read()))
    except Exception: w=0
    if w>0: time.sleep(min(w,1.3))
    try: os.makedirs(os.path.dirname(LAST),exist_ok=True); open(LAST,'w').write(str(time.time()))
    except Exception: pass
REFUSED=(429,629,503)
def patient(q,sleep=time.sleep,waits=(5,15,30,0)):
    for k,wait in enumerate(waits):
        pace()
        try: return ask(q)
        except urllib.error.HTTPError as e:
            if e.code not in REFUSED or not wait: raise
            sleep(wait)
def search(params,sleep=time.sleep,waits=(5,15,30,0)):
    """any question to the same service (tools/parking.py asks for parking near a point), on the same clock and with the same patience"""
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(params)
    for wait in waits:
        pace()
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except urllib.error.HTTPError as e:
            if e.code not in REFUSED or not wait: raise
            sleep(wait)
def asked_state(q):
    """the full name of the state or province a question ends with ("…, Buxton, North Carolina" or "…, NC"), or None"""
    last=q.split(',')[-1].strip().lower() if ',' in q else ''
    if not last: return None
    try:
        sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from states import STATES
    except Exception: return None
    return next((s['name'] for s in STATES if last in (s['name'].lower(),s['k'].lower())),None)
def in_order(j,state):
    """the answers, those in the state asked for first; each as (answer, True when it is in ANOTHER state). The service ranks by
    name alone: "Cape Hatteras Lighthouse, Buxton, North Carolina" came back first as its copy at Lake Havasu, Arizona."""
    if not state: return [(x,False) for x in j]
    off=lambda x: state.lower() not in str(x.get('display_name') or '').lower()
    return sorted(((x,off(x)) for x in j),key=lambda p:p[1])
BUDGET=100      # seconds for one command: a session's command is ended at two minutes, and a list of forty names took longer
def main(names,sleep=time.sleep,clock=time.time,budget=None):
    budget=float(os.environ.get('ATLAS_NOM_BUDGET') or BUDGET) if budget is None else budget; t0=clock(); names=list(names)
    # When the service refuses a name through all its waits, the names after it are asked once each and not waited for: five
    # names used to mean five rounds of waiting, past the two minutes a session's command is allowed, and the tool was killed
    # with nothing printed (December 2026). A name that is answered ends that: the next refusal is waited out again.
    HINT='. The name search is refusing requests for now: use tools/osmnear.py by tag or tools/geo.py by address, or wait a few minutes. Helpers side by side share its one question a second.'
    shut=False
    for n,q in enumerate(names):
        if n and clock()-t0>budget:      # time is up: say which names were never asked, as the command to run next, and stop cleanly
            rest=names[n:]
            print('NOT ASKED, %d name(s): the %d seconds for one command ran out after %d (one question a second is all the service allows). Run the rest next:'%(len(rest),int(budget),n))
            print('  python3 tools/nom.py '+' '.join('"%s"'%x.replace('"','\\"') for x in rest),flush=True)
            return
        try:
            j=patient(q,sleep,(0,) if shut else (5,15,30,0)); shut=False
            st=asked_state(q)
            print(q,'->',' | '.join(f"{round(float(x['lat']),5)},{round(float(x['lon']),5)} [{x.get('category')}/{x.get('type')}] {x['display_name'][:70]}"+(f"  !! NOT IN {st}: another place of the same name" if off else '') for x,off in in_order(j,st)) or 'nothing',flush=True)
        except Exception as e:
            ref=bool(re.search('429|629|503',str(e)))
            print(q,'-> ERROR',str(e)[:80]+((HINT+(' (not waited for: the name before it was refused through every wait)' if shut else '')) if ref else ''),flush=True)
            if ref: shut=True
if __name__=='__main__': main(sys.argv[1:])
