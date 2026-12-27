#!/usr/bin/env python3
"""Find something to read about a National Register listing, by every road in turn, and say exactly what was found.
   python3 tools/form.py 85000942                       by its reference number (tools/gaps.py prints them)
   python3 tools/form.py 85000942 85001344 78001651     several at once
   python3 tools/form.py 85000942 mo "Temple Block"     the number and what it should be: says so, and stops, when the number is another place's
   python3 tools/form.py mo "Temple Block"              by state and part of the name
   python3 tools/form.py --ladder <address>             what to try when a page will not open
Asked by number alone, it first looks the number up in the Register lists this workspace holds (cache/nrhp): a record page that is
another listing's (11000237 gave Port Chicago's title over a streetcar in Colorado) is then caught and not used.
It never gives up at the first dead address. For each listing it tries, in this order:
  1. THE PARK SERVICE'S RECORD (npgallery.nps.gov/AssetDetail/NRIS/<number>). It is nearly always there, and it is a source: the
     name, the street address, the architect or builder, the style, the significant years and the day of listing. A place
     can be written up from this and a look at the building, when the form itself cannot be read.
  2. THE PARK SERVICE'S FORM. Many are only a one-page placeholder ("has not yet been digitized"); the tool says so.
  3. THE STATE'S OWN COPY, at its present address. Missouri moved every form in 2025: the old addresses that web searches
     and Wikipedia still give (mostateparks.com/sites/mostateparks/files/..., dnr.mo.gov/shpo/nps-nr/...) answer 404, but
     the state's index (mostateparks.com/page/missouri-national-register-listings) links each form at its new one, with the
     address and the day of listing beside it. A scanned form is read by OCR where this machine has tesseract.
     New York: the state's own files hold the nominations of recent years, named after the listing, its town and its county
     (parks.ny.gov; the old addresses redirect). Older New York forms are only in the state's CRIS, a web application no
     tool here reads, and the national archive's copies answer 403.
     Texas: the Texas Historical Commission's Atlas keeps each form by the Register's number (atlas.thc.texas.gov/NR/pdfs/<number>/
     <number>.pdf). Where the shell is not let through to it, the tool hands the address over for the web fetch tool.
  4. LIVING PLACES (livingplaces.com), for any state: it prints the text of many nominations, historic districts above all,
     "adapted from a copy of the original National Register nomination document". Cite it as that, not as the form.
  5. WHAT ELSE TO TRY, when none of that gives a description: the ladder below.
The text of a form is kept in research/forms/<number>.txt; search that file, do not print it whole.
Two cautions. A listing is not proof that the building stands: many have been pulled down, and neither the record nor an
old form says so. Look at the pin on the aerial (tools/pincheck.py) and search the news for the name with "demolished".
And a listing that turns out gone, or to have nothing readable, is recorded so no session looks it up again:
   python3 tools/choose.py --skip <clone> <state> <number> gone|nosource|notwanted|onatlas "<why, or the Atlas id>"
The web fetch tool will not open web.archive.org, so an archived copy is not a road: do not spend time on it."""
import sys,os,re,json,html,subprocess,unicodedata,time
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE)
UA={'User-Agent':'lost-hidden-atlas-research/1.0'}
LABELS=['Title','National Register Information System ID','Applicable Criteria','Architectural Styles','Architects','Areas Of Significance','Periods Of Significance','Significant Years','Significant Names','Cultural Affiliations','Resource Type','Keywords','Note','Related Collections','Resource Format','File Size (bytes)','Date Published','Parks','Locations','Rating','Categories','Asset ID','Related Portals']

def _text(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h or ''))).strip()

def parse_record(h):
    """the labelled lines of the Park Service's record page, and the ids of the files it offers"""
    t=_text(h); out={}; pos=[]
    for l in LABELS:
        m=re.search(re.escape(l)+r'\s*:',t)
        if m: pos.append((m.start(),m.end(),l))
    pos.sort()
    for i,(a,b,l) in enumerate(pos):
        v=t[b:(pos[i+1][0] if i+1<len(pos) else b+300)].strip()
        if v and l not in out: out[l]=v[:400]
    out['assets']=list(dict.fromkeys(re.findall(r'GetAsset/([0-9a-f]{8}-[0-9a-f-]{27})',h or '')))
    return out

def restricted(rec):
    """does the record say "Address Restricted"? The Park Service keeps back the forms of such listings (archaeological sites,
    caves, rock art: places whose position it does not give out), and no state hands them out either. Five of them each sent a
    session round every address for a form on December 23, 2026 (Lovelock Cave, Council Rocks, Burro Schmidt's Tunnel ...)."""
    return bool(re.search(r'address\s+restricted',' '.join(str((rec or {}).get(k) or '') for k in ('Locations','Note')),re.I))
def placeholder(t):
    """the one-page stand-in for a form that was never scanned, or nothing at all"""
    t=(t or '').strip(); return len(t)<400 or ('not yet been digitized' in t and len(t)<1500)

# The Park Service hands out one and the same PDF for every form it has not scanned: 22,151 bytes. Where the reader made any text of it the
# text passed for the form (09000648, 05001090, 83000974; December 27, 2026), so the file is known by its size before it is read at all.
STAND_IN_BYTES=22151
def stand_in(content):
    """is this the Park Service's stand-in file for a form it has not scanned? It is known by its size."""
    return len(content or b'')==STAND_IN_BYTES
def removal(t):
    """does the file begin with the listing's removal from the Register? Then the place was struck from it, nearly always because it is gone:
    79001191, a log barn at Linwood, Minnesota, was razed between 1995 and 1999 and struck in 2016, and its file opens with the request."""
    head=re.sub(r'\s+',' ',(t or '')[:4000])
    return bool(re.search(r'request for removal|removal from the national register|removed from the national register|notice of removal|removal documentation|\bde-?listed\b',head,re.I))

