#!/usr/bin/env python3
"""The owner's own photograph of a place, made ready for the Atlas (the owner, December 5, 2026: "I really would like a way to
host photos ... the odd finds are really what need the photos"; credit them "mrrooterBOTG").

   python3 tools/ownphoto.py add <place id> <picture file> --clone <the repository> --nobody [--replace]
   python3 tools/ownphoto.py check --clone <the repository>

add   LOOK AT THE PICTURE FIRST (the Read tool shows it). The Atlas never shows a picture of a person: --nobody is your word
      that you looked and nobody can be recognised in it, and no car's number plate fills the frame. Then the tool
        - turns it the right way up, makes it 1280 on its long side and saves it as a JPEG with nothing else in the file: no
          place, no time, no camera (a phone writes where it stood into every photograph);
        - puts it in <repository>/source/photos/own/<place id>.jpg, which the site serves as it is;
        - writes the place's picture row into tools/pics_own_<day>.py: the owner's credit, CC BY 4.0, how found "own".
      An own photograph is shown before an article's picture: he put it there for this place. The original is not kept.
check every own row has its file, every file there has a row, and no file says where it was taken (tools/check.py runs this too).

Only the owner's photographs go through here, and only when he hands them over in the maintainer's chat. A reader's picture, or
one from a submission, is not his: it does not go in. The file reaches the repository on the branch publish.sh makes: add it
there with the rest (git add -A) before the commit.
Test: tools/ownphoto_test.py."""
import datetime, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(HERE); sys.path.insert(0, HERE)
import photo_find as pf
FOLDER = ('source', 'photos', 'own'); LONG = 1280; BY = pf.OWN_BY[0]; LIC = 'CC BY 4.0'
TOOLS = os.environ.get('OWNPHOTO_TOOLS') or HERE

def _arg(a, flag):
    return a[a.index(flag) + 1] if flag in a and a.index(flag) + 1 < len(a) else None

def clean(src, dst):
    """the picture at src, upright, 1280 on its long side, as a JPEG at dst holding the picture and nothing else -> (width, height)"""
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    k = LONG / max(im.size)
    if k < 1: im = im.resize((max(1, round(im.size[0] * k)), max(1, round(im.size[1] * k))), Image.LANCZOS)
    bare = Image.new('RGB', im.size); bare.paste(im)          # a new picture from the pixels alone: nothing the old file carried comes along
    os.makedirs(os.path.dirname(dst), exist_ok=True); bare.save(dst, 'JPEG', quality=82, optimize=True, progressive=True)
    return bare.size

def problems(repo):
    """what is wrong in the folder of own photographs: a row with no file, a file with no row, a file that says too much"""
    from PIL import Image
    out = []; folder = os.path.join(repo, *FOLDER); rows = {k: v for k, v in pf.all_pics(TOOLS).items() if v and v[0] and pf.source_of(v) == 'Lost & Hidden Atlas'}
    files = {os.path.basename(f) for f in glob.glob(os.path.join(folder, '*'))}
    for k, v in sorted(rows.items()):
        if os.path.basename(v[0]) not in files: out.append('%s: its picture row names %s, which is not in the repository' % (k, v[0]))
    for f in sorted(files):
        p = os.path.join(folder, f)
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]*\.jpg', f): out.append('%s: a file in the own-photographs folder must be named <place id>.jpg' % f); continue
        if not any(os.path.basename(v[0]) == f for v in rows.values()): out.append('%s: no picture row names this file (tools/ownphoto.py add writes one)' % f)
        try:
            im = Image.open(p); raw = open(p, 'rb').read()
            if len(im.getexif()) or b'Exif' in raw[:65536] or im.info.get('comment'): out.append('%s: the file still carries camera data (where, when or with what it was taken): put it through tools/ownphoto.py add' % f)
            if max(im.size) > LONG or len(raw) > 900000: out.append('%s: too large (%dx%d, %d KB): put it through tools/ownphoto.py add' % (f, im.size[0], im.size[1], len(raw) // 1024))
        except Exception as e: out.append('%s: not a picture that opens (%s)' % (f, str(e)[:60]))
    return out

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('add', 'check'): sys.exit(__doc__)
    repo = _arg(a, '--clone')
    if not repo or not os.path.isdir(os.path.join(repo, 'source')): sys.exit('Say where the repository is:  --clone <path to the clone>')
    if a[0] == 'check':
        P = problems(repo)
        for x in P: print('PROBLEM: ' + x)
        print('%d problem(s) in the own photographs.' % len(P) if P else 'own photographs: ok'); sys.exit(1 if P else 0)
    if len(a) < 3: sys.exit(__doc__)
    pid, src = a[1], a[2]
    S = json.load(open(os.environ.get('OWNPHOTO_SITES') or os.path.join(W, 'build', 'sites.json'), encoding='utf-8')); S = S if isinstance(S, list) else S.get('sites', [])
    if not any(s.get('id') == pid for s in S): sys.exit('"%s" is not a place id on the Atlas. An own photograph belongs to a place that is on the map: add the place first.' % pid)
    if not os.path.exists(src): sys.exit('No such picture file: ' + src)
    if '--nobody' not in a: sys.exit('Look at the picture first (the Read tool shows it). The Atlas never shows a picture of a person. When you have looked and nobody can be recognised in it, run this again with  --nobody .')
    dst = os.path.join(repo, *FOLDER, pid + '.jpg'); addr = '/'.join(FOLDER) + '/' + pid + '.jpg'
    if os.path.exists(dst) and '--replace' not in a: sys.exit('%s already has an own photograph (%s). To put this one in its place, add  --replace .' % (pid, addr))
    w, h = clean(src, dst); day = datetime.date.today().isoformat()
    f = _arg(a, '--file') or os.path.join(TOOLS, 'pics_own_%s.py' % day.replace('-', ''))
    row = (addr, w, h, BY, LIC, addr, day, 'own'); why = pf.row_problem(row)
    if why: os.remove(dst); sys.exit('The row would not pass the Atlas\'s own check (%s); nothing was kept.' % why)
    pf.write_pick(f, pid, row)
    print('Saved %s (%dx%d, %d KB), credited to %s, %s, with nothing else in the file.' % (addr, w, h, os.path.getsize(dst) // 1024, BY, LIC))
    print('Row written to %s. Look at the saved copy once more, then publish: the file goes in with  git add -A  on the branch publish.sh makes.' % os.path.relpath(f, W))
