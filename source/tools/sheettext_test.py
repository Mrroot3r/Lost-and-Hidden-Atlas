#!/usr/bin/env python3
"""Checks for the words written on check sheets (tools/sheettext.py).
   python3 tools/sheettext_test.py
Why (the rocks and caves pass, December 23, 2026): the pin check drew the "é" of a name as an empty box. The letters the
picture library carries inside itself have no accents, and a letter it lacks is drawn as a box; older copies of the
library stop with an error on a letter outside Latin-1 instead. Names with such letters are everywhere on the map
(Montréal, Trois-Rivières, Española, Hawaiian names), on the pin check, the aerial look and the picture sheets."""
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import sheettext as T
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:220]+']') if detail!='' else ''))
    if not cond: fails.append(name)
class M:
    def __init__(s,b): s.b=b
    def tobytes(s): return s.b
    size=(5,8)
class Plain:      # a stand-in for letters that have only the plain ones: anything else is the same empty box
    def getmask(s,ch,*a,**k): return M(ch.encode()) if ord(ch)<127 else M(b'box')
class Full:       # and one that has every letter
    def getmask(s,ch,*a,**k): return M(ch.encode('utf-8'))
class Old:        # the older library's letters: Latin-1, and an error for anything else
    def getmask(s,ch,*a,**k): return M(ch.encode('latin-1'))
ok('with letters that have no accents, an accented letter becomes its plain letter',T.say('Forêt de Sainte-Agathe, Québec',Plain())=='Foret de Sainte-Agathe, Quebec',T.say('Forêt de Sainte-Agathe, Québec',Plain()))
ok('curly quotes, long dashes and the Hawaiian okina become the plain marks',T.say('Pu‘uhonua – “the refuge” — Hale’s',Plain())=="Pu'uhonua - \"the refuge\" - Hale's",T.say('Pu‘uhonua – “the refuge” — Hale’s',Plain()))
ok('a letter with no plain form becomes a question mark, never a box',T.say('ᐃᖃᓗᐃᑦ (Iqaluit)',Plain())=='????? (Iqaluit)',T.say('ᐃᖃᓗᐃᑦ (Iqaluit)',Plain()))
ok('plain text is left exactly as it is',T.say('rock-rift-fire-tower  [exact/standing] 42.1039,-75.2267',Plain())=='rock-rift-fire-tower  [exact/standing] 42.1039,-75.2267')
ok('letters that can draw the accent keep it',T.say('Forêt de Sainte-Agathe, Québec',Full())=='Forêt de Sainte-Agathe, Québec')
ok('the older library\'s letters keep what they have and do not stop on what they lack',T.say('Québec ā ʻ',Old())=="Québec a '",T.say('Québec ā ʻ',Old()))
ok('something that is not text is turned into text first',T.say(None,Plain())=='None' and T.say(42,Plain())=='42')
# with the picture library's real letters: whatever say() returns can be drawn, and none of it comes out as the box
from PIL import Image,ImageDraw
def ink(t):
    im=Image.new('L',(260,24),0); ImageDraw.Draw(im).text((4,4),t,fill=255); return im.tobytes()
s=T.say('Forêt é ā ʻ Española ᐃ')
try: box=ink('\u0378'); drawn=[ink(ch) for ch in s if ch!=' ']; r=all(d!=box for d in drawn)
except Exception as e: r=False; s=repr(e)
ok('with the library\'s own letters, every letter of what say() returns is drawn as a letter',r,s)
ok('and the words can still be read',s.replace('ê','e').replace('é','e').replace('ā','a').replace('ñ','n').replace('ʻ',"'").startswith("Foret e a ' Espanola"),s)
for f,what in (('pincheck.py','the pin check'),('look.py','the aerial look'),('photo_find.py','the picture sheets'),('oldview.py','the old-view sheets')):
    src=open(os.path.join(HERE,f),encoding='utf-8').read()
    ok('%s writes its names through it'%what,'sheettext' in src and 'say(' in src)
print('%d FAILED'%len(fails) if fails else 'sheet text test passed'); sys.exit(1 if fails else 0)
