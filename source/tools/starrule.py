"""How exciting a place is to find: one to five stars (the owner, December 25, 2026: "here's a castle on an island that I've
never heard of: that's a 5 out of 5. And here's a plaque or something. I want to make it easier to find the more interesting
stuff first").

  5  you would drive two hours for this alone
  4  the best thing in its town; worth a detour
  3  worth a stop if you are near
  2  a good old building of a common kind ("it's just a church")
  1  little to see: a plaque, a marker, a trace, a place that is gone

It is about how interesting the place is to look at and to find, not how old it is or how much is written about it. Fame
neither raises nor lowers it (the owner: "I don't think it's fair to lower stuff just because it's famous").

Every place has a rating. first(s) works one out from what is on file, 1 to 4, and costs nothing: it is a first guess, crude
on purpose, and it NEVER gives a 5. A person or a session that has read about the place gives the real one with
  python3 tools/facts.py set <id> stars <1-5> "<who says so, and in a few words why>"
for a place already on the map, or says stars=<1-5> in the place's own entry when writing it (a 5 says why: starsw='...').
The rating recorded afterwards wins over the entry's own, and either wins over the guess (stars()). The build puts the result
on every place as sr. Test: tools/star_test.py."""
import re
BIG=re.compile(r'\b(castle|cathedral|basilica|abbey|monastery|fortress|penitentiary|asylum|sanatorium|sanitarium|state hospital|lighthouse|ghost town|capitol|observatory|aqueduct|viaduct|tunnel|citadel|palace|chateau|armory|arsenal|opera house|grand hotel|roundhouse|trestle|smelter|stamp mill|grain elevator|shot tower|covered bridge|round barn)\b')
SMALL=re.compile(r'\b(marker|plaque|tablet|milestone|boundary stone|monument|memorial|statue|site of)\b')
RARE=re.compile(r'\b(largest|tallest|oldest (surviving|standing|known)|only (surviving|remaining|known)|one of the (finest|largest|best|few|last)|last (surviving|remaining))\b')
WILD=re.compile(r'\b(island|cliff|gorge|waterfall|summit|canyon|underground)\b')
MORE=('mansion','town','furnace','tower','rail','canal','mine','mill','brewery','military','fort','inst','industry','theatre','hotel','light','rock','park')      # mills and breweries were 'industry' until December 26, 2026: their first guess stays what it was
def first(s):
    """the first-pass rating of a place from what is on file: 1 to 4, never 5"""
    name=('%s %s'%(s.get('name',''),s.get('name2',''))).lower()
    text=' '.join(str(s.get(k,'')) for k in ('name','name2','hook','story','look')).lower()
    cat=s.get('cat'); st=s.get('st')
    if cat=='lidar' or st in ('gone','marker'): return 1      # nothing stands: a lead in the woods, a place that is gone, a marker where it was
    x=2.0
    if cat=='curio' or SMALL.search(name): x=1.4
    if st=='traces': x=1.4
    if cat in MORE: x+=0.5
    if st=='ruins': x+=0.8      # what this map's readers come for
    if BIG.search(name): x+=0.9
    elif BIG.search(text): x+=0.3
    if 'national historic landmark' in text or 'world heritage' in text: x+=1.0
    if RARE.search(text): x+=0.5
    if WILD.search(text): x+=0.3
    if len(str(s.get('story','')))>900: x+=0.2
    return max(1,min(3 if st=='traces' else 4,int(x+0.5)))
def given(v):
    """a rating somebody gave, as a number, or None when it is not one of 1 to 5 (3 and '3' are both a rating)"""
    v='' if v is None or isinstance(v,bool) else str(v).strip()
    return int(v) if v in ('1','2','3','4','5') else None
def stars(s,fact=None,own=None):
    """a place's rating: the one recorded for it afterwards (the fact "stars"), else its entry's own stars=, else the first guess"""
    return given(fact) or given(own) or first(s)
SCALE="5 you would drive two hours for this alone, 4 the best thing in its town, 3 worth a stop if you are near, 2 a good old building of a common kind, 1 little to see"
def place_problem(p):
    """what is wrong with a place entry's stars= and starsw=, as a sentence; None when they are in order or not given"""
    v=p.get('stars'); w=' '.join(str(p.get('starsw') or '').split())
    if v in (None,''):
        return "starsw= says why, and there is no stars= for it to explain: give the rating, stars=<1 to 5>" if w else None
    if given(v) is None: return "stars=%r must be a whole number from 1 to 5 (%s)"%(v,SCALE)
    if given(v)==5 and len(w.split())<4: return "stars=5 has to say why in a few words: starsw='<what makes this a place to drive two hours for>'. A 5 is rare, a handful in a state; if no such reason comes to mind it is a 4"
    return None
