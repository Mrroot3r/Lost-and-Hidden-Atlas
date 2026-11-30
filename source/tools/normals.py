#!/usr/bin/env python3
"""Monthly normal temperatures for weather stations, for the "Seems impossible" mark on a fast build (tools/builtrule.py).
   python3 tools/normals.py            fetch them once and write src/normals.json (a few dozen requests; run it rarely)
   python3 tools/normals.py near <lat> <lon>     the nearest station in the file and its twelve months
Source: NOAA's U.S. Climate Normals, 1991 to 2020, monthly average temperature (public domain), from the first-order
stations (airports and weather offices, ids beginning USW). These are TODAY's averages: nobody has a station record for
every town in 1890, so the mark that rests on them is an estimate and the app says so. Canada is not in this file.
A place more than 60 miles from every station in the file gets none (nearest() returns None): no cold months, no mark.
src/normals.json is a list of [name, lat, lon, [twelve temperatures in degrees F, January first]]."""
import sys,os,json,math,time,urllib.request
F='src/normals.json'
INV='https://www.ncei.noaa.gov/data/normals-monthly/1991-2020/doc/inventory_30yr.txt'
API='https://www.ncei.noaa.gov/access/services/data/v1?dataset=normals-monthly-1991-2020&dataTypes=MLY-TAVG-NORMAL&format=json&stations='
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Lost-and-Hidden-Atlas normals (one-off fetch)'}),timeout=60).read().decode('utf-8','replace')
def hav(a,b,c,d):
    p=math.pi/180; x=math.sin((c-a)*p/2)**2+math.cos(a*p)*math.cos(c*p)*math.sin((d-b)*p/2)**2; return 7918*math.asin(math.sqrt(x))
MAX_MILES=60      # a station further off than this says too little about the place: none is used, so no cold months and no mark
def nearest(N,lat,lon):
    """the nearest station within MAX_MILES, or None (the owner, November 30, 2026: places in the Maritimes were borrowing stations
    in Maine up to 280 miles away, which could one day have put a wrong "Seems impossible" on one)"""
    if not N: return None
    s=min(N,key=lambda s:hav(lat,lon,s[1],s[2]))
    return s if hav(lat,lon,s[1],s[2])<=MAX_MILES else None
def load(): return json.load(open(F,encoding='utf-8')) if os.path.exists(F) else []
if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['near']:
        N=load(); s=nearest(N,float(a[1]),float(a[2])); print((s[0],'%.0f mi'%hav(float(a[1]),float(a[2]),s[1],s[2]),s[3]) if s else 'no station within %d miles'%MAX_MILES); sys.exit(0)
    if a: sys.exit(__doc__)
    st={}
    for line in get(INV).splitlines():
        i=line[:11]
        if i.startswith('USW'): st[i]=(float(line[12:20]),float(line[21:30]),line[41:71].strip().title(),line[38:40])
    ids=sorted(st); out=[]
    for k in range(0,len(ids),40):
        rows=json.loads(get(API+','.join(ids[k:k+40]))); by={}
        for r in rows:
            try: by.setdefault(r['STATION'],{})[int(r['DATE'])]=float(r['MLY-TAVG-NORMAL'])
            except (KeyError,ValueError): pass
        for i,m in by.items():
            if len(m)==12 and all(-60<v<120 for v in m.values()):
                la,lo,nm,sa=st[i]; out.append([nm+', '+sa,round(la,3),round(lo,3),[round(m[j],1) for j in range(1,13)]])
        time.sleep(1.2)
    out.sort(key=lambda s:(s[0],s[1]))
    json.dump(out,open(F,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    print('%s: %d stations, %d KB'%(F,len(out),os.path.getsize(F)//1024))
