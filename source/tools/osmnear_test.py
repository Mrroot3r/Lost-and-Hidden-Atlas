#!/usr/bin/env python3
"""tools/osmnear.py: which layer a word means, and the point it prints for a feature. Asks nothing of the network.
   python3 tools/osmnear_test.py
Why (a research pass, December 22, 2026): historic, amenity, parking, barriers and roads each answered "Invalid URL" (the
word was pasted into the service's address), and for a building the tool printed a corner of its outline, the vertex half
way round, so a pin set from it landed 5 to 25 m off the middle."""
import sys,os,io,contextlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:200]+']') if detail!='' else ''))
    if not cond: fails.append(name)
import osmnear as O
ok('the layers the docstring always named still mean themselves',[O.layer(w)[0] for w in ('railways','highways','waterways','buildings','amenities','tourism')]==['Railways','Highways','Waterways','Buildings','Amenities','Tourism'])
ok('a word in the singular, or roads for highways, finds its layer',[O.layer(w)[0] for w in ('amenity','building','railway','roads','road','highway','trail','shop','poi')]==['Amenities','Buildings','Railways','Highways','Highways','Highways','Trails','Shops','POIs'],[O.layer(w)[0] for w in ('amenity','building','railway','roads','road','highway','trail','shop','poi')])
l,pat,note=O.layer('parking')
ok('parking is the amenities layer, kept to what is tagged parking',l=='Amenities' and pat and pat.search('amenity=parking') and not pat.search('amenity=school'),(l,pat))
l,pat,note=O.layer('historic')
ok('a word with no layer of its own is not pasted into an address: it says there is none and what to ask instead',l is None and 'buildings' in note and 'historic' in note,note)
l,pat,note=O.layer('barriers')
ok('barriers too',l is None and 'no layer' in note.lower(),note)
l,pat,note=O.layer('zzzz')
ok('an unknown word lists the layers there are',l is None and all(w in note.lower() for w in ('railways','buildings','trails','water')),note)
# the point printed: the middle of a building, not a corner of it
SQ={'rings':[[[-73.0,42.0],[-73.0,42.001],[-72.999,42.001],[-72.999,42.0],[-73.0,42.0]]]}
c=O.centre(SQ)
ok('for an outline the point is its middle',abs(c[0]-(-72.9995))<1e-6 and abs(c[1]-42.0005)<1e-6,c)
L={'rings':[[[0,0],[0,10],[2,10],[2,2],[10,2],[10,0],[0,0]]]}
c=O.centre(L); ok('for an L-shaped building it is inside the building\'s span, not at a vertex',c not in [tuple(p) for p in L['rings'][0]] and 0<c[0]<10 and 0<c[1]<10,c)
ok('for a line it is the vertex half way along, as before',O.centre({'paths':[[[0,0],[1,1],[2,2]]]})==(1,1))
ok('for a point it is the point',O.centre({'x':-73.5,'y':42.5})==(-73.5,42.5))
ok('nothing to draw: None',O.centre({}) is None)
# several layers in one call (the rocks and caves pass, December 23, 2026: "buildings,tourism" was looked up as one layer of that
# name and refused, which read as "one layer a call"; and -g with nothing after it ended in a traceback)
ok('layers may be given apart or joined by commas',O.words(['buildings','tourism'])==['buildings','tourism'] and O.words(['buildings,tourism','pois'])==['buildings','tourism','pois'] and O.words(['buildings, tourism'])==['buildings','tourism'],O.words(['buildings,tourism','pois']) if hasattr(O,'words') else 'no words()')
ok('with none given the usual four are asked',O.words([])==['railways','highways','waterways','tourism'])
try: O.main(['38.2','-76.6','200','buildings','-g']); r='ran'
except SystemExit as e: r=str(e)
except Exception as e: r='died: '+type(e).__name__
ok('-g with no pattern after it is refused in words, not with a traceback',r not in ('ran',) and not r.startswith('died') and '-g' in r,r[:120])
try: O.main(['38.2','-76.6','200','buildings','-g','[unclosed']); r='ran'
except SystemExit as e: r=str(e)
except Exception as e: r='died: '+type(e).__name__
ok('and so is a pattern that cannot be read',not r.startswith('died') and r!='ran' and 'pattern' in r,r[:120])
# "osmnear.py ... | head" ended in a BrokenPipeError and its traceback (a research pass, December 27, 2026)
import subprocess as _sp
_p=_sp.Popen([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'osmnear.py'),'42.5','-73.9','100']+['zz-not-a-layer-%d'%i for i in range(4000)],stdout=_sp.PIPE,stderr=_sp.PIPE)
_first=_p.stdout.readline(); _p.stdout.close(); _err=_p.stderr.read().decode('utf-8','replace'); _p.wait()
ok('piped into a reader that stops early, it ends quietly',_first.startswith(b'##') and 'BrokenPipe' not in _err and 'Traceback' not in _err,_err[-300:])
print('%d FAILED'%len(fails) if fails else 'osmnear test passed'); sys.exit(1 if fails else 0)
