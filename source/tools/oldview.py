#!/usr/bin/env python3
"""An old view for a town: a photograph of the place as it was, from the first years of photography to 1930, shown in the
town's gallery with its year. (The owner, December 11, 2026: "for the historical towns, like the green dots, if we could
put like an old photo of them, like an early 1900s, mid 1800s photo, showing the old town, like what it looked like.")

   python3 tools/oldview.py                        how many towns wait
   python3 tools/oldview.py next [8]               towns nobody has looked at yet, in a different order each time
   python3 tools/oldview.py look <place id> ...    the candidates for each: a numbered sheet to LOOK at (research/oldview_<id>.jpg) and a list
   python3 tools/oldview.py set <place id> <n> ["<a few words about what it shows>"]
   python3 tools/oldview.py set <place id> none "<what the candidates showed instead>"

What the tool decides, so that no session can get it wrong. Only Wikimedia Commons, only a free licence and a photographer
(or a publisher) to credit, as for every picture on the Atlas (tools/photo_find.py). Only a file whose OWN RECORD dates it
1839 to 1930: the year shown beside the picture ("1890", "about 1905", "1900 to 1910", "1900s", "after 1898") is read from that record
by when() and never typed, and a record that names any later year is passed over ("photographed 2015, built 1890"). Only a
file whose title, description or categories name the town, and not one that names another state. Never a map, a plan, or
what its words call a portrait. The address, size, credit and licence are copied from Commons.

What the session decides, by looking: WHICH candidate shows the TOWN, a street, a row of buildings, the place from a hill,
the square. Not one building close up unless it is the heart of the place, not people posed for the camera, not an event.
Two things count that did not at first (the owner, December 12, 2026: "maybe we're being too strict on it"). For a district,
a square or a street INSIDE a larger town, when nothing shows that part itself, a view of the town's main street or centre
in those years: the words then name the street and the town ("Massachusetts Street, downtown Lawrence"), and `look` says so
for such a place. And when there is no photograph, a drawn bird's-eye view of those years, the kind towns had printed of
themselves: the list marks it A DRAWING and its words must begin "Drawn". A photograph is chosen before a drawing.
An old view of the wrong town is worse than none: read each candidate's name and description against the place's own
write-up, and say `none` with what you saw when no candidate plainly shows this town. The few words (90 letters at most)
say what is in the picture, from looking and from its record: "Main Street looking east", "The town from the hill above".

A choice is kept as a row of OLD in this workspace's pics file (tools/pics_<four letters>.py), beside the place's other
pictures; tools/check.py checks every row with row_problem(). The build puts it in the place's gallery after the first
picture (photo_find.merge_more). Test: tools/oldview_test.py."""
import sys,os,re,json,time,glob,random,datetime
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE); sys.path.insert(0,HERE)
import photo_find as pf
FIRST,LAST=1839,1930
ABOUT=re.compile(r'(?i)\b(circa|ca\.?|c\.|about|approximately|approx\.?)\s*(?=\d)')
def when(text):
    """the time to show beside an old view, from the words of the file's own date record; None when they do not date it FIRST to LAST"""
    t=re.sub(r'\s+',' ',str(text or '')).strip()
    t=re.sub(r'date QS:.*$','',t)                                   # Commons repeats the date for machines after the words, and a span's century is a year of its own there (+1500, +1950): only the words are the date
    t=re.sub(r'(?i)digital item published[^.]*(\.|$)',' ',t)      # the New York Public Library adds the day its scan went up: not the photograph's date
    doubt='?' in t; t=re.sub(r'[\[\]?]','',t)                       # "1870?-1900?", "[ca. 1890]": a doubtful date is an "about" date
    ys=[int(y) for y in re.findall(r'(?<!\d)(1[5-9]\d\d|20\d\d)(?!\d)',t)]
    if not ys or any(y<FIRST or y>LAST for y in ys): return None
    dec=re.search(r'(?<!\d)(1[89]\d0)s\b',t); rng=re.search(r'(?<!\d)(1[89]\d\d)\s*(?:-|–|—|to|and|/)\s*(1[89]\d\d)(?!\d)',ABOUT.sub('',t))
    if dec and len(set(ys))==1: s=dec.group(1)+'s'
    elif rng and int(rng.group(1))<int(rng.group(2)): s='%s to %s'%(rng.group(1),rng.group(2))
    else:
        s=str(ys[0])      # one year. "after 1898" and "before 1900" are not that year: the label says what the record says
        if len(set(ys))==1 and re.search(r'(?i)\b(not before|after|later than)\b',t): return 'after '+s
        if len(set(ys))==1 and re.search(r'(?i)\b(not after|before|earlier than)\b',t): return 'before '+s
    return ('about ' if doubt or ABOUT.search(t) else '')+s
