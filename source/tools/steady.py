"""Small things that keep sessions, and helpers inside one session, from tripping over each other in one workspace.

key(kf)       the four letters that name this workspace's own answer file (built_<letters>.py, facts_<letters>.py and the
              like), kept in key file kf and made the first time. Helpers working side by side in ONE workspace would all
              get the same letters and so write one file between them, each rewriting it whole: the last to finish wins
              and the others' rows are lost. A helper is given a name of its own,
                  ATLAS_HELPER=h2 python3 tools/built.py set ...
              (1 to 12 small letters or digits), and every tool then keeps a second set of key files for that name, so
              each helper writes files of its own. With no name set nothing changes.
dump(o,path)  json.dump to a file beside the real one, then put it in place in one step, so a tool reading the file
              while a build writes it reads the old file or the new one and never half of one.
vanished(e)   is this error a place list (data_*.py, facts_*.py ...) that was there when the folder was listed and gone
              when it was opened? build_sites.py starts once more by itself when it is; anything else is a real fault.

The test is tools/steady_test.py."""
import os,re,json,random,tempfile
LETTERS='abcdefghjkmnpqrstvwxyz'
def helper():
    h=os.environ.get('ATLAS_HELPER','')
    if h=='': return ''
    if not re.fullmatch(r'[a-z0-9]{1,12}',h): raise SystemExit('ATLAS_HELPER=%r will not do: give 1 to 12 small letters or digits, such as h2. It names one helper, so that its rows go in files of its own.'%h)
    return h
def key(kf):
    h=helper(); kf=kf+('.'+h if h else '')
    if not os.path.exists(kf):
        try:
            k=''.join(random.SystemRandom().choice(LETTERS) for _ in range(4))
            with open(kf,'x') as f: f.write(k)      # 'x': of several asking at once, one writes and the rest read what it wrote
            import sys; print("(The letters '%s' were drawn for this workspace's own answer files and are kept in %s. They need not match your batch's letters: do not rename a file that carries them, it goes out with your pull request as it is.)"%(k,os.path.basename(kf)),file=sys.stderr)
        except FileExistsError: pass
    for _ in range(50):
        k=open(kf).read().strip()
        if k: return k
        import time; time.sleep(0.02)      # another asker has made the file and not yet written its letters
    raise SystemExit('the key file %s is empty: delete it and run again'%kf)
def dump(o,path,**kw):
    d=os.path.dirname(os.path.abspath(path)); fd,tmp=tempfile.mkstemp(dir=d,prefix='.'+os.path.basename(path)+'.',suffix='.part')
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f: json.dump(o,f,**kw)
        os.replace(tmp,path)
    except BaseException:
        try: os.unlink(tmp)
        except OSError: pass
        raise
LIST=re.compile(r'\b(?:data|facts|built|bricks|archs|stones|legos|hours|pics|lead|checked)_[a-z0-9_]+')
def vanished(e):
    if isinstance(e,ModuleNotFoundError): return bool(LIST.fullmatch(str(getattr(e,'name','') or '')))
    if isinstance(e,FileNotFoundError): return bool(LIST.fullmatch(os.path.basename(str(e.filename or ''))[:-3])) and str(e.filename).endswith('.py')
    return False