# ---- which Park Service file is the nomination, and where else it can be had (from a research pass of December 22, 2026) ----
def is_form(t):
    """does this text read as a nomination, not the sheet of photographs that is filed beside it? A record page often lists both; the
    photographs' captions were being reported as "the form, read" (many Vermont forms of the 1970s, and listings in a dozen states)."""
    t=t or ''
    if placeholder(t) or len(t)<1500: return False
    # the headed parts every nomination has and no sheet of captions does. Three of them settle it, however long the list of its
    # photographs: 96000525 (Renick Farm, West Virginia) has twenty-five form words and seventy photograph words, and was kept as
    # "photographs, captions only" until December 22, 2026
    parts=sum(1 for p in (r'statement of significance',r'(narrative|physical) description|description of (the )?present',r'bibliograph',r'verbal boundary|boundary (description|justification)',
                          r'geographical data',r'form prepared by',r'areas? of significance') if re.search(p,t,re.I))
    if parts>=3: return True
    # a sheet of captions headed "Description (1 of 11): Front view; photographer facing northeast" says Description once a picture, and
    # was kept as the nomination, so the nomination filed after it was never opened (84001159 and six more, December 26, 2026): such a
    # heading is a photograph word, not a form word
    heads=len(re.findall(r'(?i)\bdescription\s*\(\s*\d+\s+of\s+\d+\s*\)',t)); t=re.sub(r'(?i)\bdescription\s*\(\s*\d+\s+of\s+\d+\s*\)',' ',t)
    form=len(re.findall(r'(?i)statement of significance|\bdescription\b|\bsignifican(t|ce)\b|nomination form|inventory|national register of historic places',t))
    photos=heads+len(re.findall(r'(?i)\bphoto(graph)?s?\b|\bphoto-?\s?grapher\b|\bcamera facing\b|\bnegative\b',t))
    # the one-page survey form of a thematic nomination (the Georgia courthouses of 1980: "THEMATIC NATIONAL REGISTER NOMINATION ...
    # ARCHITECTURAL SURVEY FORM", then Name of Structure, Location, Date of Construction, Architect, Description, Style, Condition) is
    # the whole of what was filed for its building, and was called "captions only" for being short (80001268, 80001113)
    if photos<=3 and re.search(r'(?i)\b(thematic|multiple\s+(property|resource))\b[^.]{0,80}\bnomination\b|\bsurvey\s+form\b',t[:700]):
        if sum(1 for p in (r'name of (structure|property|building)',r'\blocation\s*:',r'date of construction',r'\barchitect',r'\bdescription\s*:',r'\bstyle\s*:',r'\bcondition\s*:') if re.search(p,t,re.I))>=4: return True
    return form>=3 and photos<=form*2
def best_file(files):
    """of the files fetched, [(address, text, how it was read)], the one to keep: (address, text, how, is it the nomination), or None.
    The first that reads as a nomination; failing that the longest that is not the stand-in page, marked as not the nomination."""
    real=[f for f in files if not placeholder(f[1])]
    for u,x,how in real:
        if is_form(x): return (u,x,how,True)
    if not real: return None
    u,x,how=max(real,key=lambda f:len(f[1])); return (u,x,how,False)
def other_addresses(ref):
    """four more Park Service addresses for a listing's form. When the files the record lists answer 504 or hold only the stand-in page, one of
    these often opens. Ask them one at a time: several calls at once are what bring the 504s on."""
    return ['https://npgallery.nps.gov/GetAsset/NRHP/%s_text'%ref,'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/%s.pdf'%ref,
            'https://npgallery.nps.gov/GetAsset/NHLS/%s_text'%ref,'https://npgallery.nps.gov/pdfhost/docs/NHLS/Text/%s.pdf'%ref]
# a file found to be better than the ones the record page lists: tried first
KNOWN_FILE={'98000251':'e466484d-b699-4bb3-8ee1-4d63ce3a6fac','13000805':'8b2ca439-f6fd-459a-b32a-06986dcbb04c'}
def known_files(ref): return ['https://npgallery.nps.gov/GetAsset/'+KNOWN_FILE[ref]] if ref in KNOWN_FILE else []
# numbers for which the Park Service hands back the text of ANOTHER place (seen December 22, 2026): what comes back must be read against the name
WRONG_TEXT={'68000035':'the text copy filed under this number is of Slabsides, not Riverby','72001173':'','78001882':'','07001440':'','11000940':'',
            '71000078':'','74000917':'','75000286':'','80001682':'','79000358':'','79000009':'this number opens a church in Milwaukee',
            '11000237':'the record page under this number gives the title of Port Chicago Naval Magazine National Memorial (California) over a place, an architect ("Woeber Car Company") and years that are another listing\'s, at Lakewood, Colorado: nothing on it but the title is Port Chicago\'s (seen December 26, 2026)'}      # the second row from a later pass the same day: the RECORD itself is another listing's
def _listed(ref):
    """(state key, the row) for this number in the Register lists this workspace holds (cache/nrhp/<state>.json, the lists tools/gaps.py
    counts from), or None. It is the one thing a number asked for by itself can be held against: 11000237 opened with Port Chicago's
    title over a streetcar at Lakewood, Colorado, and nothing said the page was not the listing asked for."""
    import glob
    for f in sorted(glob.glob(os.path.join('cache','nrhp','*.json'))):
        try: rows=json.load(open(f,encoding='utf-8'))
        except Exception: continue
        for r in rows if isinstance(rows,list) else []:
            if isinstance(r,dict) and str(r.get('ref') or '')==str(ref) and r.get('n'): return os.path.basename(f)[:-5],r
    return None
def listed(ref):
    """(state key, name) the Register's own list gives for this number, or None"""
    L=_listed(ref); return (L[0],L[1]['n']) if L else None
def _state_name(st):
    try:
        sys.path.insert(0,HERE); from states import STATES
        return next((s['name'] for s in STATES if s['k']==st),st.upper())
    except Exception: return st.upper()