WHEN=re.compile(r'(about )?(1[89]\d\d( to 1[89]\d\d)?|1[89]\d0s)|(after|before) 1[89]\d\d')
PORTRAIT=re.compile(r'(?i)\b(portrait|portraits|headshot|mug ?shot|cabinet card|carte de visite|bust of|self-portrait|wedding|funeral)\b')
DROP=re.compile(r'(?i)\s*\(.*?\)|\b(national )?historic (district|site|townsite)\b|\b(main street|downtown|old town|ghost town|town ?site|village site|site of|ruins of)\b')
def town_of(s):
    """the name a photograph's own words would call the town by"""
    t=pf._town(s)
    return t or re.sub(r'\s+',' ',DROP.sub(' ',str(s.get('name') or ''))).strip(' ,:-')
# How a photograph's own words name a state besides its full name: the postal letters after a comma ("Saratoga, NY"), and the
# old abbreviations the stereograph and postcard publishers printed ("Saratoga, N.Y", "Cuba, Mo."). A town's name alone is not
# enough: the first live look (December 11, 2026) offered Havana for Cuba, Missouri and the general for Custer, Idaho.
OLDABBR={'Alabama':'Ala','Arizona':'Ariz','Arkansas':'Ark','California':'Cal|Calif','Colorado':'Colo|Col','Connecticut':'Conn|Ct','Delaware':'Del','Florida':'Fla','Georgia':'Ga','Illinois':'Ill|Ills','Indiana':'Ind','Kansas':'Kan|Kans|Kas',
 'Kentucky':'Ky','Louisiana':'La','Maryland':'Md','Massachusetts':'Mass','Michigan':'Mich','Minnesota':'Minn','Mississippi':'Miss','Missouri':'Mo','Montana':'Mont','Nebraska':'Neb|Nebr','Nevada':'Nev','New Hampshire':'N\\.? ?H',
 'New Jersey':'N\\.? ?J','New Mexico':'N\\.? ?M|N\\.? ?Mex','New York':'N\\.? ?Y','North Carolina':'N\\.? ?C','North Dakota':'N\\.? ?D|N\\.? ?Dak','Oklahoma':'Okla','Oregon':'Ore|Oreg','Pennsylvania':'Pa|Penn|Penna','Rhode Island':'R\\.? ?I',
 'South Carolina':'S\\.? ?C','South Dakota':'S\\.? ?D|S\\.? ?Dak','Tennessee':'Tenn','Texas':'Tex','Vermont':'Vt','Virginia':'Va','Washington':'Wash','West Virginia':'W\\.? ?Va','Wisconsin':'Wis|Wisc','Wyoming':'Wyo',
 'District of Columbia':'D\\.? ?C','Ontario':'Ont','Quebec':'Que|P\\.? ?Q','Nova Scotia':'N\\.? ?S','New Brunswick':'N\\.? ?B','British Columbia':'B\\.? ?C','Prince Edward Island':'P\\.? ?E\\.? ?I','Manitoba':'Man','Saskatchewan':'Sask','Alberta':'Alta','Newfoundland and Labrador':'Nfld'}
def short_forms(state):
    """how an old card prints a state after a town's name ("Keene, N.H.", "Northampton, Mass.", "Washington, D.C."): the first two
    forms OLDABBR knows for it, written out with their stops; none for a state with no such form"""
    return [re.sub(r'\\\.\? \?','.',x)+'.' for x in (OLDABBR.get(state) or '').split('|')[:2] if x]
