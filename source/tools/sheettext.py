"""Words written onto a check sheet, as the letters at hand can draw them.

say(text[, font])   the text with every letter the font cannot draw put into one it can: an accented letter becomes its
                    plain letter (é -> e), curly quotes, long dashes and the Hawaiian okina become the plain marks, and a
                    letter with no plain form becomes "?". Text the font can draw comes back unchanged.

Why. The letters the picture library carries inside itself have almost no accents: "é" was drawn as an empty box on the
pin check's titles (December 23, 2026), and an older copy of the library stops with an error on any letter outside
Latin-1. Place names, trailhead names and land-unit names with such letters are all over the map (Montréal,
Trois-Rivières, Española, Hawaiian names). A check sheet is a working picture for whoever checks the pin, so the plain
letter is enough; the place's own name is not changed anywhere. With no font named, the library's own letters are meant,
which is what the sheets are drawn with. Test: tools/sheettext_test.py."""
import unicodedata
SWAP={'\u2018':"'",'\u2019':"'",'\u02bb':"'",'\u02bc':"'",'\u2032':"'",'\u201c':'"','\u201d':'"','\u2033':'"','\u2013':'-','\u2014':'-','\u2010':'-','\u2011':'-','\u2212':'-',
      '\u2026':'...','\u00a0':' ','\u00d7':'x','\u00df':'ss','\u00e6':'ae','\u00c6':'AE','\u0153':'oe','\u0152':'OE','\u00f8':'o','\u00d8':'O','\u0142':'l','\u0141':'L','\u00f0':'d','\u00d0':'D','\u00fe':'th','\u00de':'Th'}
_OWN=[None]; _CAN={}
def _own():
    if _OWN[0] is None:
        from PIL import ImageFont
        _OWN[0]=ImageFont.load_default()
    return _OWN[0]
def _sig(font,ch):
    """what the font draws for one letter, as something two letters can be compared by"""
    if hasattr(font,'getmask2') or hasattr(font,'font'):      # the picture library's own two kinds of letters: drawn, as the sheets draw them
        from PIL import Image,ImageDraw
        im=Image.new('L',(48,32),0); ImageDraw.Draw(im).text((6,6),ch,fill=255,font=font); return im.tobytes()
    m=font.getmask(ch); return (getattr(m,'size',None),m.tobytes())
def can(font,ch):
    """can this font draw this letter as a letter (not as the empty box it draws for one it lacks, and not as an error)?"""
    C=_CAN.setdefault(id(font),(font,{}))[1]      # the font is kept with its answers, so another font can never be taken for it
    if ch not in C:
        try: m=_sig(font,ch)
        except Exception: C[ch]=False      # the older library's letters: an error for anything outside Latin-1
        else:
            try: box=_sig(font,'\u0378')      # a number no letter has: what comes back for it is the box
            except Exception: box=None
            C[ch]=(m!=box)
    return C[ch]
def say(text,font=None):
    f=font if font is not None else _own(); out=[]
    for ch in str(text):
        if ord(ch)<127 or can(f,ch): out.append(ch); continue
        p=SWAP.get(ch)
        if p is None: p=''.join(c for c in unicodedata.normalize('NFKD',ch) if not unicodedata.combining(c))
        out.append(p if p and p!=ch and all(ord(c)<127 or can(f,c) for c in p) else '?')
    return ''.join(out)