def wrong_text(ref):
    if ref not in WRONG_TEXT: return None
    return WRONG_TEXT[ref] or 'the Park Service has handed back the text of another place for this number'

ABBR={'co':'company','bldg':'building','bros':'brothers','st':'saint','ste':'sainte','mt':'mount','ft':'fort','rr':'railroad','ry':'railway','no':'number','ave':'avenue','hd':'historic district','apts':'apartments'}
def _words(name):
    s=unicodedata.normalize('NFKD',name or '').encode('ascii','ignore').decode().lower().replace("'",'')
    return frozenset(x for w in re.findall(r'[a-z0-9]+',s) for x in ABBR.get(w,w).split() if x not in ('the','and','of','a'))

def parse_mo_index(h):
    """Missouri's county pages: [{'name','slug','rest'}], rest being the address, town and day of listing"""
    out=[]
    for m in re.finditer(r'<a[^>]*href="(?:https://mostateparks\.com)?/media/pdf/([^"#?]+)"[^>]*>(.*?)</a>(.*?)(?=</p>|<br|<a |$)',h or '',re.S):
        n=_text(m.group(2))
        if n: out.append({'slug':m.group(1),'name':n,'rest':_text(m.group(3)).lstrip(', ')})
    return out

def find_in_index(ix,name):
    """the one listing of that name: the same words in any order ("Bixby, Walter E., House"), abbreviations spelled out.
    Failing that, the one listing that shares at least four fifths of its words; two that do, and it finds neither."""
    w=_words(name)
    if not w: return None
    same=[r for r in ix if _words(r['name'])==w]
    if same: return same[0]
    near=[r for r in ix if len(w)>=3 and len(w&_words(r['name']))/float(len(w|_words(r['name'])))>=0.8]
    return near[0] if len(near)==1 else None

def with_labels(sents, keep):
    """A page's lines, with a short label that matches joined to the value on the line under it ("Architect / Designer", then the name).
    The Canadian Register's pages are laid out so, and a filter that kept only matching lines showed the labels without the names."""
    label=lambda x: len(x)<45 and len(x.split())<=5 and not re.search(r'[.!?;:,]$',x)
    out=[]; i=0
    while i<len(sents):
        s_=sents[i]
        if keep(s_) and label(s_) and i+1<len(sents) and len(sents[i+1])<=160 and not (keep(sents[i+1]) and label(sents[i+1])):
            out.append(s_+': '+sents[i+1]); i+=2
        else: out.append(s_); i+=1
    return out

# generic words that two listings share without being the same place
_COMMON=frozenset('house home building church hall school historic district site farm mill bridge station hotel block store library courthouse post office old new first st saint street avenue road county city town company co inc'.split())
def wrong_state(st, loc):
    """True when the record's own line of where the listing is names another state than the one asked for"""
    m=re.search(r'State:\s*([A-Za-z .]+?)\s+County',loc or '')
    if not (st and m): return False
    try:
        from states import STATES
        want=next((x['name'] for x in STATES if x['k']==st.lower()),None)
    except Exception: want=None
    return bool(want) and m.group(1).strip().lower()!=want.lower()
def wrong_name(asked, title):
    """True when the name asked for and the record's title share no telling word"""
    a=_words(asked)-_COMMON; b=_words(title)-_COMMON
    return bool(a) and bool(b) and not (a&b)

def where(loc):
    """(county, town) from the record's line of where a listing is: "State: New York County: Albany County Albany ; 195 Washington Ave." """
    m=re.search(r'County:\s*(.+?\s(?:County|Parish|Borough|Census Area|Municipality))\s+([^;]+?)\s*;',loc or '')
    return (m.group(1).strip(),m.group(2).strip()) if m else (None,None)

def ny_names(name,town,county):
    """the file names New York gives a nomination: the listing, the town and the county run together, then "Co.pdf" """
    sq=lambda t: re.sub(r'[^A-Za-z0-9]','',(t or '').replace('&',' and '))
    c=re.sub(r'\s+County$','',county or ''); out=[]
    for n in (name,re.sub(r'\bHistoric District\b','HD',name or ''),re.sub(r'^(The)\s+','',name or '')):
        f=sq(n)+sq(town)+sq(c)+'Co.pdf'
        if f not in out: out.append(f)
    return out

def lp_urls(st,name,county,town):
    """where Living Places would keep a listing: state, county, town (as a City, Town, Village ...) and the name, underscores for spaces"""
    if not (st and name and county and town): return []
    u=lambda t: re.sub(r'\s+','_',re.sub(r"[^A-Za-z0-9 \-]",'',(t or '').replace('&','and')).strip())
    return ['https://www.livingplaces.com/%s/%s/%s%s/%s.html'%(st.upper(),u(county),u(town),k,u(name)) for k in ('_City','_Town','_Village','_Borough','_Township','')]

def lp_text(h,name):
    """the nomination text on a Living Places page, from the line that says where it was adapted from; None when the page is not that"""
    t=_text(re.sub(r'<script.*?</script>|<style.*?</style>','',h or '',flags=re.S))
    i=t.find('adapted from a copy of the original National Register'); j=t.rfind('Text, below',0,i) if i>=0 else -1
    if i<0 or not (_words(name) <= _words(t[:max(i,0)])): return None
    body=t[(j if j>=0 else i):]; k=body.find('HOME | NEW',200)
    body=body[:k] if k>0 else body
    return body.strip() if len(body)>=400 else None

# sites the shell here has never been able to connect to; the web fetch tool reads them (the asylum pass, November 28, 2026; Alice, December 5, 2026)
SHUT=('theclio.com','sah-archipedia.org','hoxsie.org','evangelist.org','landmarkconsulting.net','museum.dmna.ny.gov','ohio.edu','in.gov')

def pdf_in_viewer(h):
    m=re.search(r'file=(https%3A%2F%2F[^"&]+\.pdf)',h or '') or re.search(r'(https://mostateparks\.com/sites/g/files/[^"\s]+\.pdf)',h or '')
    if not m: return None
    import urllib.parse; return urllib.parse.unquote(m.group(1))

