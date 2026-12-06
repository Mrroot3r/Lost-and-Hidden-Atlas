#!/usr/bin/env node
/* Test of the photo receiver (source/receiver/photos.gs), the Google Apps Script that takes a photo sent from "Add your photo".
     cd <repository> && node <tools>/receiver_test.js        (Google is not asked: its services are stood in for below)
   The script runs in the owner's Google account, where no test can reach it, so this runs the same file against stand-ins for the
   sheet, the Drive folder and the rest. It checks what the script decides (what it takes, refuses and writes down), not Google. */
const fs = require('fs'), path = require('path'), vm = require('vm'), crypto = require('crypto');
const FILE = [process.argv.find(a => /photos\.gs$/.test(a)), path.join(process.cwd(), 'source/receiver/photos.gs'), path.join(__dirname, '..', 'receiver', 'photos.gs')].find(f => f && fs.existsSync(f));
if (!FILE) { console.log('FAIL the receiver script was not found (source/receiver/photos.gs)'); process.exit(1); }
const SRC = fs.readFileSync(FILE, 'utf8');
let fails = 0; const ok = (name, cond, extra) => { console.log((cond ? 'ok   ' : 'FAIL ') + name + (cond ? '' : '  ' + String(extra === undefined ? '' : extra).slice(0, 500))); if (!cond) fails++; };

