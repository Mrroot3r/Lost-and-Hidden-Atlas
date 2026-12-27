"""The kinds a catch-all was split into, and how a place already on the map is sorted into one (December 21, 2026).

The owner: "Civic seems like there's a lot ... opera houses and theaters are kind of their own thing. Town halls are kind of their own
thing. Post offices are definitely their own thing, and banks are their own thing"; and of houses, "some of them are like normal size
houses and some of them are like mansions". Civic held 4,216 places, three in ten of the map, 1,604 of them libraries; "Houses,
bridges & landmarks" held 2,421.

A kind says what a place was BUILT AS, which is what it looks like: a Carnegie library that is a museum now is still a library.

  sort(place) -> (kind, why) when the place's name, or the list it came in, says plainly which one kind it is
              -> (None, why) when it says nothing, or says two things: the place stays where it is until somebody looks

Only places in the kinds named in FROM are sorted, and only into the kinds named there: a "Grange ronde" among the landmarks is a
round barn in Quebec, not a Grange hall. tools/kinds.py runs this over the map and records each answer as the fact "kind"
(tools/facts_<four letters>.py); build_sites.py lays that over the place's cat. A new place is written with its kind from the start.
Test: tools/kind_test.py, which also holds KINDS to the app's own list (CAT in src/app.js).
"""
import re

# every kind, in the order the app lists them (CAT in src/app.js: the test keeps the two the same)
KINDS=('amuse','hotel','tavern','canal','rail','industry','furnace','mill','mine','brewery','worship','synagogue','burial','town','civic','library','gov','fire','jail','post','school','theatre','lodge','bank','shop','fort','water','inst','park','light','landmark','house','mansion','bridge','cbridge','barn','farm','tower','rock','curio','lidar')
NEW=('library','gov','jail','post','school','theatre','lodge','bank','shop','house','mansion','bridge','barn','tower','furnace','tavern','farm','cbridge','mill','mine','brewery','fire','synagogue')
# the kinds of the last split (December 26, 2026). tools/kinds.py again --into moves a place somebody had settled by hand only into one of these:
# whoever settled it could not have chosen a kind that was not there yet
LATEST=('farm','cbridge','mill','mine','brewery','fire','synagogue')
# a family: the kind a filter chip stands for, and the kinds that were split out of it (the app's FAMILY is the same list)
FAMILY={'civic':('library','gov','fire','jail','post','school','theatre','lodge','bank','shop'),'landmark':('house','mansion','bridge','cbridge','barn','farm','tower'),'hotel':('tavern',),'industry':('furnace','mill','mine','brewery'),'worship':('synagogue',)}
def family(kind):
    """The old kind a split kind came out of ('house' -> 'landmark'), and any other kind itself. Code that treated one of
    the catch-alls in a way of its own (the old-map step skips landmarks) asks this, so the split changes nothing there."""
    for old,parts in FAMILY.items():
        if kind in parts: return old
    return kind
# Two of the new kinds were split again on December 23, 2026 (the owner, with the icons on his phone: post offices "have like the
# government building sign, which I think isn't the right fit ... you could just have a piece of mail"; and banks "could have the
# same symbol, but with like a $ sign"): a post office is 'post', out of 'gov', and a shop, a market or any other commercial
# building is 'shop', out of 'bank', which is now banks alone. A building put up as a post office AND a courthouse or a custom
# house (a federal building) says two things and stays 'gov'.
# Five more kinds came out the same day (the owner, of the five put to him: "Yeah, I think those splits are good"; and before that,
# "it doesn't matter if there's more types, because you can immediately tell what it is by looking at it"): fire towers and lookouts
# ('tower') and barns ('barn') out of the landmarks, iron furnaces, forges and ironworks ('furnace') out of the mills, taverns, old
# inns and stage stops ('tavern') out of the hotels, and jails and lockups ('jail') out of the courthouses and town halls. Hotels and
# mills are kinds in their own right, as the courthouses are: nothing in them waits for a look. A prison or a penitentiary is an
# institution and stays one. "Inn" alone does not make a tavern: the Grove Park Inn and the Old Faithful Inn are hotels.
# A tavern is one wherever it was filed (a stage station among the landmarks), and so is a county jail among the institutions.
# Seven more on December 26, 2026 (the owner, of farmsteads drawn with the landmarks' obelisk: "a good placeholder", and "another pass
# ... to give those some new icons"; told "you can go ahead and work on the new kinds icons"): farms and ranches ('farm') out of the
# landmarks; covered bridges ('cbridge') out of the bridges, 805 of 1,152; mills ('mill'), mines and quarries ('mine') and breweries,
# distilleries and wineries ('brewery') out of the works; fire stations ('fire') out of the courthouses and town halls, where the name
# rule had put them; and synagogues ('synagogue') out of the places of worship, which are drawn with a cross.
# A rolling mill or a steel mill is heavy industry and stays with the works. A "Mill Street" or a "Mine Hill" names a street or a hill.
# A homestead or a plantation is a house or a mansion, as before; a poor farm or a prison farm is an institution.
FROM={'civic':('library','gov','fire','jail','post','school','theatre','lodge','bank','shop','tavern'),
      'landmark':('house','mansion','bridge','cbridge','barn','farm','tower','tavern'),
      'inst':('school','mansion','jail'),
      'gov':('post','jail','fire'),
      'bank':('shop',),
      'hotel':('tavern',),
      'house':('tavern',),
      'bridge':('cbridge',),
      'worship':('synagogue',),
      'industry':('furnace','mill','mine','brewery')}