def moved(u):
    """an address of Missouri's that died when the state moved its forms"""
    return bool(re.search(r'mostateparks\.com/sites/mostateparks/files/|dnr\.mo\.gov/shpo/',u or ''))

def unreachable(why):
    """the shell could not connect to the site at all (the network here lets few sites through), as against a page that answered 404 or 403"""
    return bool(re.search(r'ProxyError|Tunnel connection failed|Name or service not known|NameResolution|Temporary failure in name resolution|Max retries exceeded|Connection refused|ConnectionError|Connection reset|Network is unreachable|timed out|SSLError',str(why or ''),re.I))
def ladder(u,why=''):
    """what to try when a page will not open, in order. Never the Internet Archive through the web fetch tool: it is refused."""
    # First, always: an unattended run and the web fetch tool. The tool asks the owner to approve an address it has not seen, on his
    # phone, and the advice below used to say "try it once": thirty places a run, every hour, and seven requests in a row reached
    # him on December 11, 2026. A scheduled run cannot know beforehand that it will ask, so it does not call it at all.
    L=['A SCHEDULED RUN WITH NOBODY THERE does not call the web fetch tool at all: each call for an address it has not seen sends the owner a request to approve it, and nobody answers. Try the next source with page.py or form.py; if none is left, record the place as "later" with the page and what it answered, and go on. The lines below that name the web fetch tool are for a session with a person present.']
    if unreachable(why):
        host=re.sub(r'^https?://([^/]+).*$',r'\1',u or '')
        L.append('The web fetch tool, first, with this same address: the shell here could not connect to %s at all, which says nothing about the page. The web fetch tool takes another road and reads most such sites (it did for ohio.edu, sah-archipedia.org, in.gov and others on November 28, 2026). Do not retry page.py for this site in this session.'%host)
    if re.search(r'npgallery\.nps\.gov|mostateparks\.com|dnr\.mo\.gov|nps-nr|national.register|/NRHP/',u or '',re.I) or moved(u):
        L.append('python3 tools/form.py <the listing\'s reference number>   (or: form.py <state> "<part of the name>"): the Park Service\'s record, its form, and the state\'s copy at its present address')
    L+=['The site\'s own search or front page: a 404 often means the page moved, not that it is gone. Fetch the front page with page.py --all and look for the section.',
        'A web search for the page\'s title in quotes: results often quote the page, or link a plain copy that page.py reads.',
        'Other sources for the same building: Clio (theclio.com, tours and entries), SAH Archipedia (sah-archipedia.org), the county historical society\'s tour page, the town\'s walking-tour PDF, nps.gov/places/<name>.htm, a Wikipedia category page for the county\'s buildings. Clio (theclio.com) and SAH Archipedia (sah-archipedia.org) are two of the sites the shell here cannot connect to (%s): read them with the web fetch tool, not page.py.'%', '.join(SHUT),
        'With a person present: the web fetch tool for a live page that refuses page.py (403). It will NOT open web.archive.org. Never in a scheduled run (the first line).',
        'If nothing gives a description: the Park Service\'s record alone (name, address, architect, years) plus a look at the building on the aerial is enough for a short entry. If even that fails, record it:  python3 tools/choose.py --skip <clone> <state> <number> nosource "<what you tried>"']
    return L

# ---------------------------------------------------------------- the network half
_pause=time.sleep
def _get(u,timeout=90):
    import requests
    for k in range(2):
        try: return requests.get(u,headers=UA,timeout=timeout)
        except Exception as e: err=e
    class R: status_code=0; content=b''; text=''
    R.err=str(err)[:80]; return R

def _pdf_text(b,path):
    """the text layer of a PDF; where there is none and this machine has tesseract, the first 14 pages by OCR"""
    open(path,'wb').write(b); t=''
    try: t=subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True,timeout=180).stdout
    except Exception:
        try:
            import pypdf; t='\n'.join((p.extract_text() or '') for p in pypdf.PdfReader(path).pages)
        except Exception: t=''
    if len(t.strip())>=400: return t,'text layer'
    import shutil
    if not (shutil.which('tesseract') and shutil.which('pdftoppm')): return t,'a scan with no text layer (no OCR on this machine)'
    d=path+'.pp'; os.makedirs(d,exist_ok=True); out=[]
    try:
        subprocess.run(['pdftoppm','-r','150','-gray','-l','14','-png',path,os.path.join(d,'p')],timeout=300)
        for f in sorted(os.listdir(d)): out.append(subprocess.run(['tesseract',os.path.join(d,f),'-','--psm','4'],capture_output=True,text=True,timeout=120).stdout)
    except Exception: pass
    return '\n'.join(out),'read by OCR from a scan (first 14 pages; expect misread letters, check every date against the record)'

MO_PAGES=['page/national-register-listings/Adair-Franklin','basic-page/national-register-listings/Gasconade-Jackson','page/national-register-listings/Jasper-StFrancois','basic-page/national-register-listings/SteGenevieve-Wright','page/national-register-listings/STLCity-STLCounty']
def shut(r):
    """was this machine refused, not merely kept waiting? A session's network lets few sites through and answers the rest with
    a 403 (or refuses the tunnel); that says nothing about the page, and asking again in a few minutes changes nothing"""
    e=str(getattr(r,'err','') or '')
    return getattr(r,'status_code',0) in (401,403,407) or 'Tunnel connection failed' in e or 'ProxyError' in e
def mo_index():
    f=os.path.join(W,'cache','forms','mo_index.json')
    if os.path.exists(f): return json.load(open(f,encoding='utf-8'))
    ix=[]; top=_get('https://mostateparks.com/page/missouri-national-register-listings'); mo_index.shut=shut(top)
    pages=list(dict.fromkeys(re.findall(r'href="/((?:basic-)?page/national-register-listings/[^"#]+)"',top.text or ''))) or MO_PAGES
    for p in pages:
        r=_get('https://mostateparks.com/'+p)
        if r.status_code==200: ix+=parse_mo_index(r.text)
    if len(ix)>500: import steady; os.makedirs(os.path.dirname(f),exist_ok=True); steady.dump(ix,f)      # whole or not at all: helpers side by side read this cache
    return ix

