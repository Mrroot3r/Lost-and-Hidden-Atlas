#!/usr/bin/env python3
"""A photograph for the Atlas's own folder, made ready: the owner's own (the owner, December 5, 2026: "I really would like a way to
host photos ... the odd finds are really what need the photos"; credit them "mrrooterBOTG"), and, since December 6, 2026, one that
somebody sent with "Add your photo" (tools/photo_inbox.py take runs this for those).

   python3 tools/ownphoto.py add <place id> <picture file> --clone <the repository> --nobody [--replace]
   python3 tools/ownphoto.py check --clone <the repository>

add   LOOK AT THE PICTURE FIRST (the Read tool shows it). The Atlas never shows a picture of a person: --nobody is your word
      that you looked and nobody can be recognised in it, and no car's number plate fills the frame. Then the tool
        - turns it the right way up, makes it 1280 on its long side and saves it as a JPEG with nothing else in the file: no
          place, no time, no camera (a phone writes where it stood into every photograph);
        - puts it in <repository>/source/photos/own/<place id>.jpg, which the site serves as it is;
        - writes the place's picture row into tools/pics_own_<day>.py: the credit, CC BY 4.0, how found "own".
      A photograph here is shown before an article's picture: somebody put it there for this place. The original is not kept.
check every row has its file, every file there has a row, no file says where it was taken, and every photograph that is not the
      owner's has the record of what its sender agreed to (tools/check.py runs this too).

Whose photographs: the owner's, handed over in the maintainer's chat, credited to him; and a sent one, which comes only through
tools/photo_inbox.py with --by <the name its sender gave> and --sent <what they agreed to>. That record is kept beside the
pictures, in source/photos/own/sent.json: for each place the name, the version of the terms (LICENSE.md, "Photos you send"), the
hash of the file they sent, when, its row on the sheet and the short name of the key that signed it, if one did. Nothing else
about anybody. A picture from a web page, a submission's link or anywhere else is nobody's to give: it does not go in.
The file reaches the repository on the branch publish.sh makes: add it there with the rest (git add -A) before the commit.
Test: tools/ownphoto_test.py."""
import datetime, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(HERE); sys.path.insert(0, HERE)
import photo_find as pf
FOLDER = ('source', 'photos', 'own'); LONG = 1280; BY = pf.OWN_BY[0]; LIC = 'CC BY 4.0'
LEDGER = 'sent.json'; TERMS = ('p1',)      # the record of what the senders of photographs agreed to, and the versions of the terms there have been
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

def ledger(repo):
    """{place id: {by, terms, sha, when, row, key}}: what the sender of each sent photograph agreed to"""
    p = os.path.join(repo, *FOLDER, LEDGER)
    try: return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    except ValueError: return {}

def add(repo, pid, src, nobody=False, replace=False, by=None, sent=None, file=None):
    """put the picture at src on the place; -> what to print. Stops (SystemExit) with the reason when it may not."""
    by = by or BY
    S = json.load(open(os.environ.get('OWNPHOTO_SITES') or os.path.join(W, 'build', 'sites.json'), encoding='utf-8')); S = S if isinstance(S, list) else S.get('sites', [])
    if not any(s.get('id') == pid for s in S): sys.exit('"%s" is not a place id on the Atlas. A photograph belongs to a place that is on the map: add the place first.' % pid)
    if not os.path.exists(src): sys.exit('No such picture file: ' + src)
    if not nobody: sys.exit('Look at the picture first (the Read tool shows it). The Atlas never shows a picture of a person. When you have looked and nobody can be recognised in it, run this again with  --nobody .')
    if by not in pf.OWN_BY:
        if not pf.credit_ok(by): sys.exit('"%s" is not a name the Atlas can print as a credit (a plain name, 60 letters at most).' % by)
        if not (isinstance(sent, dict) and sent.get('by') == by and sent.get('terms') in TERMS and re.fullmatch(r'[0-9a-f]{64}', str(sent.get('sha') or ''))):
            sys.exit('A photograph credited to somebody other than the owner needs the record of what was sent (--sent): the name, the terms and the hash of the file. tools/photo_inbox.py take gives it; nothing else may.')
    dst = os.path.join(repo, *FOLDER, pid + '.jpg'); addr = '/'.join(FOLDER) + '/' + pid + '.jpg'
    if os.path.exists(dst) and not replace: sys.exit('%s already has a photograph in the Atlas\'s own folder (%s). To put this one in its place, add  --replace .' % (pid, addr))
    old = open(dst, 'rb').read() if os.path.exists(dst) else None
    w, h = clean(src, dst); day = datetime.date.today().isoformat()
    f = file or os.path.join(TOOLS, 'pics_own_%s.py' % day.replace('-', ''))
    row = (addr, w, h, by, LIC, addr, day, 'own'); why = pf.row_problem(row)
    if why:
        if old is None: os.remove(dst)
        else: open(dst, 'wb').write(old)
        sys.exit('The row would not pass the Atlas\'s own check (%s); nothing was changed.' % why)
    pf.write_pick(f, pid, row)
    L = ledger(repo)
    if by in pf.OWN_BY: L.pop(pid, None)
    else: L[pid] = {k: sent.get(k) for k in ('by', 'terms', 'sha', 'when', 'row', 'key') if sent.get(k) not in (None, '')}
    lp = os.path.join(repo, *FOLDER, LEDGER)
    if L or os.path.exists(lp): json.dump(L, open(lp, 'w', encoding='utf-8'), indent=1, sort_keys=True, ensure_ascii=False)
    return ('Saved %s (%dx%d, %d KB), credited to %s, %s, with nothing else in the file.\n' % (addr, w, h, os.path.getsize(dst) // 1024, by, LIC)
            + 'Row written to %s. Look at the saved copy once more, then publish: the file goes in with  git add -A  on the branch publish.sh makes.' % os.path.relpath(f, W))

def problems(repo):
    """what is wrong in the folder of own photographs: a row with no file, a file with no row, a file that says too much"""
    from PIL import Image
    out = []; folder = os.path.join(repo, *FOLDER); rows = {k: v for k, v in pf.all_pics(TOOLS).items() if v and v[0] and pf.source_of(v) == 'Lost & Hidden Atlas'}
    files = {os.path.basename(f) for f in glob.glob(os.path.join(folder, '*'))} - {LEDGER}; L = ledger(repo)
    for k, v in sorted(rows.items()):
        if v[3] in pf.OWN_BY: continue
        e = L.get(k)
        if not e or e.get('by') != v[3] or e.get('terms') not in TERMS or not re.fullmatch(r'[0-9a-f]{64}', str(e.get('sha') or '')):
            out.append('%s: its photograph is credited to "%s", and %s holds no record that its sender agreed to the terms (only tools/photo_inbox.py take puts a sent photograph in)' % (k, v[3], '/'.join(FOLDER + (LEDGER,))))
    for k, e in sorted(L.items()):
        if set(e) - {'by', 'terms', 'sha', 'when', 'row', 'key'}: out.append('%s: the record of what was sent holds more than it may (%s)' % (k, ', '.join(sorted(set(e) - {'by', 'terms', 'sha', 'when', 'row', 'key'}))))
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
    sent = _arg(a, '--sent')
    try: sent = json.loads(sent) if sent else None
    except ValueError: sys.exit('--sent is the record of what was sent, as JSON (tools/photo_inbox.py take gives it).')
    print(add(repo, a[1], a[2], nobody='--nobody' in a, replace='--replace' in a, by=_arg(a, '--by'), sent=sent, file=_arg(a, '--file')))