_CODE=[None]
def code_of(state):
    if _CODE[0] is None:
        from states import STATES
        _CODE[0]={st['name']:st['k'].upper() for st in STATES}
    return _CODE[0].get(state,'')
def state_named(text,state):
    """do a file's own words name this state: in full, by its postal letters after a comma, or by an old abbreviation after a comma"""
    if not state: return True
    t=re.sub(r'_',' ',str(text or ''))
    if re.search(r'(?i)(?<![a-z])'+re.escape(state)+r'(?![a-z])',t): return True
    c=code_of(state)
    if c and len(c)==2 and re.search(r',\s*'+c+r'(?![A-Za-z])',t): return True
    a=OLDABBR.get(state)
    return bool(a and re.search(r',\s*(?:'+a+r')(?:\.|(?![A-Za-z]))',t))
NOTAPHOTO=re.compile(r'(?i)\b(painting|painted by|poster|broadsheet|engraving|engraved|lithograph|woodcut|illustration|cartoon|sheet music|advertisement|letterhead|newspaper|watercolor|watercolour|minutes of|front page|oil on canvas)\b')
def by(artist):
    """the credit for an old photograph: the photographer's or publisher's name as Commons gives it, without the library's role words; "Unknown photographer" where the record says nobody knows"""
    t=pf.credit(artist); t=re.sub(r'(?i)\s*(--|,)\s*(photographer|publisher|creator|artist)s?\b.*$','',t).strip()
    m=re.fullmatch(r'(.{4,40}?)\1',t)
    if m: t=m.group(1).strip()
    def turn(x):      # "Irish, George S." as a library files it
        x=re.sub(r'\s*\([^()]*\)\s*$','',x.strip()); m=re.fullmatch(r"([A-Z][\w'-]+), ([A-Z][\w.'-]*(?: [A-Z][\w.'-]*)?)",x)
        return m.group(2)+' '+m.group(1) if m else x
    if ';' in t:      # several names, each filed that way, and the first often given twice ("Fausel, C. (Christian); Burleigh Litho; Fausel, C.")
        seen=[]; [seen.append(n) for n in (turn(x) for x in t.split(';')) if n and all(n.split()[-1]!=o.split()[-1] for o in seen)]; t='; '.join(seen)
    else: t=turn(t) if re.fullmatch(r"[A-Z][\w'-]+, [A-Z][\w.'-]*(?: [A-Z][\w.'-]*)?",t) else t
    return 'Unknown photographer' if re.fullmatch(r'(?i)(unknown|anonymous)( (artist|author|photographer))?','%s'%t) else t
def stem(title): return re.sub(r'(?i)\.(jpe?g|png|tiff?)$','',str(title or '')).strip().lower()
def own_name(s):
    """the place's own name without the words every such entry has, when that leaves a name worth asking for by itself"""
    t=re.sub(r'\s+',' ',DROP.sub(' ',re.split(r'[:,]',str(s.get('name') or ''))[0])).strip(' ,:-')
    t=re.sub(r'(?i)\b(commercial|residential|rural|village|district|historic|and its .*)$','',t).strip(' ,:-')
    return t if len(t)>=6 and ' ' in t else ''
NOTANAME=re.compile(r'(?i)(north|south|east|west|upper|lower|old|new|central|middle|uptown|midtown|downtown|main|first|second|third|village|town|city|hamlet|borough|township)')
def own_word(s):
    """a place's own name when it is ONE word and not its town's: a district (Georgetown, Pullman, Gastown) or a vanished hamlet in
    another town's ground (Dyea, Jayville). own_name() wants two words, so until December 23, 2026 such a place was asked for only
    by its town's name, and a photograph that named only the place ("Georgetown, D.C.") was turned away. '' for a direction or a
    plain word left over from a longer name ("West" of West Main Street), and for a name the town's own name holds."""
    t=re.sub(r'\s+',' ',DROP.sub(' ',re.split(r'[:,]',str(s.get('name') or ''))[0])).strip(' ,:-')
    t=re.sub(r'(?i)\b(commercial|residential|rural|village|district|historic|and its .*)$','',t).strip(' ,:-')
    if not t or ' ' in t or len(t)<4 or NOTANAME.fullmatch(t): return ''
    return '' if pf.fold(t) in pf.fold(town_of(s)).split() else t
