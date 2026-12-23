"""What the pin check says about the land under a pin, from the answer of the PAD-US public-access service.

read(j)    the service's answer as words for the check sheet: 'Unit name (OA)' for land people may walk on, None when no
           mapped unit is there. Raises ValueError for an answer that is not the service's own (no 'features' in it: an
           error page, a service that is starting): until December 22, 2026 pincheck.py read such a reply as "no public
           land", which padus.py had long refused to do.
words(pl)  the same words for a place the build already asked about (its 'pl': unit, manager, access).
closed(w)  do those words speak of land the map calls closed (XA)? The pin check warns on it.
ask(fetch) the same words, asking the service up to three times; failed(w) tells a lookup that never answered from an answer.

Ask the service for Unit_Nm, Pub_Access and MngNm_Desc (who manages the unit).

A unit with no public access on record (XA) or unknown access (UK) is NOT named unless a public body manages it. Such a
unit, in private hands or a land trust's or nobody's that the map knows, is often a conservation easement that carries its
owner's surname, and the check sheet is read into a session and may be quoted from: the Atlas never writes a private
landowner's name. A fort, a city's watershed land or a state's tract is named whatever its access, because whose land it
is is what the pin check is for. The access letters are always given. Test: tools/landunit_test.py."""
import re
OPEN=('OA','RA')      # open access, restricted access (a permit, a season, hours): land a visitor may be on
PUBLIC=re.compile(r'(?i)federal|national|bureau|department|\bu\.?s\.?\b|army|navy|air force|corps|forest service|fish and wildlife|park service|state|county|city|town|village|municipal|local government|regional|district|authority|tribal|american indian')
def _say(name,access,manager=None):
    if access in OPEN or (manager and PUBLIC.search(str(manager))): return '%s (%s)'%(name,access)
    return 'a mapped land unit with no public access on record (%s; its name is not shown)'%access
def read(j):
    if not isinstance(j,dict) or not isinstance(j.get('features'),list): raise ValueError('not an answer from the land service')
    fs=sorted((f.get('attributes') or {} for f in j['features']),key=lambda a:a.get('Pub_Access') not in OPEN)
    return _say(fs[0].get('Unit_Nm'),fs[0].get('Pub_Access'),fs[0].get('MngNm_Desc')) if fs else None
def words(pl): return _say(pl[0],pl[2],pl[1])
def ask(fetch,tries=3,sleep=None,pause=2):
    """The words for the land at a point, asked up to `tries` times: fetch() returns the service's parsed answer or raises.
    None is an answer ("no mapped unit here") and is taken at once. A lookup that never answers comes back as
    'land lookup failed (...)' with what the last failure was: that is the road to the service, never a fact about the land."""
    import time
    why=''
    for k in range(tries):
        try: return read(fetch())
        except Exception as e: why=type(e).__name__
        if k<tries-1: (sleep or time.sleep)(pause*(k+1))
    return 'land lookup failed (%d tries; the last: %s)'%(tries,why)
def failed(said):
    """are these words a lookup that did not answer, not an answer about the land?"""
    return str(said or '').startswith('land lookup failed')
def closed(said):
    """do these words (from read() or words()) speak of land the public-land map calls closed to the public (XA)?"""
    return bool(said) and bool(re.search(r'\(XA[;)]',str(said)))