def ny_copy(name,loc,ref,out):
    """New York's own file for a nomination of recent years: (text, how, address) or (None, why, None)"""
    county,town=where(loc)
    if not county: return None,'New York: the record does not say the town and county, so the state\'s file name cannot be made; search parks.ny.gov for the listing\'s name',None
    for f in ny_names(name,town,county):
        u='https://www.parks.ny.gov/documents/shpo/national-register/'+f; r=_get(u,timeout=240)
        if r.status_code==200 and r.content[:5]==b'%PDF-':
            t,how=_pdf_text(r.content,os.path.join(out,ref+'_state.pdf')); return t,how+'; New York\'s own file',getattr(r,'url',u)
    return None,'New York keeps a file only for nominations of recent years, and none is named for this one (tried %s). Older New York forms are in the state\'s CRIS (cris.parks.ny.gov), which no tool here reads, and the national archive\'s copies answer 403'%ny_names(name,town,county)[0],None

def living_places(st,name,loc,ref):
    """the nomination's text as Living Places prints it: (text, address) or (None, why)"""
    county,town=where(loc); U=lp_urls(st,name,county,town)
    if not U: return None,'not tried (the record does not say the county and town)'
    for u in U:
        r=_get(u,timeout=60)
        if r.status_code==200:
            t=lp_text(r.text,name)
            if t: return t,u
    return None,'it has no page for this listing under %s (it covers historic districts far more than single buildings)'%U[0].rsplit('/',1)[0]

# ---- Illinois (December 23, 2026). The Park Service has scanned few Illinois forms; the state keeps its own, and lists them in the
# map service behind its historic-resources viewer ("Enter HARGIS" at dnrhistoric.illinois.gov/preserve/hargis.html): layer 0 is
# the properties (the state's own number REFNUM, the name, the Register's number NRCertNo where it was typed in, which is for two
# in three), layer 1 an index of files by the state's number. The service's name carries a version and the state plans a new map
# for 2027: when it moves, the new address is in that viewer's settings, and goes in IL here (or in ATLAS_IL_URL for one run).
IL=os.environ.get('ATLAS_IL_URL') or 'https://services.arcgis.com/b9DHj1BjfdLLFv11/arcgis/rest/services/Properties_EDIT_v13_NR-View/FeatureServer'
def il_pick(rows,ref,name):
    """Illinois's row for a listing: the one that carries the Register's number; failing that, among the rows with no number, the
    one of that name (the same words, or four fifths of them: a shared surname is not enough)"""
    for r in rows:
        if str(r.get('NRCertNo') or '').strip()==str(ref): return r
    e=find_in_index([{'name':str(r.get('SignificantName') or ''),'row':r} for r in rows if not str(r.get('NRCertNo') or '').strip()],name or '')
    return e['row'] if e else None
def il_file(u):
    """the address of a file in Illinois's own store, taken out of the viewer the state wraps some in; None for anything else, which is not fetched"""
    u=str(u or '').strip()
    if 'docs.google.com/viewer?url=' in u: u=u.split('viewer?url=',1)[1]
    return u if re.fullmatch(r'https://idnr\.maps\.arcgis\.com/sharing/rest/content/items/[0-9a-f]{32}/data',u) else None
def _il_q(layer,where,fields):
    import urllib.parse
    r=_get(IL+'/%d/query?'%layer+urllib.parse.urlencode({'where':where,'outFields':fields,'returnGeometry':'false','f':'json'}))
    try: j=json.loads(r.text or '')
    except Exception: j=None
    return r,([f.get('attributes') or {} for f in j['features']] if isinstance(j,dict) and isinstance(j.get('features'),list) else None)
def il_copy(name,ref,out):
    """Illinois's own file for a listing: (text, how, address) or (None, why, None)"""
    F='REFNUM,SignificantName,NRCertNo,RESTRICTED'
    r,rows=_il_q(0,"NRCertNo LIKE '%s%%'"%re.sub(r'\D','',str(ref)),F)
    if rows is None:
        if shut(r): return None,'this machine is not let through to Illinois\'s map service (services.arcgis.com refused it; that is the session\'s network, not the form, and trying again will not help). With a person present, open "Enter HARGIS" at https://dnrhistoric.illinois.gov/preserve/hargis.html and find the property there',None
        return None,'Illinois\'s map service did not answer as expected (HTTP %s). If it has moved (the state plans a new map for 2027), its new address is behind "Enter HARGIS" at https://dnrhistoric.illinois.gov/preserve/hargis.html and goes in IL in tools/form.py'%r.status_code,None
    if not il_pick(rows,ref,name):      # the state left the Register's number blank for a third of its listings: ask by the name's longest telling word
        w=sorted((x for x in re.findall(r'[A-Za-z]{3,}',name or '') if x.lower() not in _COMMON),key=len,reverse=True)
        if w: rows=rows+(_il_q(0,"upper(SignificantName) LIKE '%%%s%%'"%w[0].upper(),F)[1] or [])
    row=il_pick(rows,ref,name)
    if not row: return None,'Illinois\'s own list of Register properties does not have it by number or by name (the list is behind "Enter HARGIS" at https://dnrhistoric.illinois.gov/preserve/hargis.html)',None
    num=str(row.get('REFNUM') or '').strip()
    if str(row.get('RESTRICTED') or '0').strip() not in ('0',''): return None,'Illinois marks this property restricted (its number there is %s): its form is not given out'%num,None
    urls=[u for u in (il_file(f.get('url')) for f in (_il_q(1,"refnum='%s'"%re.sub(r'[^0-9A-Za-z]','',num),'refnum,url')[1] or [])) if u][:4]
    if not urls: return None,'Illinois lists it (its number there is %s) but has no file for it in its index'%num,None
    files=[]
    for u in urls:      # up to four files a property: the nomination, and sometimes its photographs or a later amendment
        p=_get(u,timeout=240)
        if p.status_code==200 and p.content[:5]==b'%PDF-':
            t,how=_pdf_text(p.content,os.path.join(out,'%s_state_%d.pdf'%(ref,len(files)))); files.append((u,t,how))
            b=best_file(files)
            if b and b[3]: break
    b=best_file(files)
    if not b: return None,'Illinois\'s file for it did not download, or holds no text (its number there is %s)'%num,urls[0]
    return b[1],b[2]+'; Illinois\'s own file (the state\'s number for the property is %s)'%num+('' if b[3] else '; it does not read as the nomination and may be its photographs'),b[0]