def unfit(c,s,state):
    """'' when a candidate may be offered as an old view of town s, else why not. c: a photo_find candidate with 'date', the whole date record"""
    why=pf.usable(c)
    if why: return why
    if when(c.get('date')) is None: return 'its own record does not date it %d to %d'%(FIRST,LAST)
    text=' '.join(str(c.get(k) or '') for k in ('title','desc','cats'))
    if PORTRAIT.search(re.sub(r'[_\-.]',' ',text)): return 'its words call it a portrait'
    town=town_of(s); own=own_name(s) or own_word(s); t2=re.sub(r'_',' ',text)
    if not any(n and re.search(r'(?i)(?<![a-z])'+re.escape(n)+r'(?![a-z])',t2) for n in (town,own)): return 'its words do not name the town'
    if NOTAPHOTO.search(re.sub(r'[_\-.]',' ',str(c.get('title') or ''))): return 'its own name says it is not a photograph'
    if not state_named(text,state): return 'its words do not name the state'
    if re.search(r'Identifier: .{0,80}Title: ',str(c.get('desc') or '')): return 'a picture out of a scanned book or magazine, not a photograph of the town'
    return ''
DRAWN=re.compile(r'(?i)\b(perspective map|panoramic maps?|not drawn to scale|lithograph\w*|litho)\b')
def drawn(c):
    """does a candidate's own record say it is a drawing: the bird's-eye views towns had printed of themselves, which the Library of Congress files as panoramic maps"""
    return bool(DRAWN.search(' '.join(pf._plain(c.get(k),400) for k in ('title','desc','cats','artist'))))
def words_problem(c,words):
    """'' when the words chosen for a candidate may stand; else what they must say"""
    if drawn(c) and not re.match(r'(?i)drawn\b',str(words or '').strip()): return 'its record says it is a drawing, not a photograph: begin the words with "Drawn" ("Drawn bird\'s-eye view of the village")'
    return ''
def row_problem(v):
    """'' when an OLD row is one the Atlas may show or a well-formed "none"; else what is wrong with it (tools/check.py asks)"""
    if not isinstance(v,(list,tuple)) or not v: return 'is not a row'
    if v[0]=='':
        return '' if len(v)==3 and re.fullmatch(r'20\d\d-[01]\d-[0-3]\d',str(v[1])) and isinstance(v[2],str) and 0<len(v[2])<=160 else "is not ('', day, why none fits)"
    if not(len(v)==10 and all(isinstance(v[i],str) for i in (0,3,4,5,6,7,8,9)) and isinstance(v[1],int) and isinstance(v[2],int)): return 'is not (address, width, height, photographer, licence, file page, day, \'old\', when, words)'
    src=pf.SOURCES[0]
    if not re.match(src[1],v[0],re.I) or not re.match(src[2],v[5]): return 'an old view is a picture on Wikimedia Commons with its file page there, and nothing else'
    if not pf.FREE.match(v[4]): return "'%s' is not a free licence the Atlas shows"%v[4]
    if not v[3].strip() or len(v[3])>80 or chr(64) in v[3]: return 'the photographer must be a name (no address), 80 characters at most'
    if not re.fullmatch(r'20\d\d-[01]\d-[0-3]\d',v[6]): return 'the day chosen must be YYYY-MM-DD'
    if v[7]!='old': return 'how it was found must be "old"'
    if not WHEN.fullmatch(v[8]) or any(not FIRST<=int(y)<=LAST for y in re.findall(r'\d{4}',v[8])): return "its time must be one the tool writes ('1890', 'about 1905', '1900 to 1910', '1900s'), %d to %d"%(FIRST,LAST)
    if len(v[9])>90 or re.search(r'[\x00-\x1f<>]|https?:|www\.',v[9]): return 'the words about it are plain and 90 letters at most'
    return ''
