#!/usr/bin/env python3
"""Sort the places of the catch-all kinds into the kinds they were split into (the rules are in tools/kindrule.py).

   python3 tools/kinds.py                 how many are sorted, and how many are left to look at
   python3 tools/kinds.py sort [--dry]    record every place whose name, or the list it came in, plainly says one kind
   python3 tools/kinds.py next [N]        N places still in a catch-all (30 unless you say), a different draw each time, with the
                                          reason the rule left each one and the start of its write-up
   python3 tools/kinds.py again [--dry]   after a kind is split a second time (post offices out of the government buildings,
                                          shops out of the banks, December 23, 2026): ask the name rule again about every place
                                          the rule itself had sorted, and move the ones it now puts elsewhere. A place somebody
                                          settled from its write-up is left alone.

An answer is the fact "kind" (tools/facts_<four letters>.py), and tools/build_sites.py lays it over the place's cat. For a
place from next, read its write-up and record what it was BUILT AS, in the write-up's own words:
   python3 tools/facts.py set <id> kind <kind> "<the words of the write-up that say so>"
A place that belongs where it is gets the same line with the kind it has now (civic, landmark or inst), so that it is not
handed out again. Never from the style or a guess: a place whose write-up does not say is left alone.
"""
import sys,os,json,random
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(W,'tools')); sys.dont_write_bytecode=True
import kindrule as K, factrule as R, lookrule as L
HEAD='# Facts a source gives about a place (tools/facts.py set; the rules are in tools/factrule.py).\n# id: {key: (value, how it is known)}\n'
def table(): return L.read(os.path.join(W,'tools','facts_*.py'),'FACTS')
def myfile():
    import steady
    return os.path.join(W,'tools','facts_%s.py'%steady.key(os.path.join(W,'.factskey')))
def put_many(found):
    """add {place id: (kind, why)} to this workspace's own facts file in one write"""
    f=myfile(); cur={}
    if os.path.exists(f): cur={k:dict(v) for k,v in L.read(f,'FACTS')[0][1].items()}
    for pid,kw in found.items(): cur.setdefault(pid,{})['kind']=tuple(kw)
    open(f,'w',encoding='utf-8').write(HEAD+'FACTS={\n'+''.join(' %r:{%s},\n'%(k,', '.join('%r:%r'%(x,tuple(cur[k][x])) for x in sorted(cur[k]))) for k in sorted(cur))+'}\n')
    return 'tools/'+os.path.basename(f)
def main():
    os.chdir(W); a=sys.argv[1:]
    if not os.path.exists('build/sites.json'): os.system(sys.executable+' tools/build_sites.py > /dev/null')
    S=json.load(open('build/sites.json',encoding='utf-8')); M=R.merge(table())
    has=lambda s:bool((M.get(s['id']) or {}).get('kind'))
    # the thin landmark pins (ids beginning lm-) are made by the build from the landmark list and are in no place list: they keep their kind
    todo=[s for s in S if s.get('cat') in K.FROM and not has(s) and not s['id'].startswith('lm-')]
    waiting=[s for s in todo if s.get('cat') in K.CATCHALL]      # what next hands out and the count speaks of: 'gov' and 'bank' are kinds, and a courthouse is not waiting for a look
    if a and a[0]=='again':
        # the answers the name rule gave (it says so in "how it is known"), asked again in their own files: a later split may move them
        RULE=('its name says what it was built as',); T=table(); moved={}
        for f,d in T:
            for pid,row in d.items():
                k=row.get('kind') if isinstance(row,dict) else None
                if not k or k[1] not in RULE or k[0] not in K.FROM: continue
                s_=next((x for x in S if x['id']==pid),None)
                if not s_: continue
                nk,why=K.sort(dict(s_,cat=k[0]))
                if nk and nk!=k[0]: moved.setdefault(f,{})[pid]=(nk,why)
        n={}
        for d in moved.values():
            for k,why in d.values(): n[k]=n.get(k,0)+1
        said=', '.join('%d %s'%(n[k],k) for k in K.NEW if k in n) or 'none'; tot=sum(len(d) for d in moved.values())
        if '--dry' in a: print('%d place(s) would be moved (%s); nothing was written.'%(tot,said)); return
        for f,d in moved.items():
            cur={k:dict(v) for k,v in L.read(f,'FACTS')[0][1].items()}
            for pid,kw in d.items(): cur[pid]['kind']=tuple(kw)
            open(f,'w',encoding='utf-8').write(HEAD+'FACTS={\n'+''.join(' %r:{%s},\n'%(k,', '.join('%r:%r'%(x,tuple(cur[k][x])) for x in sorted(cur[k]))) for k in sorted(cur))+'}\n')
        print('%d place(s) moved (%s), each in the file its answer was in (%d file(s)). Run tools/build_sites.py to see them on the map.'%(tot,said,len(moved))); return
    if a and a[0]=='sort':
        found={}; 
        for s in todo:
            k,why=K.sort(s)
            if k: found[s['id']]=(k,why)
        n={}
        for k,why in found.values(): n[k]=n.get(k,0)+1
        said=', '.join('%d %s'%(n[k],k) for k in K.NEW if k in n) or 'none'
        if '--dry' in a: print('%d place(s) would be sorted (%s); nothing was written.'%(len(found),said)); return
        f=put_many(found) if found else '(no file)'
        print('%d place(s) sorted into %s: %s. %d are left in a catch-all for a look (python3 tools/kinds.py next). Run tools/build_sites.py to see them on the map.'%(len(found),f,said,len([s for s in waiting if s['id'] not in found]))); return
    if a and a[0]=='next':
        N=int(a[1]) if len(a)>1 and a[1].isdigit() else 30
        left=[s for s in waiting if not K.sort(s)[0]]; random.shuffle(left)
        left.sort(key=lambda s:'does not say' in K.sort(s)[1])      # the ones the name half answers come first: they are the quick ones
        print('%d place(s) are still in a catch-all with nothing on file%s'%(len(left),'.' if not left else ' (%d of them):'%min(N,len(left))))
        for s in left[:N]:
            st=' '.join(str(s.get('story') or s.get('hook') or '').split())
            print('\n%s  %s, %s  [%s]\n   why it was left: %s\n   %s'%(s['id'],s.get('name',''),s.get('town',''),s.get('cat'),K.sort(s)[1],st[:420]+('…' if len(st)>420 else '')))
        if left: print('\nRecord what the write-up says the place was built as (the kinds: %s; or the kind it has, to leave it):\n  python3 tools/facts.py set <id> kind <kind> "<the write-up\'s words that say so>"\nA write-up that does not say is left alone.'%', '.join(K.NEW))
        return
    done={}
    for s in S:
        k=(M.get(s['id']) or {}).get('kind')
        if k: done[k[0]]=done.get(k[0],0)+1
    print('Sorted so far: '+(', '.join('%d %s'%(done[k],k) for k in K.KINDS if k in done) or 'none')+'.')
    print('Left in a catch-all with nothing on file: %d (the rule can sort %d of them: python3 tools/kinds.py sort; the rest need a look: python3 tools/kinds.py next).'%(len(waiting),sum(1 for s in waiting if K.sort(s)[0])))
    more=sum(1 for s in todo if s.get('cat') not in K.CATCHALL and K.sort(s)[0])
    if more: print('And %d place(s) in a kind that was split later (the government buildings, the banks, the bridges, the works, the places of worship) whose name says the kind split out of it: python3 tools/kinds.py sort moves them.'%more)
if __name__=='__main__': main()
