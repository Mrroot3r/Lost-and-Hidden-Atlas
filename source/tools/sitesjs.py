"""Where the hosted page's place data is, and how to read and write it.

Until January 2027 the hosted page (index.html) held the places itself, in a data block: <script type="application/json"
id="d-sites">. The block is still there and app.js still reads it, but on the hosted copy it is empty in the page and filled by a
script beside the page, data/sites.js (the owner, January 2, 2027, of a second sooner on a phone: "I think we should do that").
The file is one statement,

    document.getElementById("d-sites").textContent="<the data, as JSON, written as a string>";

so a browser reads it as a script, and anything else reads it by taking what is between the first "=" and the last ";" as a
JSON string (unwrap). Every tool and test that wants the built page's data asks here and not the page: text(), read(), stamp().
The JavaScript twin is tools/sitesjs.js; boot.js, in the Android app, does the same two-line unwrap. Test: tools/sitesfile_test.py.

The single-file copies (dist/Lost-and-Hidden-Atlas.html, dist/atlas-artifact.html) still hold their data in the block.
"""
import json, os, re
FILE = 'data/sites.js'
HEAD = 'document.getElementById("d-sites").textContent='
FORM = 3          # version.json's "form": which way the hosted copy gives out its places (boot.js takes newer places only from its own)

def wrap(text):
    """the file's content for this data text. U+2028 and U+2029 are written as escapes: a WebView older than 2019 takes them,
    raw, for the end of a line, and a line cannot end inside a string."""
    return HEAD + json.dumps(text, ensure_ascii=False).replace('\u2028', '\\u2028').replace('\u2029', '\\u2029') + ';\n'

def unwrap(js):
    """the data text out of the file's content"""
    z = js.rfind(';')
    if not js.startswith(HEAD) or z < len(HEAD): raise ValueError('this is not the Atlas\'s data/sites.js')
    return json.loads(js[len(HEAD):z])

def from_page(html):
    """the data text out of a page that holds it (a single-file copy, or a hosted page built before January 2027); '' when it holds none"""
    m = re.search(r'<script type="application/json" id="d-sites">(.*?)</script>', html, re.S)
    return m.group(1).replace('<\\/', '</') if m else ''

def text(web):
    """the data text of the built site in this folder: from data/sites.js, or from the page of an older build"""
    f = os.path.join(web, *FILE.split('/'))
    if os.path.exists(f): return unwrap(open(f, encoding='utf-8').read())
    p = os.path.join(web, 'index.html')
    return from_page(open(p, encoding='utf-8').read()) if os.path.exists(p) else ''

def read(web):
    """the built site's data: {'sites': [...], 'v': the build's stamp, ...}; {} when the folder holds no built site"""
    t = text(web)
    return json.loads(t) if t else {}

def stamp(web):
    """the build's stamp, from version.json: "stamp" now, "w" for a build of the first days of January 2027, "v" before that"""
    j = json.load(open(os.path.join(web, 'version.json'), encoding='utf-8'))
    return str(j.get('stamp') or (j.get('w') if j.get('w') not in (None, '', '0') else '') or j.get('v') or '')
