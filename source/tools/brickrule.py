#!/usr/bin/env python3
"""The rules for what a place says about its brick (used by tools/brick.py, tools/check.py and tools/build_sites.py;
test tools/brick_test.py). No network; the only files read are the bricks_*.py lists, by read().

Three things are recorded:
  brick   yes | some | no | ?     RED brick to be seen there, as before. Red or red-brown brick counts. Yellow, buff, dark,
                                  glazed and PAINTED brick do not (the owner, November 26, 2026: brick painted red is not
                                  red brick).
  bcol    the colour of the brick you can see, when there is any, judged from a picture or a source's words:
            red       red or red-brown
            buff      yellow, cream, buff or tan (Milwaukee's cream brick)
            dark      brown, purple-brown or black, by its own colour and not by soot
            glazed    glazed or enamelled face brick, of any colour
            painted   painted over, so its own colour cannot be seen
            mixed     red together with another of these
            none      somebody looked and there is no brick at all (stone, wood, concrete, earth)
            maybe     it MAY be brick and a picture cannot tell: the walls are covered (stucco, render, paint over a
                      surface with no courses to be seen) or faced in a pale smooth material that could be brick,
                      terracotta or stone. No red brick shows, so brick is 'no'. The owner, December 5, 2026: "looks
                      like brick or something ... I would like it to be recorded." Painted brick whose courses can be
                      seen is 'painted', not this.
          Left out when nobody could tell.
          Beside brick='?' (in a place's own entry) a colour may still be given when a source or a picture says that brick
          is there and nobody has seen whether any red brick shows: glazed, buff, dark or painted. Not red or mixed, which
          say red brick shows, and not none or maybe, which go with 'no'. The Salida smokestack, December 26, 2026: a
          source says glazed brick, and the check made the session write brick='no', an answer nobody had.
  fireb   the words of a SOURCE that says fire brick (refractory brick) is there: a kiln, a furnace, a coke oven, a
          boiler setting. Never from a picture: fire brick is mostly buff, and a picture cannot tell it from buff face brick.
In tools/bricks_*.py a row is (brick, how it is known) or (brick, how it is known, bcol or '', fireb or '').

A fourth kind of row says somebody LOOKED and a picture could not settle it: ('?', 'Looked: <what was seen>', '', '').
It puts nothing on the map; it only keeps the place from being handed out again (a black-and-white picture, a whole
village, walls painted white: the brick runs met the same forty places over and over). An answer always beats it.

The second half of this file is about getting the picture (December 4, 2026). Every refusal the brick runs wrote down was
a picture NARROWER than the 960 pixels the tool asked for: Commons then hands out the file itself, and it refuses a tool
that fetches files ("use thumbnails instead"). Waiting never helped. So: ask for a small copy narrower than the picture
(step), ask at most twice (fetch), and in a list article take the picture of the right town (pictures, for_town)."""
import re,html
from urllib.parse import unquote
COLOURS=('red','buff','dark','glazed','painted','mixed')
_CODE={'red':'r','buff':'b','dark':'d','glazed':'g','painted':'p','mixed':'m','none':'x','maybe':'u'}
def code(c): return _CODE.get(c or '','')
def _fit(brick,bcol,fireb):
    """why these three do not go together, or None"""
    if bcol=='none': return None if brick=='no' else "bcol='none' says there is no brick at all, so brick must be 'no', not '%s'"%brick
    if bcol=='maybe': return None if brick=='no' else "bcol='maybe' says no red brick shows and the walls may be brick under a covering or a pale facing, so brick must be 'no', not '%s'; where some red brick does show, say brick='some' with bcol='red' or 'mixed'"%brick
    if bcol and bcol not in COLOURS: return "bcol='%s' must be one of %s, or none, or maybe (or left out)"%(bcol,', '.join(COLOURS))
    if bcol and brick=='?':      # a source or a picture gives a colour that is there, and nobody has seen whether any red brick shows (December 26, 2026)
        return ("bcol='%s' says red brick shows, so brick is 'some' (or 'yes' when it is the main thing you see), not '?'"%bcol) if bcol in ('red','mixed') else None
    if bcol and brick not in ('yes','some','no'): return "bcol is given but brick is '%s': say yes, some or no for red brick first, or '?' when nobody has seen whether any shows"%brick
    if brick=='yes' and bcol and bcol!='red': return "brick='yes' means red brick is the main thing you see, so bcol cannot be '%s'; if only part is red say brick='some' with bcol='mixed', and if none is, brick='no'"%bcol
    if brick=='some' and bcol and bcol not in ('red','mixed'): return "brick='some' means part of it is red brick, so bcol is 'red' or 'mixed', not '%s'; brick that is all %s is brick='no'"%(bcol,bcol)
    if brick=='no' and bcol in ('red','mixed'): return "brick='no' says there is no red brick, but bcol='%s' says there is"%bcol
    if fireb and len(str(fireb).strip())<12: return "fireb must be the words of the source that says fire brick is there (and where it says it), not '%s'"%fireb
    return None