def tx_copy(ref,out):
    """Texas keeps a copy of each form by the Register's number, at atlas.thc.texas.gov/NR/pdfs/<number>/<number>.pdf (the Texas Historical
    Commission's Atlas). The Park Service's copies of the Texas forms met on December 26, 2026 were blank stand-ins, and most opened
    here. Some sessions' shells are not let through to it: the address is then handed over for the web fetch tool. The files are
    large scans (one was 41 MB)."""
    u='https://atlas.thc.texas.gov/NR/pdfs/%s/%s.pdf'%(ref,ref); r=_get(u,timeout=240)
    if shut(r) or (getattr(r,'status_code',0)==0 and unreachable(getattr(r,'err',''))): return None,'this machine is not let through to Texas\'s copies (atlas.thc.texas.gov refused it or could not be reached; that is the session\'s network, not the page). In a session with a person present, open this address with the web fetch tool; a scheduled run records the place as "later"',u
    if r.status_code!=200 or r.content[:5]!=b'%PDF-': return None,'Texas has no file at its address for this number (HTTP %s); its Atlas can be searched by name at atlas.thc.texas.gov'%r.status_code,u
    t,how=_pdf_text(r.content,os.path.join(out,ref+'_state.pdf'))
    return t,how+'; the Texas Historical Commission\'s copy',u
def state_copy(st,name,ref,out,loc=''):
    """the state's own copy of the form: (text, how, address) or (None, why, None)"""
    if st=='ny': return ny_copy(name,loc,ref,out)
    if st=='il': return il_copy(name,ref,out)
    if st=='tx': return tx_copy(ref,out)
    if st!='mo': return None,'no road to this state\'s own copies is written yet (Missouri, New York, Illinois and Texas only); add one to state_copy() in tools/form.py when you find where a state keeps them',None
    ix=mo_index()
    if not ix and getattr(mo_index,'shut',False): return None,'this machine is not let through to Missouri\'s index (mostateparks.com refused it; that is the session\'s network, not the page, and trying again will not help). Open https://mostateparks.com/page/missouri-national-register-listings with the web fetch tool, find the county page and the listing, and read its PDF with the web fetch tool (with a person present; a scheduled run records the place as later)',None
    if not ix: return None,'Missouri\'s index did not answer (mostateparks.com/page/missouri-national-register-listings); try again in a few minutes',None
    e=find_in_index(ix,name)
    if not e: return None,'not found by name in Missouri\'s index of %d listings; open the county page and look by street address'%len(ix),None
    v=_get('https://mostateparks.com/media/pdf/'+e['slug']); u=pdf_in_viewer(v.text)
    if not u: return None,'Missouri lists it (%s) but its page gave no file'%e['rest'],'https://mostateparks.com/media/pdf/'+e['slug']
    r=_get(u,timeout=240)
    if r.status_code!=200 or r.content[:5]!=b'%PDF-': return None,'Missouri\'s file did not download (HTTP %s)'%r.status_code,u
    t,how=_pdf_text(r.content,os.path.join(out,ref+'_state.pdf'))
    return t,how+'; Missouri\'s index line: '+e['rest'],u

