#!/usr/bin/env python3
"""The base every place stands on: the list of states, provinces and territories (tools/states.py), their outlines
(build/states.json, made by tools/outlines.py) and the edges of the map (MAXB in src/app.js). Reads files only.

   python3 tools/states_test.py        (from the workspace)

December 22, 2026: a research pass could not add National Historic Sites in Yukon, the Northwest Territories or Nunavut
(no region, no outline, no start city), and Adak and St. Paul Island in Alaska lay west of the map's edge at 170 W."""
import sys,os,re,json
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import states
fails=[]
def ok(name,cond,extra=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:220]+']') if extra!='' else ''))
    if not cond: fails.append(name)
O=json.load(open(os.path.join(W,'build','states.json')))
def inside(k,la,lo):
    """is the point in one of state k's rings? (a ring is a flat list lon, lat, lon, lat ...)"""
    for r in O.get(k,[]):
        n=len(r)//2; c=False; j=n-1
        for i in range(n):
            xi,yi,xj,yj=r[2*i],r[2*i+1],r[2*j],r[2*j+1]
            if (yi>la)!=(yj>la) and lo<(xj-xi)*(la-yi)/(yj-yi)+xi: c=not c
            j=i
        if c: return True
    return False
K=[s['k'] for s in states.STATES]
ok('every state, province and territory has an outline, a region and a start city',all(s['k'] in O and s['regions'] and s['hubs'] for s in states.STATES),[s['k'] for s in states.STATES if not (s['k'] in O and s['regions'] and s['hubs'])])
hubs=[h[0] for s in states.STATES for h in s['hubs']]; regs=[r[0] for s in states.STATES for r in s['regions']]
ok('no key, region code or start-city code is used twice',len(K)==len(set(K)) and len(hubs)==len(set(hubs)) and len(regs)==len(set(regs)),[x for x in set(hubs) if hubs.count(x)>1]+[x for x in set(regs) if regs.count(x)>1])
ok('each start city is inside its own state\'s outline',all(inside(s['k'],h[2],h[3]) for s in states.STATES for h in s['hubs']),[(s['k'],h[1]) for s in states.STATES for h in s['hubs'] if not inside(s['k'],h[2],h[3])][:6])
ok('the three territories are there: Yukon, the Northwest Territories and Nunavut',all(k in K for k in ('yt','nt','nu')),[k for k in ('yt','nt','nu') if k not in K])
ok('Dawson City is in Yukon, Fort Simpson in the Northwest Territories, and Iqaluit and Cambridge Bay in Nunavut',inside('yt',64.060,-139.432) and inside('nt',61.863,-121.353) and inside('nu',63.747,-68.517) and inside('nu',69.117,-105.053) and not inside('bc',64.060,-139.432))
app=open(os.path.join(W,'src','app.js'),encoding='utf-8').read()
B=[float(x) for x in re.search(r"MAXB=\[\[([\d.,\-\[\]]+)\]\]",app).group(1).replace('[','').replace(']','').split(',')]
on=lambda la,lo:B[0]<=la<=B[2] and B[1]<=lo<=B[3]
ok('the map reaches Adak and St. Paul Island in the west, Alert in the north, Key West in the south and St. John\'s in the east',on(51.88,-176.66) and on(57.12,-170.28) and on(82.50,-62.35) and on(24.56,-81.78) and on(47.56,-52.71),B)
# Puerto Rico (a research pass, December 22, 2026: fifteen old lighthouses on Wikipedia's list and no region to put them in)
ok('Puerto Rico is there, with a region and San Juan to start from','pr' in K and 'pr' in regs and any(h[1]=='San Juan' for s in states.STATES if s['k']=='pr' for h in s['hubs']),[k for k in K if k.startswith('p')])
ok('Old San Juan, Ponce, and the lights at Cabo Rojo and Arecibo are inside its outline',inside('pr',18.4655,-66.1170) and inside('pr',18.0111,-66.6141) and inside('pr',17.9335,-67.1920) and inside('pr',18.4829,-66.6990),[inside('pr',18.4655,-66.1170),inside('pr',18.0111,-66.6141),inside('pr',17.9335,-67.1920),inside('pr',18.4829,-66.6990)])
ok('and the map reaches its south coast and the island of Vieques',on(17.93,-67.19) and on(18.09,-65.47) and on(18.38,-65.72),B)
print('%d FAILED'%len(fails) if fails else 'states test passed'); sys.exit(1 if fails else 0)