def read_old(path): return pf._read3(path)[2]
def write_old(path,pid,row):
    """add or replace one place's old view in a pics file, keeping everything else in it"""
    P,M,O=pf._read3(path); O[pid]=tuple(row); pf._write(path,P,M,O)
def all_old(folder=None):
    """{place id: row}: every town's old view or "none"; of two for one place the later day stands"""
    out={}; day=lambda v: str(v[1] if not v[0] else v[6])
    for f in sorted(glob.glob(os.path.join(folder or HERE,'pics_*.py'))):
        for k,v in read_old(f).items():
            if k not in out or day(v)>=day(out[k]): out[k]=tuple(v)
    return out
def waiting(S,A): return [s for s in S if s.get('cat')=='town' and s['id'] not in A]

def asks(s):
    """what Commons is asked for one town, in order; gather() stops once it has a dozen candidates"""
    town=town_of(s); state=pf.state_of(s) or ''; own=own_name(s); code=code_of(state); q=[]; word=own_word(s)
    # a name of one word is asked for as a phrase with its state or its town ("Georgetown, D.C.", "Dyea, Alaska", "Pullman, Chicago"): alone, "Thomas" or "Liberty" finds everything
    if word: q.append(' OR '.join('"%s, %s"'%(word,x) for x in [state]+([code] if len(code)==2 else [])+short_forms(state)+[town] if x)+pf.NOBOOKS)
    if own and pf.fold(own)!=pf.fold(town): q.append('"%s" %s%s'%(own,state,pf.NOBOOKS))      # a district inside a city is asked for by its own name first ("Gaslamp Quarter", "Quality Hill"): the city's name finds the city
    # the town and state as one phrase: word by word, Antwerp in New York brought back Antwerp in Belgium. The state in full, by its
    # two letters, and as the stereograph and postcard publishers printed it ("Keene, N.H.", "Washington, D.C."): Commons reads
    # "N.H." as two words and "NH" as one, so the cards were recognised when met and never asked for (December 23, 2026)
    if state: q.append('"%s, %s"%s%s%s'%(town,state,' OR "%s, %s"'%(town,code) if len(code)==2 else '',''.join(' OR "%s, %s"'%(town,x) for x in short_forms(state)),pf.NOBOOKS))
    q+=['"%s" %s (1880 OR 1890 OR 1900 OR 1905 OR 1910 OR 1920 OR circa OR postcard OR stereograph OR panorama OR LCCN)%s'%(town,state,pf.NOBOOKS),
        'incategory:"History of %s, %s"%s'%(town,state,pf.NOBOOKS),'"%s" %s street%s'%(town,state,pf.NOBOOKS)]
    return list(dict.fromkeys(q))
PLAINWORDS=re.compile(r'(?i)\b(village|town|city|hamlet|borough|township|of|the)\b')
STREETS=re.compile(r'(?i)\b(districts?|squares?|streets?|streetscape|quarter|downtown|neighbou?rhood|row|block|avenue|plaza|village park|green|common|hill)\b')
def wider(s):
    """for a district, a square or a street inside a larger town: the line that says a view of that town counts too, and what its words must then say; '' for a place that is the town itself"""
    town=town_of(s); own=own_name(s)
    if not own or not town: return ''
    if not STREETS.search(str(s.get('name') or '')): return ''      # a homestead ruin or one hall is no part of a town's streets: the village's main street does not stand for it
    rest=re.sub(r'(?i)(?<![a-z])'+re.escape(town)+r'(?![a-z])',' ',own)
    if rest==own and pf.fold(town) in pf.fold(own): return ''
    rest=PLAINWORDS.sub(' ',rest) if rest!=own else rest
    if not re.search(r'[A-Za-z]{3}',rest): return ''
    return 'This is a part of %s. If nothing shows %s itself, a view of %s\'s main street or centre in those years counts: the words then name the street and the town ("Main Street, downtown %s"), so nobody takes it for the district.'%(town,own,town,town)