def look(ref,st=None,name=None):
    out=os.path.join(W,'research','forms'); os.makedirs(out,exist_ok=True); got=[]
    print('='*100); print('LISTING %s'%ref)
    for k in range(3):      # the record page answers 504 now and then, and opens on a second asking (three numbers in one pass, December 23, 2026)
        r=_get('https://npgallery.nps.gov/AssetDetail/NRIS/'+ref)
        if r.status_code not in (502,503,504) or k==2: break
        _pause(4*(k+1))
    rec=parse_record(r.text) if r.status_code==200 else {}
    L=None if (st or name) else _listed(ref); mixed=False; loc=''      # asked by number alone: what the Register's own list says the number is
    if L: loc='State: %s County: %s County %s ;'%(_state_name(L[0]),re.sub(r'(?i)\s+county$','',str(L[1].get('county') or '').strip()),str(L[1].get('town') or '').strip())
    if L and rec.get('Title') and (wrong_state(L[0],rec.get('Locations','')) or wrong_name(L[1]['n'],rec['Title'])):
        m=re.search(r'State:\s*([A-Za-z .]+?)\s+County',rec.get('Locations',''))
        print('1. PARK SERVICE RECORD  https://npgallery.nps.gov/AssetDetail/NRIS/'+ref)
        print('!! THE RECORD PAGE UNDER THIS NUMBER IS NOT TO BE USED. It reads "%s"%s, and the Register\'s own list has %s as "%s" in %s (cache/nrhp/%s.json).'%(rec['Title'],(' in '+m.group(1).strip()) if m else '',ref,L[1]['n'],_state_name(L[0]),L[0]))
        print('!! The page is another listing\'s, or two mixed together. Nothing on it is about your place and its files are not opened; the state\'s copy and Living Places are tried by the list\'s name.')
        rec={}; mixed=True; st,name=L[0],L[1]['n']
    elif L and not rec.get('Title'): st,name=L[0],L[1]['n']
    if mixed: pass
    elif rec.get('Title'):
        print('1. PARK SERVICE RECORD  https://npgallery.nps.gov/AssetDetail/NRIS/'+ref+'   (a source: cite it as the National Register record)')
        for l in ('Title','Note','Locations','Architects','Architectural Styles','Significant Years','Periods Of Significance','Areas Of Significance','Significant Names','Resource Type','Date Published'):
            if rec.get(l): print('     %-24s %s'%({'Note':'Address / note','Date Published':'Listed'}.get(l,l)+':',rec[l]))
        got.append('the record')
        # is this the listing that was asked for? (a number can be mistyped or belong to another place: 12000401 once came back as a place in another state)
        bad=[]
        if st and wrong_state(st,rec.get('Locations','')): bad.append('it is in another state than %s'%st.upper())
        if name and wrong_name(name,rec['Title']): bad.append('its title, "%s", shares no telling word with "%s"'%(rec['Title'],name))
        if bad:
            print('\n!! THIS IS NOT THE LISTING YOU ASKED FOR: '+'; and '.join(bad)+'.')
            print('!! The number %s belongs to the listing above. Nothing here is about your place: find the right number (python3 tools/form.py <state> "<part of the name>").'%ref); return
        name=name or rec['Title']
        m=re.search(r'State:\s*([A-Za-z ]+?)\s+County',rec.get('Locations',''))
        if m and not st:
            sys.path.insert(0,HERE)
            try:
                from states import STATES; st=next((s['k'] for s in STATES if s['name'].lower()==m.group(1).strip().lower()),None)
            except Exception: pass
    elif r.status_code==200: print('1. PARK SERVICE RECORD: it has no record page for this number (listings of the last ten years or so often have none, and so do some older ones: 85003101 and 98000586 had none on December 8, 2026). The state\'s copy is the road for these.'+((' The Register\'s own list has this number as "%s" in %s.'%(name,_state_name(st))) if L else ''))
    else: print('1. PARK SERVICE RECORD: did not answer (HTTP %s%s). Try again in a few minutes; it is seldom down for long.'%(r.status_code,', asked three times' if r.status_code in (502,503,504) else ''))
    txt=None; files=[]; best=None; stood=0
    # the files the record lists (the nomination, and often the sheet of photographs), then four other addresses the same form may be at; one call
    # at a time, and no further once something reads as a nomination
    held=restricted(rec)      # "Address Restricted": the form is kept back, so the record's own files are tried (now and then a blacked-out copy is there) and nothing further
    for n,u in enumerate([] if mixed else known_files(ref)+['https://npgallery.nps.gov/GetAsset/'+a for a in rec.get('assets',[])[:4]]+([] if held else other_addresses(ref))):
        try: p=_get(u,timeout=240)
        except Exception: continue
        if p.status_code==200 and p.content[:5]==b'%PDF-':
            if stand_in(p.content): stood+=1; continue      # the stand-in for a form never scanned: not read, whatever text could be made of it
            t,how=_pdf_text(p.content,os.path.join(out,ref+'_nps_%d.pdf'%n))
            files.append((u,t,how)); best=best_file(files)
            if best and best[3]: break
    if best: txt=(best[1],best[2],best[0])
    if mixed: print('2. PARK SERVICE FORM: not opened. The files under this number may be the other listing\'s.')
    elif best and best[3]: print('2. PARK SERVICE FORM: read (%s), %d characters   %s'%(txt[1],len(txt[0]),txt[2])); got.append('the form (Park Service)')
    elif best:
        print('2. PARK SERVICE FILE: read (%s), %d characters, but it does NOT read as the nomination: it looks like the sheet of photographs filed with it, captions only.   %s'%(txt[1],len(txt[0]),txt[2]))
        print('   Captions say what a picture shows, which is worth having, but they are not the form: do not report the form as read. The state\'s copy is tried next.')
        got.append('the captions of the photographs (not the nomination)'); txt=None
    elif held:
        print('2. PARK SERVICE FORM: kept back. The record says "Address Restricted": the Park Service does not give out the forms of listings whose position it withholds (archaeological sites, caves, rock art), and neither does any state, so no other address was tried.')
        print('   That is about the FORM, and says nothing about visiting: many such places are parks with a trail and a sign. Write from the page of whoever manages the place, and take the position from there, never from a guess. If it is a Native American site, GUIDE.md section 8 decides whether it is written up at all.')
    else: print('2. PARK SERVICE FORM: only the placeholder ("not yet digitized"), or no file, at the record\'s own files and at four other addresses. That is common and is not the end.'+(' (%d of the files was the Park Service\'s stand-in, known by its size of 22,151 bytes: the form has not been scanned.)'%stood if stood else ''))
    if wrong_text(ref) and not mixed: print('   !! CHECK WHAT CAME BACK AGAINST THE NAME: '+wrong_text(ref)+'.')
    if not txt and held: pass
    elif not txt and st and name:
        t,how,u=state_copy(st,name,ref,out,rec.get('Locations','') or loc)
        if re.search(r'demolish|delist|razed|destroyed',how or '',re.I): print('   >>> THE STATE\'S INDEX SAYS IT IS GONE OR DELISTED: '+how.split('index line: ')[-1]+'   Do not write it up as standing. Set it aside:  python3 tools/choose.py --skip <clone> %s %s gone "<that line>"'%(st,ref))
        if t and not placeholder(t): txt=(t,how,u); print('3. STATE\'S COPY: read (%s), %d characters   %s'%(how,len(t),u)); got.append('the form (state copy)')
        else: print('3. STATE\'S COPY: %s%s'%(how,'   '+u if u else ''))
    elif not txt: print('3. STATE\'S COPY: not tried (the state or the name is not known; give them:  form.py <state> "<name>")')
    if not txt and st and name and not held:
        t,u=living_places(st,name,rec.get('Locations','') or loc,ref)
        if t: txt=(t,'Living Places\' adaptation of the nomination, not the form itself: cite it as that',u); print('4. LIVING PLACES: read, %d characters   %s'%(len(t),u)); got.append('the nomination\'s text as Living Places prints it')
        else: print('4. LIVING PLACES: '+u)
    if not txt and best and not best[3]:
        f=os.path.join(out,ref+'_photos.txt'); open(f,'w',encoding='utf-8').write('SOURCE: %s\nHOW: %s (the sheet of photographs, not the nomination)\n\n%s'%(best[0],best[2],best[1])); print('   the captions are kept in research/forms/%s_photos.txt'%ref)
    if txt:
        f=os.path.join(out,ref+'.txt'); open(f,'w',encoding='utf-8').write('SOURCE: %s\nHOW: %s\n\n%s'%(txt[2],txt[1],txt[0]))
        print('   kept in research/forms/%s.txt  Search it:  grep -n -i -E "built|erected|architect|brick|stone|stor(y|ies)|altered|present" research/forms/%s.txt | head -40'%(ref,ref))
        if typed_warning(st,txt[1]): print(typed_warning(st,txt[1]))
        t1=re.sub(r'\s+',' ',txt[0]); m=re.search(r'(Describe the present and original|Narrative Description|7\.\s*Description)',t1); i=m.start() if m else max(t1.lower().find('description'),0); print('   it begins: '+t1[i:i+500])
    if txt and removal(txt[0]):
        print('!! THIS FILE BEGINS WITH THE LISTING\'S REMOVAL FROM THE REGISTER. A listing is struck when the place is gone or moved: do NOT write it up as standing.')
        print('!! Read the first page for the year and the reason (grep -n -i -E "remov|razed|demolish|destroyed|moved" research/forms/%s.txt | head), and set the place aside or write it as gone.'%ref)
    print('READ: '+(', '.join(got) if got else 'nothing')+'.')
    if 'the record' in got and not txt: print('The record alone gives the name, address, architect and years: enough for a short entry once you have LOOKED at the building (pincheck). For more, try:')
    if not txt:
        for i,l in enumerate(ladder('https://npgallery.nps.gov/')[1:],1): print('   %d. %s'%(i,l))
    print('Does it still stand? Neither the record nor the form says. Look at the pin on the aerial and search the news for "%s demolished".'%(name or ref))