# the kinds that hold what nobody has sorted yet: tools/kinds.py next hands out their places. 'gov' and 'bank' are kinds in their own
# right: a courthouse is not waiting for a look.
CATCHALL=('civic','landmark','inst')

# Words that hold "house" or "hall" and are not a dwelling or say which hall it is: taken out of the name before "house" is looked for.
_NOT_HOUSE=r"(half-?way|hoist|stage|jail|hog|opera|court|custom|customs|meeting|school|town|state|engine|fire|hose|toll|station|club|carriage|coach|ice|power|pump|round|light|public|counting|market|gate|boat|bath|spring|smoke|packing|ware|block|guard|pilot|play|store|work|poor|alms|field|chapter|summer|spite|tea|glass|green|hot|malt|oast|slaughter|wheel|well|weigh|lake|watch|treasure|cook|bake|brew|still|sugar)[ -]?house"
_P={
 'library':r"\blibrar(y|ies)\b|\bathen(a|ae|æ)um\b",
 'gov':r"\bcourt ?house\b|\b(city|town|village|borough|township|municipal|county|federal|state office) (hall|building|offices?)\b|\bcustoms? ?(house|building|office)\b|\barmou?ry\b|\bpolice\b|\bstate ?house\b|\bcapitol\b(?! (avenue |street |hill |city )?(theat|cinema|records|avenue|street|hill|reef|peak|city|dome|rock))|\bcity-county\b|\bhall of records\b|\bland office\b|\bregistry of deeds\b|\bcounty clerk\b|\bsurrogate\b",
 'jail':r"\b(jail|jailhouse|gaol|lock-?up|calaboose)s?\b",
 'post':r"\bpost ?offices?\b|\bbureau de poste\b",
 'school':r"\bschool(house)?s?\b|\bacadem(y|ies)\b|\bcollege\b|\buniversity\b|\bseminary\b|\bkindergarten\b",
 'theatre':r"\btheat(re|er)s?\b|\bopera\b|\bmusic hall\b|\bplayhouse\b|\bauditorium\b|\bcinema\b|\bnickelodeon\b|\bvaudeville\b",
 'lodge':r"\bmasonic\b|\bmasons?\b|\bodd ?fellows\b|\bi\.? ?o\.? ?o\.? ?f\b|\bgrange\b(?! ronde)|\belks\b|\bb\.? ?p\.? ?o\.? ?e\b|\bpythia(n|s)\b|\bscottish rite\b|\bshrine(rs)?\b|\bred ?men\b|\bwoodmen\b|\bg\.? ?a\.? ?r\.? (hall|post|memorial)\b|\beagles\b|\bmoose (lodge|hall|temple|home|club|building)\b|\border of moose\b|\blodge (no\.?|number|#) ?\d+|\bfraternal\b|\bknights of\b|\beastern star\b|\bforesters\b",
 'bank':r"\bbanks?\b(?! (street|row)\b)|\bsavings\b|\btrust (company|co\.?)\b|\bbuilding (and|&) loan\b|\bloan (and|&) trust\b|\bbanking\b",
 'shop':r"\b(general |department |drug ?|hardware |country |company )?stores?\b|\bblock\b|\bmercantile\b(?! ((national|state|trust|savings) )?bank)|\bemporium\b|\barcade\b|(?<!machine )(?<!blacksmith )(?<!repair )(?<!print )(?<!car )(?<!carriage )(?<!wagon )(?<!pattern )(?<!boiler )(?<!railroad )(?<!work)\bshops?\b|\bpharmacy\b|\bapothecary\b|\bmarket\b(?! (street|square|place|avenue|road)\b)",
 'mansion':r"\bmansions?\b|\bmanor\b|\bcastle\b(?! (hill|rock|island|hall|clinton|pinckney|williams?|garden|peak|creek|point|valley|street|avenue|road|dome|mountain|crags?|lake|bay|park|san marcos)\b)|\bestate\b|\bch(a|â)teau\b|\bvilla\b|\bplantation\b",
 'house':r"\bhouses?\b|\bhomestead\b|\bcottages?\b|\bcabin\b|\bresidence\b|\bfarmhouse\b|\bhome\b|\brow ?houses\b|\bparsonage\b|\bbungalow\b|\bduplex\b|\btenement\b|\bapartments?\b|\bbirthplace\b",
 'bridge':r"\bbridges?\b|\bviaduct\b|\btrestle\b|\bstone arch\b",
 'barn':r"(?<!fire )(?<!car )(?<!trolley )\bbarns?\b|\bgrange ronde\b",      # a fire barn is a fire house and a car barn a trolley depot
 'tower':r"\bfire ?towers?\b|\bfire lookout\b|\blookout (tower|cab|cabin|house)\b",
 'furnace':r"(?<!flint )(?<!glass )(?<!lime )\bfurnaces?\b(?! (creek|brook|road|street|run|hill|mountain|branch|town|village)\b)|(?<!valley )(?<!old )(?<!pigeon )(?<!clifton )\bforges?\b(?! (road|street|river|pond|hill|village)\b)|\bbloomer(y|ies)\b|\biron ?works\b",
 'farm':r"\bfarm(s|stead|steads)?\b|\branch(o|es)?\b|\bdair(y|ies)\b|\borchards?\b|\bvineyards?\b",
 'cbridge':r"\bcovered\b|\bponts? couverts?\b|\bkissing bridge\b",
 'mill':r"(?<!rolling )(?<!steel )(?<!slitting )(?<!iron )(?<!cement )\bmills?\b(?! (street|road|avenue|lane|creek|brook|river|run|pond|hill|village|district|town|city|valley|neck|point|island)\b)|\bgrist ?mill\b|\bsaw ?mill\b|\bwind ?mill\b|\bmoulins?\b",
 'mine':r"\bmines?\b(?! (road|street|hill|brook|creek|run|mountain|lane|ridge|falls)\b)|\bquarr(y|ies)\b|\bcollier(y|ies)\b|\bcoal breaker\b|\bbreaker\b|\bmining\b|\badit\b|\bgold dredge\b",
 'brewery':r"\bbrewer(y|ies)\b|\bbrewing\b|\bdistiller(y|ies)\b|\bdistilling\b|\bmalt ?house\b|\bwiner(y|ies)\b|\bwine (cellars?|company|co\.?)\b",
 'fire':r"\bfire ?(house|station|hall|barn)s?\b|\bfire (department|headquarters|company|co\.?|engine)\b|\bengine (house|company|co\.?)\b|\bhose (house|company|co\.?)\b|\bhook (and|&) ladder\b|\bcaserne de pompiers\b",
 'synagogue':r"\bsynagogues?\b|\bshul\b|\btemple (beth|b[’']?nai|emanu|israel|sinai|shalom|sholom|ohabei|adath|mishkan|rodef|rodeph|tifereth|anshe|ahavath|ohev|judea|zion|concord|de hirsch)\b|\b(congregation|kehilath|khal|chevra|agudath?|ahavath?|anshe|anshei|shearith|sherith|shaare[iy]?|kneseth|mikveh|ohab|ohav|ohev|tifereth|tiferet|adath|b[’']?nai|bnai|beth (israel|el|jacob|joseph|shalom|sholom|david|abraham|hamedrash|hamidrash|zion|tephilah|tefilah|elohim|emeth|am|ahabah|or|torah|judah|sholem))\b",
 'tavern':r"\btaverns?\b|\bordinary\s*($|[(,])|\bstage ?coach (inn|stop|station|house|tavern)\b|\bstage (stop|station|house)\b|\bpublic house\b|\bhalf-?way house\b(?! hotel)|\bcoach(ing)? inn\b|\bdrovers? inn\b",
}
_P={k:re.compile(v,re.I) for k,v in _P.items()}
# said of a school that is not a school building of the ordinary kind: left for a person
_SCHOOL_NOT=re.compile(r"\b(reform|training|industrial|correction|asylum|hospital|prison|penitentiar|sanator|orphan|feeble|epilep|custodial)|\bstate school\b|\bcolony\b|\bindian\b|\bcollege of (physicians|surgeons)\b|\bat\b[^,]*\b(university|college)\b",re.I)
# among the institutions a bare "School" is as often a state institution (Fernald School, Willowbrook State School) or a boarding
# school of the Indian service as a place of teaching: there the name has to say more
_SCHOOL_SURE=re.compile(r"\b(college|university|academ(y|ies)|seminary|normal school|high school|schoolhouse)\b",re.I)
# words that say the place is something else, whatever kind its name also speaks for
_NOT={'farm':re.compile(r"\b(poor|county|prison|state|town|city|work|penal|convict|funny) ?farm\b|\bfarm (road|street|lane|bridge|creek|brook)\b|\bfarmers?[’']? (market|bank|exchange|union|and |& )|\branch(o)? (road|house|style)\b|\bmuseum\b|\bchurch\b|\bschool\b",re.I),
      'synagogue':re.compile(r"\b(church|chapel|baptist|methodist|lutheran|presbyterian|episcopal|catholic|cathedral|mission|meeting ?house|cemetery|community cent(er|re)|hospital|school|home for)\b",re.I),
      'mill':re.compile(r"\b(village|housing|workers|tenements?|district|covered bridge|store)\b",re.I),
      'mansion':re.compile(r"\b(highway|parkway|turnpike|trails|hospital|asylum|sanator\w*)\b",re.I),
      'bridge':re.compile(r"\bbattle ?(site|field|ground)\b|\bfarm\b",re.I),
      'house':re.compile(r"\bfuneral home\b|\bfire ?tower\b|\blookout\b|\bmemorial building\b|\bobservatory\b",re.I)}
