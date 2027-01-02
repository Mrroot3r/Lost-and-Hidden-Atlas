/* Where the hosted page's place data is, and how to read it: the JavaScript twin of tools/sitesjs.py, which says why.
   data/sites.js is one statement, document.getElementById("d-sites").textContent="<the data, as JSON, written as a string>";
   Tests that want the built site's data ask here, not the page. */
const fs = require('fs'), path = require('path');
const FILE = 'data/sites.js', HEAD = 'document.getElementById("d-sites").textContent=', FORM = 3;
function wrap(text) { return HEAD + JSON.stringify(text).replace(/\u2028/g, '\\u2028').replace(/\u2029/g, '\\u2029') + ';\n'; }
function unwrap(js) { const z = js.lastIndexOf(';'); if (js.indexOf(HEAD) !== 0 || z < HEAD.length) throw new Error('this is not the Atlas\'s data/sites.js'); return JSON.parse(js.slice(HEAD.length, z)); }
function fromPage(html) { const m = /<script type="application\/json" id="d-sites">([\s\S]*?)<\/script>/.exec(html); return m ? m[1].replace(/<\\\//g, '</') : ''; }
/* the data text of the built site in this folder: from data/sites.js, or from the page of an older build */
function text(dir) { const f = path.join(dir, 'data', 'sites.js'); if (fs.existsSync(f)) return unwrap(fs.readFileSync(f, 'utf8')); const p = path.join(dir, 'index.html'); return fs.existsSync(p) ? fromPage(fs.readFileSync(p, 'utf8')) : ''; }
function read(dir) { const t = text(dir); return t ? JSON.parse(t) : {}; }
/* the build's stamp, from version.json: "stamp" now, "w" for a build of the first days of January 2027, "v" before that */
function stamp(dir) { const j = JSON.parse(fs.readFileSync(path.join(dir, 'version.json'), 'utf8')); return String(j.stamp || (j.w && j.w !== '0' ? j.w : '') || j.v || ''); }
/* the same from a served site: the data text at this address */
async function fetchText(url) { const r = await fetch(new URL('data/sites.js', url)); if (r.ok) return unwrap(await r.text()); return fromPage(await (await fetch(url)).text()); }
module.exports = { FILE, HEAD, FORM, wrap, unwrap, fromPage, text, read, stamp, fetchText };