def typed_warning(st,how):
    """a line for a form whose text layer is known to drop what was typed onto the printed form, or ''. Iowa's forms (a research pass,
    December 22, 2026): the printed headings are in the text and the typed dates and builder lines are not."""
    if st=='ia' and 'text layer' in str(how or '').lower():
        return '   !! IOWA: the text layer of Iowa\'s forms often leaves out what was TYPED onto the printed form (the dates, the architect, the builder). Before saying the form gives none, look at the page itself: the PDF is kept beside this text in research/forms/.'
    return ''
def state_list(st,run=None,limit=110):
    """(the state's Register listings, None) or (None, why they could not be had). The list is kept in cache/nrhp/<st>.json; when it
    is not there tools/gaps.py is sent for it, for `limit` seconds at most and with its words kept: until December 22, 2026 it ran
    with no limit and its output thrown away, so the search by name "hung" when the Park Service's map service refused (403) or
    crawled, and then said only that there was no list."""
    f='cache/nrhp/%s.json'%st; said=''
    if not os.path.exists(f):
        try:
            r=(run or subprocess.run)([sys.executable,os.path.join(HERE,'gaps.py'),st],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=limit)
            said=re.sub(r'\s+',' ',str(getattr(r,'stdout','') or ''))[-200:]
        except subprocess.TimeoutExpired:
            return None,'The Register list for %s did not come in %d seconds (the Park Service\'s map service is slow or refusing). Give a reference number instead:  python3 tools/form.py <number>   (tools/gaps.py %s by itself shows what the service says).'%(st.upper(),limit,st)
    if not os.path.exists(f): return None,'No Register list for "%s" here%s. Give a reference number instead:  python3 tools/form.py <number>'%(st,(': the download said "…%s"'%said) if said else '')
    return json.load(open(f,encoding='utf-8')),None

if __name__=='__main__':
    a=sys.argv[1:]
    if not a or a[0] in ('--help','-h','help'): sys.exit(__doc__)      # --help used to be read as a state and looked up
    os.chdir(W)
    if a[0]=='--ladder':
        for i,l in enumerate(ladder(a[1] if len(a)>1 else ''),1): print('%d. %s'%(i,l))
        sys.exit(0)
    if re.fullmatch(r'\d{8,9}',a[0]) and len(a)>=2 and re.fullmatch(r'[a-z]{2}',a[1].lower()):      # a number with what it should be: form.py <number> <state> ["name"]
        look(a[0],a[1].lower(),' '.join(a[2:]) or None); sys.exit(0)
    if re.fullmatch(r'\d{8,9}',a[0]):
        for ref in a: look(ref)
        sys.exit(0)
    st=a[0].lower(); q=' '.join(a[1:]).lower()
    rows,why=state_list(st)
    if rows is None: sys.exit(why)
    rows=[r for r in rows if q in r['n'].lower()]
    if not rows: sys.exit('No listing in %s has "%s" in its name. The Register writes a person\'s name surname first ("Long, R. A., House").'%(st.upper(),q))
    if len(rows)>4:
        print('%d listings match; give more of the name, or the number:'%len(rows))
        for r in rows[:30]: print('  %-10s %s, %s'%(r.get('ref',''),r['n'],r.get('town','')))
        sys.exit(0)
    if len(rows)>1:      # two towns often have a listing of one name: say so before reading, so the right one is taken
        print('%d listings in %s have "%s" in the name; each is read below. Take the one in your town:'%(len(rows),st.upper(),q))
        for r in rows: print('  %-10s %s, %s'%(r.get('ref',''),r['n'],r.get('town','')))
    for r in rows: look(r['ref'],st,r['n'])