# brackets make a house a mansion only when they end in the word: "(Gist mansion)", not "(Philipsburg Manor tenant farmhouse)"
_MEND=re.compile(r"\b(mansions?|manor|castle|estate|ch(a|â)teau|villa|plantation)( house)?( ruins?| site)?\s*$",re.I)
def _side(name):
    """the words in brackets, and the kinds they speak for"""
    parts=[q.strip() for b in re.findall(r"\(([^)]*)\)",name) for q in re.split(r"[,;]",b)]
    side=' '.join(parts); ws=says(side)
    if 'mansion' in ws and not any(_MEND.search(q) for q in parts):
        ws=[k for k in ws if k!='mansion']
        if 'house' not in ws and _P['house'].search(re.sub(_NOT_HOUSE,' ',' '+side+' ',flags=re.I)): ws.append('house')
    return side,ws

def says(name):
    """every new kind the name speaks for"""
    n=' '+re.sub(r"[’']s\b",'',name)+' '; out=[]
    bare=re.sub(_NOT_HOUSE,' ',n,flags=re.I)
    for k in NEW:
        if _P[k].search(bare if k=='house' else n): out.append(k)
    if 'mansion' in out and 'house' in out: out.remove('house')      # "the Smith House (mansion)", "Castle House": the larger word wins
    if 'cbridge' in out and 'bridge' in out: out.remove('bridge')      # a covered bridge is a bridge: the narrower word wins
    if 'fire' in out and 'house' in out and not _P['house'].search(_P['fire'].sub(' ',bare)): out.remove('house')      # a fire house, an engine house, a hose house
    if 'brewery' in out and 'house' in out and re.search(r"\bmalt ?house\b",n,re.I) and not _P['house'].search(re.sub(r"\bmalt ?house\b",' ',bare,flags=re.I)): out.remove('house')
    if 'mill' in out and 'brewery' in out and re.search(r"\bcider mill\b",n,re.I): out.remove('brewery')
    if 'tower' in out and 'house' in out: out.remove('house')      # a fire tower "and observer's cabin", a "Lookout Cabin": the cabin goes with the tower
    if 'jail' in out and 'house' in out and re.search(r"\b(sheriff|jailer|jailor|marshal|keeper)\b",n,re.I): out.remove('house')      # the sheriff's house was built on to the jail
    if 'school' in out and _SCHOOL_NOT.search(n): out.remove('school'); out.append('?')
    return out