def gather(s):
    """candidates for one town, best first: files found under the town's name with words that steer towards old photographs, and files in a Commons category about its past"""
    town=town_of(s); state=pf.state_of(s) or ''; C={}
    if not town: return []
    own=own_name(s) or own_word(s)
    for q in asks(s):
        for pg in pf._pages(dict(action='query',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=50,**pf.PROPS)):
            if stem(pg.get('title')) in C and not (str(pg.get('title')).lower().endswith(('.jpg','.jpeg')) and not C[stem(pg.get('title'))]['title'].lower().endswith(('.jpg','.jpeg'))): continue      # the same picture kept as .jpg, .png and .tif is one candidate, the .jpg for choice
            ii=(pg.get('imageinfo') or [None])[0]
            if not ii: continue
            m=ii.get('extmetadata') or {}
            c=dict(title=pg['title'],mime=ii.get('mime'),width=ii.get('width'),height=ii.get('height'),lic=pf._plain((m.get('LicenseShortName') or {}).get('value'),40),artist=(m.get('Artist') or {}).get('value'),
                   desc=pf._plain((m.get('ImageDescription') or {}).get('value'),200),date=pf._plain((m.get('DateTimeOriginal') or {}).get('value'),300),src=ii.get('thumburl'),tw=ii.get('thumbwidth'),th=ii.get('thumbheight'),page=ii.get('descriptionurl'),
                   cats=' ; '.join(str(x.get('title') or '')[9:] for x in (pg.get('categories') or []))[:400])
            if c['src'] and c['page'] and not unfit(c,s,state): c['when']=when(c['date']); C[stem(c['title'])]=c
        if len(C)>=12: break
    street=re.compile(r'(?i)\b(street|main st|avenue|view|panorama|bird.?s.?eye|looking|square|downtown|business|block|general view|town)\b')
    mine=lambda c: bool(own) and bool(re.search(r'(?i)(?<![a-z])'+re.escape(own)+r'(?![a-z])',re.sub(r'_',' ',c['title']+' '+c['desc']+' '+c['cats'])))
    return sorted(C.values(),key=lambda c:(0 if mine(c) else 1,0 if street.search(c['title']+' '+c['desc']) else 1,c['title']))[:12]      # files that name the place itself first
