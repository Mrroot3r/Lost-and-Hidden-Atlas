#!/usr/bin/env python3
"""The aerial for a square, when the close view has no picture (tools/ortho.py, used by tools/look.py). Asks no service: the fetch is stood in for.

   python3 tools/ortho_test.py

December 22, 2026: tools/look.py answered "no aerial" zoomed in on covered bridges in the far north and in the Gaspe, where the imagery stops a
zoom level or two short, while tools/pincheck.py, which asks for a wider square, drew the same spots. Now the close view steps back: it asks
for twice the width, then four times, and enlarges the middle, so the square shown is the square asked for, only softer, and says so."""
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
from PIL import Image
import ortho
fails=[]
def ok(name,cond,extra=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:200]+']') if extra!='' else ''))
    if not cond: fails.append(name)
asked=[]
def fake(least):
    """a service with no picture closer than a square of half-width `least`: beyond that, a picture whose middle tenth is red"""
    def f(la,lo,half,px):
        asked.append(half)
        if half<least: return Image.new('RGB',(px,px),'#444'),'no aerial could be fetched'
        im=Image.new('RGB',(px,px),'#2a6'); m=px//20; im.paste('#f00',(px//2-m,px//2-m,px//2+m,px//2+m)); return im,'Esri satellite'
    return f
red=lambda im,x,y: im.getpixel((x,y))[0]>200 and im.getpixel((x,y))[1]<60
del asked[:]; im,src=ortho.closest(45.0,-66.0,40,560,fetch=fake(0))
ok('where the close view has a picture it is the one used, asked for once',asked==[40] and src=='Esri satellite' and im.size==(560,560),(asked,src))
del asked[:]; im,src=ortho.closest(45.0,-66.0,40,560,fetch=fake(80))
ok('where it has none, twice the width is asked for',asked==[40,80],asked)
ok('and the middle of that is enlarged to the square that was asked for: the red tenth in its middle is now a fifth',im.size==(560,560) and red(im,280,280) and red(im,280-50,280) and not red(im,280-62,280),[red(im,280-50,280),red(im,280-62,280)])
ok('and the title says the picture is from a step back, so nobody takes soft for empty','step back' in src and 'Esri satellite' in src,src)
del asked[:]; im,src=ortho.closest(45.0,-66.0,40,560,fetch=fake(150))
ok('two steps back when one is not enough',asked==[40,80,160] and 'steps back' in src and red(im,280-100,280),(asked,src))
del asked[:]; im,src=ortho.closest(45.0,-66.0,40,560,fetch=fake(10000))
ok('nothing at four times the width either: it says no aerial, as before, and asks no wider',asked==[40,80,160] and src.startswith('no aerial'),(asked,src))
print('%d FAILED'%len(fails) if fails else 'ortho test passed'); sys.exit(1 if fails else 0)