function world() {
  const W = { tabs: {}, files: [], folders: [], props: {}, now: new Date('2026-12-06T22:00:00Z'), shared: 0, locks: 0 };
  const signed = buf => Array.from(buf).map(b => b > 127 ? b - 256 : b);
  const tab = name => { const rows = []; return { name, rows, getLastRow: () => rows.length, appendRow: r => { rows.push(r.slice()); },
    getRange: (r, c, n, m) => ({ getValues: () => rows.slice(r - 1, r - 1 + n).map(x => x.slice(c - 1, c - 1 + (m || 1))), setFontWeight: () => {} }), setFrozenRows: () => {} }; };
  const ss = { getSheetByName: n => W.tabs[n] || null, insertSheet: n => (W.tabs[n] = tab(n)) };
  const mk = (f, blob) => { const x = { id: 'file' + (W.files.length + W.texts.length + 1), blob, desc: '', folder: f ? f.id : 'elsewhere', trashed: false, getId: () => x.id, getName: () => blob.name, setDescription: d => { x.desc = d; return x; }, setSharing: () => { W.shared++; return x; },
    getParents: () => { let done = false; return { hasNext: () => !done, next: () => { done = true; return { getId: () => x.folder }; } }; }, getBlob: () => ({ getBytes: () => blob.bytes }), setTrashed: t => { x.trashed = !!t; return x; }, isTrashed: () => x.trashed }; return x; };
  const folder = name => { const f = { id: 'folder' + (W.folders.length + 1), name, getId: () => f.id,
    createFile: (a, content, mime) => { if (typeof a === 'string') { const x = mk(f, { name: a, text: content, type: mime, bytes: [] }); W.texts.push(x); return x; } const x = mk(f, a); W.files.push(x); return x; } }; W.folders.push(f); return f; };
  W.texts = []; W.outside = () => { const x = mk(null, { name: 'private.jpg', bytes: [1, 2, 3], type: 'image/jpeg' }); W.files.push(x); return x; };
  const G = {
    SpreadsheetApp: { getActiveSpreadsheet: () => ss, openById: () => ss },
    DriveApp: { createFolder: n => folder(n), getFolderById: id => { const f = W.folders.find(x => x.id === id); if (!f) throw new Error('no such folder'); return f; },
      getFileById: id => { const x = W.files.concat(W.texts).find(q => q.id === id); if (!x) throw new Error('no such file'); return x; } },
    PropertiesService: { getScriptProperties: () => ({ getProperty: k => (k in W.props ? W.props[k] : null), setProperty: (k, v) => { W.props[k] = String(v); }, deleteProperty: k => { delete W.props[k]; }, getKeys: () => Object.keys(W.props) }) },
    LockService: { getScriptLock: () => ({ waitLock: () => { W.locks++; }, releaseLock: () => {} }) },
    ContentService: { MimeType: { JSON: 'json' }, createTextOutput: t => { const o = { text: t, mime: '', setMimeType: m => { o.mime = m; return o; } }; return o; } },
    Utilities: { DigestAlgorithm: { SHA_256: 'sha256' },
      base64Decode: s => { if (typeof s !== 'string' || /[^A-Za-z0-9+/=]/.test(s)) throw new Error('not base64'); return signed(Buffer.from(s, 'base64')); },
      computeDigest: (a, bytes) => signed(crypto.createHash('sha256').update(Buffer.from(bytes.map(b => b & 255))).digest()),
      newBlob: (bytes, type, name) => ({ bytes, type, name }),
      base64Encode: bytes => Buffer.from(bytes.map(b => b & 255)).toString('base64'), getUuid: () => crypto.randomUUID(),
      formatDate: (d, tz, f) => { const z = d.toISOString(); return f === 'yyyyMMdd' ? z.slice(0, 10).replace(/-/g, '') : f === 'yyyy-MM-dd' ? z.slice(0, 10) : z.slice(0, 19) + 'Z'; } },
    Date: class extends Date { constructor(...a) { if (a.length) super(...a); else super(W.now.getTime()); } static now() { return W.now.getTime(); } },
    JSON, Math, String, Number, Array, Object, RegExp, isFinite, parseInt, parseFloat, console };
  vm.createContext(G); vm.runInContext(SRC, G, { filename: 'photos.gs' });
  W.post = body => JSON.parse(G.doPost({ postData: { contents: typeof body === 'string' ? body : JSON.stringify(body), type: 'text/plain' } }).text);
  W.get = () => JSON.parse(G.doGet({ parameter: {} }).text); W.G = G; return W;
}
// a small real JPEG header followed by filler: the script looks at the first bytes and the size, never inside the picture
const jpeg = (n, salt) => Buffer.concat([Buffer.from([0xFF, 0xD8, 0xFF, 0xE0, 0, 16, 0x4A, 0x46, 0x49, 0x46, 0]), crypto.createHash('sha256').update('x' + (salt || 0)).digest(), Buffer.alloc(Math.max(0, (n || 60000) - 43), 7)]);
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
const plain = v => String(v).replace(/^'/, '');      // words are written with an apostrophe before them, which a sheet does not show
const KEY = 'BH0K9nsDB8JoIaVNohUt27jH_BiEqeftAKPvUSz0SDDuX-HmKYht5kpSPxnnxP7yx9g_tqlDUiyaaNDU8LUDOI0', SIG = 'A'.repeat(86);
const good = (over, pic) => Object.assign({ v: 1, place: 'joliet-iron-works', name: 'Joliet Iron Works', lat: 41.5383, lon: -88.0811, credit: 'A Reader', terms: 'p1', app: '0.1.292', img: (pic || jpeg()).toString('base64') }, over || {});

{ const W = world(), g = W.get();
  ok('opened in a browser it says what it is, and that it is ready', g.ok === true && /photo receiver/i.test(g.what || '') && g.ready === true, JSON.stringify(g));
  ok('and that first visit makes the Photos tab, with its headings, and the private folder', W.tabs.Photos && W.tabs.Photos.rows.length === 1 && W.tabs.Photos.rows[0][0] === 'When (UTC)' && W.folders.length === 1 && W.folders[0].name === 'Atlas photo inbox', JSON.stringify([Object.keys(W.tabs), W.folders.map(f => f.name)])); }

{ const W = world(), pic = jpeg(60000, 1), r = W.post(good({ p: KEY, s: SIG, t: 29422000 }, pic)), rows = W.tabs.Photos.rows, row = rows[1] || [], H = rows[0] || [], col = n => row[H.indexOf(n)];
  ok('a photo for a place is taken: the answer is ok', r.ok === true && !r.dup && typeof r.id === 'string' && r.id.length >= 8, JSON.stringify(r));
  ok('the picture is saved in the folder, byte for byte, as a JPEG named for its day, its place and its own hash', W.files.length === 1 && W.files[0].folder === W.folders[0].id && sha(Buffer.from(W.files[0].blob.bytes.map(b => b & 255))) === sha(pic) && W.files[0].blob.type === 'image/jpeg' && W.files[0].blob.name === '2026-12-06_joliet-iron-works_' + sha(pic).slice(0, 12) + '.jpg', JSON.stringify(W.files.map(f => f.blob.name)));
  ok('one row is written: when, the place, its name, where, the credit, the terms agreed to, the app, the size, the hash, the file, the key and its signature',
    rows.length === 2 && col('When (UTC)') === '2026-12-06T22:00:00Z' && col('Place id') === 'joliet-iron-works' && col('Name') === "'Joliet Iron Works" && col('Lat') === 41.5383 && col('Lon') === -88.0811 && col('Credit') === "'A Reader" && col('Terms') === 'p1' && col('App') === '0.1.292' && col('Bytes') === pic.length && col('SHA-256') === sha(pic) && col('Drive file') === W.files[0].id && col('Key') === KEY && col('Sig') === SIG && col('T') === 29422000, JSON.stringify(row));
  ok('the file is never shared, and the answer gives no link to it', W.shared === 0 && !/setSharing|getUrl|getDownloadUrl/.test(SRC) && !/http/.test(JSON.stringify(r)), JSON.stringify(r));
  ok('writing the row waits its turn (a lock), so two photos at once do not collide', W.locks >= 1);
  const again = W.post(good({ p: KEY, s: SIG, t: 29422000 }, pic));
  ok('the same photo sent twice is kept once, and the second answer is still ok', again.ok === true && again.dup === true && W.files.length === 1 && rows.length === 2, JSON.stringify(again)); }

{ const W = world(), r = W.post(good({ place: '', name: 'Old tree by the house', lat: 42.65, lon: -73.76 }));
  const row = W.tabs.Photos.rows[1] || [];
  ok('a photo for a pin of the sender\'s own (no place id) is taken by its position', r.ok === true && row[1] === '' && row[3] === 42.65 && row[4] === -73.76 && /_pin_/.test(W.files[0].blob.name), JSON.stringify([r, row]));
  const none = W.post(good({ place: '', lat: null, lon: null }, jpeg(60000, 2)));
  ok('with neither a place nor a position it is refused', none.ok === false && none.why === 'where' && W.files.length === 1, JSON.stringify(none)); }

{ const W = world();
  const png = W.post(good({ img: Buffer.concat([Buffer.from([0x89, 0x50, 0x4E, 0x47]), Buffer.alloc(5000, 1)]).toString('base64') }));
  ok('a file that is not a JPEG is refused', png.ok === false && png.why === 'picture', JSON.stringify(png));
  const big = W.post(good({}, jpeg(2100000, 3)));
  ok('a picture over two megabytes is refused (the app sends a few hundred kilobytes)', big.ok === false && big.why === 'size', JSON.stringify(big));
  const tiny = W.post(good({}, jpeg(300, 4)));
  ok('and one too small to be a photograph', tiny.ok === false && tiny.why === 'size', JSON.stringify(tiny));
  const noterms = W.post(good({ terms: '' }, jpeg(60000, 5))), oldterms = W.post(good({ terms: 'zz' }, jpeg(60000, 5)));
  ok('without the licence terms agreed to, or with terms it does not know, it is refused', noterms.ok === false && noterms.why === 'terms' && oldterms.ok === false && oldterms.why === 'terms', JSON.stringify([noterms, oldterms]));
  const badid = W.post(good({ place: '=HYPERLINK("http://x")' }, jpeg(60000, 6)));
  ok('a place id that is not shaped like one is refused', badid.ok === false && badid.why === 'place', JSON.stringify(badid));
  ok('none of those saved a file or wrote a row', W.files.length === 0 && (!W.tabs.Photos || W.tabs.Photos.rows.length <= 1), JSON.stringify([W.files.length, W.tabs.Photos && W.tabs.Photos.rows.length]));
  const junk = W.post('this is not json'), empty = W.G.doPost({}), wrongv = W.post(good({ v: 7 }, jpeg(60000, 7)));
  ok('words that are not a photo get a plain no, never an error page', junk.ok === false && JSON.parse(empty.text).ok === false && wrongv.ok === false, JSON.stringify([junk, empty.text, wrongv])); }

{ const W = world(), r = W.post(good({ name: '=IMPORTXML("http://evil","//a")', credit: '+cmd|calc\n\tSecond line   here', app: '<script>', p: 'not a key', s: 'x', t: 'soon' }, jpeg(60000, 8))), row = W.tabs.Photos.rows[1] || [];
  ok('words that a spreadsheet would run as a formula are written as plain words', r.ok === true && /^'IMPORTXML/.test(row[2]) && /^'cmd/.test(row[5]), JSON.stringify(row));
  ok('line breaks and runs of spaces are closed up, and long words are cut', plain(row[5]) === 'cmd|calc Second line here' && W.post(good({ name: 'N'.repeat(500) }, jpeg(60000, 9))).ok && W.tabs.Photos.rows[2][2].length <= 121, JSON.stringify([row[5], (W.tabs.Photos.rows[2] || [])[2]]));
  ok('a key, signature or app number that is not shaped like one is left out, and the photo is still taken', row[7] === '' && row[11] === '' && row[12] === '' && row[13] === '', JSON.stringify(row)); }

{ const W = world(), dash = '-' + 'B'.repeat(85), r = W.post(good({ p: KEY, s: dash, t: 29422000 }, jpeg(60000, 10))), row = W.tabs.Photos.rows[1] || [];
  ok('a signature that happens to begin with a minus sign is written so a spreadsheet takes it as words, not as a sum', r.ok === true && row[13] === "'" + dash, JSON.stringify(row[13])); }

{ const W = world(); let last = null, n = 0;
  for (let i = 0; i < 305; i++) { last = W.post(good({}, jpeg(3000, 100 + i))); if (last.ok) n++; }
  ok('it takes 300 photos in a day and then says it is full, in words a person can read', n === 300 && last.ok === false && last.why === 'full' && /tomorrow/i.test(last.say || ''), JSON.stringify([n, last]));
  W.now = new Date('2026-12-07T00:05:00Z'); const next = W.post(good({}, jpeg(3000, 999)));
  ok('and takes them again the next day', next.ok === true, JSON.stringify(next));
  ok('yesterday\'s count is not kept', Object.keys(W.props).filter(k => /^n\d{8}$/.test(k)).length === 1, JSON.stringify(Object.keys(W.props))); }

// the maintainer's side: the Drive connector hands a file over only as a block of text far too long to use, so the script itself gives a
// session the rows and a picture, to whoever holds the review key. The key is made by the script and kept in a text file in the same
// private folder, where only the owner's own Drive can read it.
{ const W = world(); W.get(); const keyfile = W.texts.find(x => x.blob.name === 'Atlas photo review key.txt'), key = keyfile ? keyfile.blob.text : '';
  ok('the first visit makes a review key: a text file in the private folder, long enough not to be guessed', !!keyfile && keyfile.folder === W.folders[0].id && /^[A-Za-z0-9]{40,}$/.test(key) && W.props.review === key, JSON.stringify([!!keyfile, key.length]));
  ok('the answer to a visit never gives the key', key.length > 0 && JSON.stringify(W.get()).indexOf(key) < 0);
  W.get(); ok('and a second visit makes no second key', W.texts.length === 1);
  const pic = jpeg(60000, 50), r = W.post(good({ credit: 'A Reader' }, pic));
  ok('nor does the answer to a photo', r.ok === true && JSON.stringify(r).indexOf(key) < 0);
  const nokey = W.post({ v: 1, do: 'list' }), wrong = W.post({ v: 1, do: 'list', key: 'x'.repeat(48) }), fwrong = W.post({ v: 1, do: 'fetch', file: W.files[0].id, key: 'nope' }), dwrong = W.post({ v: 1, do: 'drop', file: W.files[0].id, key: '' });
  ok('without the key nothing is listed, fetched or dropped', nokey.ok === false && nokey.why === 'key' && wrong.ok === false && fwrong.ok === false && dwrong.ok === false && !W.files[0].trashed && !('b64' in fwrong) && !('rows' in wrong), JSON.stringify([nokey, wrong, fwrong, dwrong]));
  const list = W.post({ v: 1, do: 'list', key: key });
  ok('with it, the rows are listed with their headings and their row numbers', list.ok === true && list.cols.join() === W.tabs.Photos.rows[0].join() && list.rows.length === 1 && list.rows[0].n === 2 && plain(list.rows[0].v[list.cols.indexOf('Credit')]) === 'A Reader' && list.rows[0].v[list.cols.indexOf('SHA-256')] === sha(pic), JSON.stringify(list).slice(0, 400));
  const f = W.post({ v: 1, do: 'fetch', file: W.files[0].id, key: key });
  ok('and a picture is handed over, byte for byte', f.ok === true && sha(Buffer.from(f.b64, 'base64')) === sha(pic) && /\.jpg$/.test(f.name), JSON.stringify(Object.assign({}, f, { b64: (f.b64 || '').length })));
  const out = W.outside(), fo = W.post({ v: 1, do: 'fetch', file: out.id, key: key }), dout = W.post({ v: 1, do: 'drop', file: out.id, key: key }), ft = W.post({ v: 1, do: 'fetch', file: keyfile.id, key: key });
  ok('but only a picture from the photo folder: no other file of the owner\'s Drive, and not the key file', fo.ok === false && fo.why === 'file' && dout.ok === false && !out.trashed && ft.ok === false, JSON.stringify([fo, dout, ft]));
  const d = W.post({ v: 1, do: 'drop', file: W.files[0].id, key: key }), after = W.post({ v: 1, do: 'fetch', file: W.files[0].id, key: key });
  ok('a picture that has been dealt with is put in the bin, and is then not handed over', d.ok === true && W.files[0].trashed && after.ok === false && after.why === 'file', JSON.stringify([d, after]));
  ok('the row stays: it is the record of who sent what, and on which terms', W.tabs.Photos.rows.length === 2); }

{ const W = world(), r = W.post(good({ name: '1850', credit: '12/6' }, jpeg(60000, 60))), row = W.tabs.Photos.rows[1] || [];
  ok('a name a spreadsheet would read as a number or a date is written so it stays words, and no name stays empty', r.ok === true && row[2] === "'1850" && row[5] === "'12/6" && W.post(good({ name: 'March 5', credit: '' }, jpeg(60000, 61))).ok && W.tabs.Photos.rows[2][2] === "'March 5" && W.tabs.Photos.rows[2][5] === '', JSON.stringify([row[2], row[5], W.tabs.Photos.rows[2]])); }

ok('the script names no person, address or secret', !/@[a-z0-9-]+\.[a-z]{2,}|password/i.test(SRC));
console.log(fails ? fails + ' FAILED' : 'receiver test passed'); process.exit(fails ? 1 : 0);