def look(s):
    import io,requests
    from PIL import Image,ImageDraw
    C=gather(s); os.makedirs('research',exist_ok=True); json.dump(C,open('research/oldview_%s.json'%s['id'],'w',encoding='utf-8'))
    print('\n== %s  |  %s, %s  |  %s'%(s['id'],s['name'],s.get('town',''),s.get('years','')),flush=True); print('   '+pf._plain(s.get('story') or s.get('hook') or '',300))
    if wider(s): print('   '+wider(s))
    if not C: print('   No old photograph of this town was found on Commons under its name. If that is so:  python3 tools/oldview.py set %s none "Looked: nothing old on Commons under its name"'%s['id']); return 0
    tiles=[]
    for n,c in enumerate(C,1):
        im=None
        for k in range(3):          # a refused preview is tried again; a grey tile hides a candidate from whoever chooses
            try: r=pf._sess().get(pf.thumb330(c['src']),headers=pf.UA,timeout=60); r.raise_for_status(); im=Image.open(io.BytesIO(r.content)).convert('RGB'); break
            except Exception as e:
                ra=getattr(getattr(e,'response',None),'headers',{}).get('Retry-After') if getattr(e,'response',None) is not None else None
                time.sleep(min(60,int(ra)) if str(ra or '').isdigit() else 8*(k+1))
        if im is None: im=Image.new('RGB',(330,220),(90,90,90)); c['grey']=True
        im.thumbnail((330,250)); t=Image.new('RGB',(340,286),(255,255,255)); t.paste(im,((340-im.width)//2,30+(250-im.height)//2)); ImageDraw.Draw(t).text((6,4),pf._say('%d   %s%s'%(n,c['when'],'   PREVIEW REFUSED' if c.get('grey') else '')),fill=(0,0,0)); tiles.append(t)      # the words go through tools/sheettext.py: a letter the sheet's letters lack never stops the sheet
        print('  %2d  %s%s  |  %s  |  %s  |  %s, %s'%(n,c['when'],'  A DRAWING' if drawn(c) else '',c['title'][5:95],c['desc'][:120] or '(no description)',by(c['artist']),c['lic']),flush=True); time.sleep(1.2)
    cols=4; rows=(len(tiles)+cols-1)//cols; sheet=Image.new('RGB',(cols*340,rows*286),(255,255,255))
    for i,t in enumerate(tiles): sheet.paste(t,((i%cols)*340,(i//cols)*286))
    out='research/oldview_%s.jpg'%s['id']; sheet.save(out,quality=82)
    print('   LOOK at %s, then:  python3 tools/oldview.py set %s <n> "<what it shows>"   or   set %s none "<why>"'%(out,s['id'],s['id'])); return len(C)
def main(a):
    S=pf._sites(); BY={s['id']:s for s in S}; A=all_old(); wait=waiting(S,A); today=datetime.date.today().isoformat()
    if not a:
        print('%d towns on the map; %d have an old view, %d were looked at and have none, %d wait.'%(sum(1 for s in S if s.get('cat')=='town'),sum(1 for v in A.values() if v[0]),sum(1 for v in A.values() if not v[0]),len(wait))); return
    if a[0]=='next':
        n=int(a[1]) if len(a)>1 and a[1].isdigit() else 8; random.shuffle(wait)
        for s in wait[:n]: print('%s  |  %s, %s  |  %s'%(s['id'],s['name'],s.get('town',''),s.get('st','')))
        print('Then:  python3 tools/oldview.py look <id> <id> ...   (a few at a time: Commons allows about ten questions a minute)'); return
    if a[0]=='look':
        for i in a[1:]:
            if i not in BY or BY[i].get('cat')!='town': print('\n== %s: not a town on the map (old views are for the green town dots)'%i); continue
            look(BY[i])
        print('\n'+pf.time_note()); print(pf.login_note()); return      # the last line says which allowance at Wikimedia the run had: its own (logged in) or the one its network address shares
    if a[0]=='set':
        if len(a)<3 or a[1] not in BY: sys.exit('set <place id> <n> ["<what it shows>"]   or   set <place id> none "<why>"')
        f=pf._myfile()
        if a[2]=='none':
            why=(a[3] if len(a)>3 else '').strip()
            if len(why)<8: sys.exit('Say why in a few words: what the candidates showed instead.')
            write_old(f,a[1],('',today,why[:160])); print('Recorded: no old view for %s.'%a[1]); return
        cf='research/oldview_%s.json'%a[1]
        if not os.path.exists(cf): sys.exit('Run  python3 tools/oldview.py look %s  first, and look at its sheet.'%a[1])
        C=json.load(open(cf,encoding='utf-8'))
        if not a[2].isdigit() or not 1<=int(a[2])<=len(C): sys.exit('Candidate numbers for %s run from 1 to %d.'%(a[1],len(C)))
        c=C[int(a[2])-1]; row=(c['src'].split('?')[0],c['tw'] or 0,c['th'] or 0,by(c['artist']),c['lic'],c['page'],today,'old',when(c['date']) or '',re.sub(r'\s+',' ',a[3] if len(a)>3 else '').strip())
        if c.get('grey'): sys.exit('That candidate\'s preview was refused, so nobody has seen it: run look again in a few minutes.')
        why=unfit(c,BY[a[1]],pf.state_of(BY[a[1]]) or '') or words_problem(c,row[9]) or row_problem(row)
        if why: sys.exit('Not recorded: '+why)
        write_old(f,a[1],row); print('Recorded for %s: %s, %s, by %s (%s). It is in %s.'%(a[1],row[8],c['title'][5:],row[3],row[4],os.path.relpath(f,W))); return
    sys.exit(__doc__)
if __name__=='__main__': main(sys.argv[1:])