_WAS=re.compile(r"\b(former|formerly|old|original|originally|built as|once|was)\b|\b1[6-9]\d\d\b",re.I)
def sort(s):
    """(kind, why) or (None, why) for one place: s has name, cat and, when known, new (the key of the list it came in)"""
    cat=s.get('cat')
    if cat not in FROM: return (None,'not in a kind that was split')
    if str(s.get('new') or '').startswith('carnegie') and cat=='civic': return ('library','it came in a list of Carnegie libraries')
    if str(s.get('new') or '').startswith('lookout_') and cat=='landmark': return ('tower','it came in a list of fire lookouts')      # "Aztec Peak Lookout": out West the name seldom says fire, and a bare "lookout" elsewhere may be a view from a road
    name=s.get('name') or ''
    # words in brackets are most often what the building is now, or another name for it: they count only when they say they are the past
    main=re.sub(r"\([^)]*\)",' ',name); side,ws=_side(name)
    w=says(main)
    # "Rush Rhees Library, University of Rochester": the building comes first and where it stands after the comma
    if len(w)>1 and ',' in main:
        head=says(main.split(',')[0])
        if len(head)==1 and set(w)-set(head)<={'school'}: w=head
    if not w and side:
        # a house or a bridge among the landmarks is often named in brackets ("Edgewood (Thomas House)"); elsewhere the brackets may hold today's tenant
        # (so is a tavern among the hotels: "Walloomsac Inn (Dewey's Tavern)" is the tavern's later name and its first)
        if ws and not _WAS.search(side) and not (cat in ('landmark','hotel') and len(ws)==1 and ws[0] in FROM[cat]): return (None,'only the words in brackets say what it is ('+', '.join(ws)+'): needs a look')
        w=ws
    if w==['house'] and 'mansion' in ws: w=['mansion']      # "1890 House Museum (Wickwire mansion)": the larger word wins here too
    if cat=='bridge' and 'cbridge' in w: return ('cbridge','its name says what it was built as')      # "Horton Mill Covered Bridge", "Forge Covered Bridge": among the bridges the mill or the forge is only whose bridge it was
    if cat=='inst' and w==['mansion'] and not re.search(r"\b(mansions?|estate)\b",name,re.I): return (None,'a manor, a castle or a villa among the institutions may be a home for the aged or a college: needs a look')
    if cat=='inst' and w==['school'] and not _SCHOOL_SURE.search(main): return (None,'a "school" among the institutions may be a state institution: needs a look')
    if len(w)==1 and w[0] in _NOT and _NOT[w[0]].search(main): return (None,'its name also says it is something else: needs a look')
    if '?' in w: return (None,'its name says a school of a kind that needs a look')
    if w==[cat]: return (None,'its name says the kind it has')      # a courthouse among the government buildings, a bank among the banks
    if len(w)>1: return (None,'its name says more than one thing: '+', '.join(w))
    if len(w)==1 and w[0] in FROM[cat]: return (w[0],'its name says what it was built as')
    if len(w)==1: return (None,'its name says '+w[0]+', which is not often found among these: needs a look')
    return (None,'its name does not say')

LABEL={'farm':'Farms & ranches','cbridge':'Covered bridges','mill':'Mills','mine':'Mines & quarries','brewery':'Breweries & distilleries','fire':'Fire stations','synagogue':'Synagogues','tower':'Fire towers & lookouts','barn':'Barns','furnace':'Iron furnaces & forges','tavern':'Taverns, inns & stage stops','jail':'Jails & lockups','library':'Libraries','gov':'Courthouses & town halls','post':'Post offices','school':'Schools & colleges','theatre':'Theatres & opera houses','lodge':'Lodges & fraternal halls','bank':'Banks','shop':'Shops & commercial buildings','house':'Houses','mansion':'Mansions & estates','bridge':'Bridges'}
