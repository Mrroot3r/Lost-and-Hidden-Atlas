#!/usr/bin/env python3
"""Taking a place off the map, and calling it back (the fact "off"; the rules: tools/factrule.py; test tools/off_test.py).

   python3 tools/off.py                          how many places are off, and the commands
   python3 tools/off.py list                     the places that are off: id, name, why, who asked
   python3 tools/off.py take <id> late|modern|notwanted|nearmiss "<who asked and why>"
                                                 take a place off the map
   python3 tools/off.py back <id> "<who asked and why>"
                                                 put it back

The reasons:
   late        a standing building put up after 1945 that is none of the kinds that stay (a fire tower, a covered bridge,
               a late building in an old style, an abandoned or vanished place): GUIDE.md section 5, rule 8; tools/agerule.py
   modern      a modernist or brutalist building, whatever its year (the same rule)
   notwanted   anything else that is "not what the Atlas is for": say what, in the words that follow
   nearmiss    a place close to what the Atlas is for that fits its rule oddly and is still worth finding: say what it misses
               by, and why it is worth finding. A near miss that is only late says late.

A near miss goes on, behind the switch (the owner, December 26, 2026; GUIDE.md section 5, rule 8, "Near misses"): a session
that meets one in its ground may write it up in full like any place and take it off in the same batch (tools/build_sites.py
first, so that the new place counts), and it then shows only to a reader who switches on "Show places outside the Atlas's
rule". Not something to go looking for; what is far from the Atlas's purpose is still left out, not written up and taken off.

A place taken off is NOT cut out of its list. Its entry, its id, its pictures and everything recorded about it stay; it
carries the fact "off" in this workspace's tools/facts_<four letters>.py, which travels in your pull request, and the
build leaves it out of the map (it is written to build/off.json instead). So calling one back is one command, a new
place cannot be put on the same spot by mistake (check.py still sees the entry), and the briefing for an area
(tools/start.py) and the count of what is left to add (tools/gaps.py) still know it was there.

Who may: the owner's own word (his report "Not what the Atlas is for", or his say in the maintainer's chat), or a place
that plainly breaks rule 8 found by a session that read its write-up, or a near miss the session itself is adding. Never
on a stranger's report alone.
Run tools/build_sites.py afterwards to see the map without it (or with it again)."""
import sys,os,json
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import factrule as R, lookrule as L, facts as F
def _load(name):
    f=os.path.join(W,'build',name)
    return json.load(open(f,encoding='utf-8')) if os.path.exists(f) else []
def held():
    """{id: [(file, (why, who asked))]} for every place a facts file says is off"""
    out={}
    for f,d in F.table():
        for pid,row in d.items():
            if R.off(row): out.setdefault(pid,[]).append((f,tuple(row['off'])))
    return out
def write(f,cur):
    open(f,'w',encoding='utf-8').write(F.HEAD+'FACTS={\n'+''.join(' %r:{%s},\n'%(k,', '.join('%r:%r'%(x,tuple(cur[k][x])) for x in sorted(cur[k]))) for k in sorted(cur))+'}\n')
def main():
    os.chdir(W); a=sys.argv[1:]; H=held()
    names={s['id']:s.get('name','') for s in _load('off.json')+_load('sites.json')}
    if not a:
        print('%d place(s) are off the map.'%len(H))
        print('  python3 tools/off.py list\n  python3 tools/off.py take <id> %s "<who asked and why>"\n  python3 tools/off.py back <id> "<who asked and why>"'%'|'.join(R.OFF)); return 0
    if a[0]=='list':
        print('%d place(s) are off the map:'%len(H))
        for pid in sorted(H): print('  %s  %s  [%s]  %s'%(pid,names.get(pid,''),H[pid][-1][1][0],H[pid][-1][1][1]))
        return 0
    if a[0]=='take' and len(a)==4:
        pid,why,how=a[1],a[2].lower(),' '.join(a[3].split())
        if pid not in {s['id'] for s in _load('sites.json')}:
            print('Nothing was changed: %s is not a place on the map%s.'%(pid,' (it is off already: python3 tools/off.py list)' if pid in H else ' (give its id as its place list has it; a new place counts once tools/build_sites.py has run)')); return 1
        bad=R.problem('off',(R.clean('off',why) or why,how))
        if bad: print('Nothing was changed: '+bad+'.'); return 1
        f,n=F.put(pid,{'off':(why,how)})
        print('Off the map: %s (%s), %s. Recorded in %s. Its entry and id stay in its list. Run tools/build_sites.py to see the map without it; to put it back: python3 tools/off.py back %s "<who asked and why>"'%(pid,names.get(pid,''),why,f,pid)); return 0
    if a[0]=='back' and len(a)==3:
        pid,how=a[1],' '.join(a[2].split())
        if pid not in H: print('Nothing was changed: %s is not off the map (python3 tools/off.py list).'%pid); return 1
        if len(how)<12: print('Nothing was changed: say who asked for it back and why, a dozen characters at least.'); return 1
        for f,_ in H[pid]:
            cur={k:dict(v) for k,v in L.read(f,'FACTS')[0][1].items()}
            cur.get(pid,{}).pop('off',None)
            if not cur.get(pid): cur.pop(pid,None)
            write(f,cur)
        print('Back on the map: %s (%s). The fact was taken out of %s. (%s) Run tools/build_sites.py to see it.'%(pid,names.get(pid,''),', '.join('tools/'+os.path.basename(f) for f,_ in H[pid]),how)); return 0
    print(__doc__); return 1
if __name__=='__main__': sys.exit(main())