def row_problem(v):
    """what is wrong with one row of a bricks_*.py file, or None"""
    if not isinstance(v,(list,tuple)) or len(v) not in (2,4): return "must be ('yes'|'some'|'no', 'how it is known') or ('yes'|'some'|'no', 'how it is known', colour or '', fire-brick source or '')"
    if v[0]=='?':
        if not str(v[1]).startswith(LOOKED) or len(str(v[1]).strip())<len(LOOKED)+20: return "a look that settled nothing is ('?', 'Looked: <what the picture showed, and why that does not settle it>', '', '')"
        if len(v)==4 and ((v[2] or '') or (v[3] or '')): return "a look that settled nothing carries no colour and no fire brick: record those with an answer"
        return None
    if v[0] not in ('yes','some','no'): return "the first value must be yes, some or no"
    if len(str(v[1]).strip())<12: return "say how it is known: the picture's address, or the words of the source"
    if len(v)==2: return None
    return _fit(v[0],v[2] or '',v[3] or '')
def place_problem(p):
    """what is wrong with a place's own brick, bcol and fireb, or None (brick itself is checked by check.py as before)"""
    return _fit(p.get('brick') or '',p.get('bcol') or '',p.get('fireb') or '')


# ---- a look that settled nothing ----
LOOKED='Looked: '
def looked(v): return isinstance(v,(list,tuple)) and len(v)>=2 and v[0]=='?'
def unsure_problem(text):
    """why these words cannot be recorded as a look, or None"""
    import lookrule
    t=str(text or '').strip()
    if lookrule.failed(t) or re.search(r'could not be fetched|was refused|refused by',t,re.I): return 'a picture that could not be fetched is not a look: record nothing, and the place stays in the queue for another day'
    if len(t)<20: return 'say what the picture showed and why it does not settle the brick (a black-and-white photograph, the lake and not the mill, walls painted white ...)'
    return None
