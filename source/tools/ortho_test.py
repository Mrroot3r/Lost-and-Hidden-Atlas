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
# A picture with nothing to see in it is not a failed download (a research pass, December 22, 2026: the pin check said "DOWNLOAD
# FAILED: not a picture of the ground" for many lights in open water, though the aerial showed them). A square that is all water
# looks the same to blank() as the grey "no picture here" tile, so both were thrown away and the caller was told nothing came.
water=lambda px: Image.new('RGB',(px,px),'#1d3a4a')
def land_(px):
    im=Image.new('RGB',(px,px),'#2a4a2a'); im.paste('#c8c0a8',(px//4,px//4,px//2,px//2)); return im      # ground with a roof on it
real=(ortho.export,ortho.tiles,ortho.state_of)
try:
    ortho.state_of=lambda la,lo: None
    ortho.export=lambda url,la,lo,half,px,extra=None: water(px); ortho.tiles=lambda tpl,la,lo,half,px,zmax=20: water(px)
    im,src=ortho.ortho(45.0,-83.0,150,420)
    ok('every source answers with a picture that has nothing in it: the picture is given, not a failure',not src.startswith('no aerial') and im.size==(420,420) and im.getpixel((5,5))==(0x1d,0x3a,0x4a),src)
    ok('and its title says there is nothing to see in it, and what that can mean','NOTHING TO SEE' in src and 'water' in src,src)
    ortho.tiles=lambda tpl,la,lo,half,px,zmax=20: land_(px)
    im,src=ortho.ortho(45.0,-83.0,150,420)
    ok('a later source that has a real picture is still preferred to an earlier empty one','NOTHING TO SEE' not in src and not src.startswith('no aerial'),src)
    def boom(*a,**k): raise RuntimeError('down')
    ortho.export=boom; ortho.tiles=boom
    im,src=ortho.ortho(45.0,-83.0,150,420)
    ok('nothing fetched at all is still "no aerial could be fetched"',src.startswith('no aerial'),src)
finally: ortho.export,ortho.tiles,ortho.state_of=real
def flatfake(least):
    def f(la,lo,half,px):
        asked.append(half)
        if half<least: return water(px),'Esri satellite '+ortho.FLAT
        return land_(px),'Esri satellite'
    return f
del asked[:]; im,src=ortho.closest(45.0,-66.0,40,560,fetch=flatfake(80))
ok('the close view steps back from a picture with nothing in it as it does from none',asked==[40,80] and 'step back' in src and 'NOTHING' not in src,(asked,src))
del asked[:]; im,src=ortho.closest(45.0,-66.0,40,560,fetch=flatfake(10000))
ok('and where every step back is as empty, it gives the close one and says there is nothing to see in it',asked==[40,80,160] and 'NOTHING TO SEE' in src and 'back' not in src and im.size==(560,560),(asked,src))
src_pc=open(os.path.join(HERE,'pincheck.py'),encoding='utf-8').read()
ok('the pin check has more places to ask after Esri: the Geological Survey\'s aerial and Esri\'s older pictures',hasattr(ortho,'USGS') and hasattr(ortho,'CLARITY'))
print('%d FAILED'%len(fails) if fails else 'ortho test passed'); sys.exit(1 if fails else 0)