def read(folder):
    """[(file name, {id: row})] for every bricks_*.py in the folder. They are run, not parsed: an early one builds its rows
    with a loop (tools/safe_data.py has vetted every one before anything runs it)."""
    import glob,os,importlib.util
    out=[]
    for f in sorted(glob.glob(os.path.join(folder,'bricks_*.py'))):
        sp=importlib.util.spec_from_file_location('_bricks_'+os.path.basename(f)[:-3],f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        out.append((os.path.basename(f),dict(m.BRICK)))
    return out
def merge(files_rows):
    """{id: row} from [(file, {id: row})]: among answers the later file name wins, as it always has; an answer beats a look"""
    out={}
    for f,d in sorted(files_rows,key=lambda x:x[0]):
        for k,v in d.items():
            if looked(v) and k in out and not looked(out[k]): continue
            out[k]=v
    return out
def parked(files_rows):
    """the ids somebody looked at and nobody has answered"""
    return {k for k,v in merge(files_rows).items() if looked(v)}

# ---- which picture, and how wide ----
STEPS=(960,500,330,250)      # widths Commons keeps small copies at; the brick shows well at 960 and can still be judged at 330
def step(width):
    """the widest small copy that is NARROWER than the picture (asking for one as wide or wider gets the file itself, which is refused)"""
    try: w=int(width or 0)
    except (TypeError,ValueError): return None
    for s in STEPS:
        if s<w: return s
    return None
def islist(title):
    t=unquote(str(title or '')).replace('_',' ').strip()
    return bool(re.match(r'(Lists? of |National Register of Historic Places listings (in|on) )',t))
def cleanname(fn):
    """a picture's name as Commons knows it: no %27, no &amp;, spaces for underscores"""
    return re.sub(r'\s+',' ',html.unescape(unquote(str(fn))).replace('_',' ')).strip()
_PIC=r'[^\|\]\[\n<{}]+?\.(?:jpe?g|png)'
def _cap(c): return re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]|'{2,}|<[^>]+>|\{\{[^}]*\}\}",r'\1',c or '').strip()[:150]
def pictures(w):
    """[(name, caption, the row it stands in)] for every picture an article's wikitext names, in order, each once: the
    infobox picture first, then those in the text. In a list (a table, or the Register's rows) the third value is the
    picture's own row, so the town can be looked for in it."""
    out=[]; seen=set()
    def add(n,cap,row):
        n=cleanname(n)
        if n and n.lower() not in seen: seen.add(n.lower()); out.append((n,_cap(cap),row))
    for chunk in re.split(r'\n\|-|(?=\{\{NRHP row)',w):
        row=re.sub(r'\s+',' ',re.sub(r'\[\[(?:File|Image):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]|\|\s*image\s*=[^\n|]*',' ',chunk,flags=re.I))[:600]      # the row without the picture's own markup
        found=[]
        for m in re.finditer(r'\|\s*(?:image|image_name|photo|image_skyline)\s*=\s*(?:\[\[)?(?:File:|Image:)?('+_PIC+')',chunk,re.I):
            cap=re.search(r'\|\s*(?:caption|image_caption)[ \t]*=[ \t]*([^\n]*)',chunk); found.append((m.start(),m.group(1),cap.group(1) if cap else ''))
        for m in re.finditer(r'\[\[(?:File|Image):('+_PIC+r')((?:\|(?:[^\[\]]|\[\[[^\]]*\]\])*)?)\]\]',chunk,re.I):
            found.append((m.start()+10**6,m.group(1),re.split(r'\|(?![^\[\]]*\]\])',m.group(2) or '')[-1]))      # the caption is the last part; a link inside it keeps its bar. An infobox picture comes before the pictures in the text
        for _,n,cap in sorted(found,key=lambda x:x[0]): add(n,cap,row)
    return out
def _fold(s): return ' '+re.sub(r'[^a-z0-9]+',' ',str(s or '').lower()).strip()+' '
def for_town(pics,town):
    """in a list article: which pictures (their places in the list, from 0) stand in a row that says this town, those
    whose own name says it first. None found: no picture of the list is this place's."""
    t=_fold(town)
    if len(t.strip())<3: return []
    hit=[(0 if t in _fold(re.sub(r'\.\w+$','',n)) else 1,i) for i,(n,c,row) in enumerate(pics) if t in _fold(re.sub(r'\.\w+$','',n)) or t in _fold(row) or t in _fold(c)]
    return [i for _,i in sorted(hit)]

# ---- fetching, politely ----
class Refused(Exception): pass
def fetch(url,opener,nap,small=2000):
    """the picture's bytes. opener(url) returns bytes or raises something with .code and .headers; nap(seconds) waits.
    Refused or busy (429, 5xx): wait as long as the answer says (a minute when it does not say) and ask ONE more time.
    Told to wait more than two minutes, or refused twice, or not there: stop; the caller records nothing."""
    for go in (1,2):
        try:
            d=opener(url)
            if not d or len(d)<small: raise Refused('the answer was too small to be a picture (%d bytes)'%len(d or b''))
            return d
        except Refused: raise
        except Exception as ex:
            code=getattr(ex,'code',None); ra=(getattr(ex,'headers',None) or {}).get('Retry-After')
            if code is not None and code not in (429,) and not (500<=int(code)<600): raise Refused('HTTP %s: the picture is not there or may not be fetched'%code)
            wait=int(ra) if str(ra or '').strip().isdigit() else 60
            if go==2: raise Refused('refused twice (%s)'%(('HTTP %s'%code) if code is not None else str(ex)[:60]))
            if wait>120: raise Refused('refused, and told to wait %d seconds (%s): not asked again'%(wait,('HTTP %s'%code) if code is not None else str(ex)[:60]))
            nap(wait)
