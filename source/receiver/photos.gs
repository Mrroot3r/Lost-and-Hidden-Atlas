/* Lost & Hidden Atlas: the photo receiver.

   A Google Apps Script web app. "Add your photo" in the Atlas sends one photograph at a time here; this saves the picture in a
   private folder of the owner's Google Drive and writes one row about it on the "Photos" tab of the Atlas's answer sheet. Nothing
   it takes is shown anywhere: a person looks at each photo before it goes on the Atlas (GUIDE.md section 15, "Photos people send").

   It is deployed once by the owner (Deploy, New deployment, Web app; Execute as: Me; Who has access: Anyone). The copy in the
   repository is the one to edit: after a change the owner pastes it over the old one and deploys a new version.
   Test: tools/receiver_test.js runs this same file against stand-ins for Google's services.

   What it will not do: share a file, hand back a link to one, take more than DAY_MAX photos a day, or keep anything about the
   sender except what the row shows (no address, no account: Google gives a web app neither).

   The maintainer's side. A session cannot take a picture out of Drive in a usable form, so this script hands the rows and a
   picture to whoever sends the review key with the asking (do: 'list', 'fetch', 'drop'). The script makes that key itself and
   writes it to a text file, "Atlas photo review key.txt", in the same private folder: only the owner's own Drive can read it,
   and it is never written anywhere else (CLAUDE.md). To change the key, run newReviewKey() from this editor. */

var SHEET_ID = '1L_-8TPkMWUB1lA-bdxLySLpymg7i4LwNlWQTORR03C8';   /* the Atlas's answer sheet (tools/inbox.py reads the same one) */
var TAB = 'Photos', FOLDER = 'Atlas photo inbox';
var MAX_BYTES = 2000000, MIN_BYTES = 2000, DAY_MAX = 300;
var TERMS = ['p1'];                                              /* the versions of the photo terms the Atlas has had (LICENSE.md) */
var COLS = ['When (UTC)', 'Place id', 'Name', 'Lat', 'Lon', 'Credit', 'Terms', 'App', 'Bytes', 'SHA-256', 'Drive file', 'Key', 'T', 'Sig'];

function doGet(e) {
  try { tab_(); folder_(); key_(); return out_({ ok: true, what: 'Lost & Hidden Atlas photo receiver', v: 1, ready: true }); }
  catch (err) { return out_({ ok: true, what: 'Lost & Hidden Atlas photo receiver', v: 1, ready: false, why: String(err && err.message || err).slice(0, 200) }); }
}

function doPost(e) {
  var o;
  try { o = JSON.parse(e.postData.contents); } catch (err) { return out_({ ok: false, why: 'words', say: 'That was not a photo from the Atlas.' }); }
  try { return out_(o && o.v === 1 && o.do ? review_(o) : take_(o)); }
  catch (err) { return out_({ ok: false, why: 'error', say: 'The Atlas could not save that photo just now. Try again later.' }); }
}

function take_(o) {
  if (!o || o.v !== 1 || typeof o.img !== 'string') return no_('words', 'That was not a photo from the Atlas.');
  if (TERMS.indexOf(String(o.terms || '')) < 0) return no_('terms', 'The photo came without the licence terms agreed to.');
  var place = String(o.place || '');
  if (place && !/^[a-z0-9][a-z0-9-]{0,99}$/.test(place)) return no_('place', 'That place is not one the Atlas knows.');
  var lat = num_(o.lat, 90), lon = num_(o.lon, 180);
  if (!place && (lat === '' || lon === '')) return no_('where', 'The photo did not say which place it is of.');
  if (o.img.length > Math.ceil(MAX_BYTES * 4 / 3) + 8) return no_('size', 'That photo is too large.');
  var bytes;
  try { bytes = Utilities.base64Decode(o.img); } catch (err) { return no_('picture', 'That file is not a photo the Atlas can read.'); }
  if (bytes.length > MAX_BYTES || bytes.length < MIN_BYTES) return no_('size', bytes.length > MAX_BYTES ? 'That photo is too large.' : 'That file is too small to be a photo.');
  if ((bytes[0] & 255) !== 0xFF || (bytes[1] & 255) !== 0xD8 || (bytes[2] & 255) !== 0xFF) return no_('picture', 'That file is not a photo the Atlas can read.');
  var sha = hex_(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, bytes));
  var key = /^[A-Za-z0-9_-]{80,100}$/.test(String(o.p || '')) ? String(o.p) : '', sig = key && /^[A-Za-z0-9_-]{80,100}$/.test(String(o.s || '')) ? String(o.s) : '';
  var t = sig && typeof o.t === 'number' && isFinite(o.t) && o.t > 0 ? Math.floor(o.t) : '';
  if (!sig || t === '') { key = ''; sig = ''; t = ''; }      /* a key with no signature and minute proves nothing: the photo is taken as unsigned */
  var now = new Date(), day = Utilities.formatDate(now, 'UTC', 'yyyyMMdd');
  var lock = LockService.getScriptLock(); lock.waitLock(25000);
  try {
    var sheet = tab_(), n = sheet.getLastRow();
    if (n > 1) {                                             /* the same picture again: kept once */
      var from = Math.max(2, n - 3000 + 1), seen = sheet.getRange(from, COLS.indexOf('SHA-256') + 1, n - from + 1, 1).getValues();
      for (var i = 0; i < seen.length; i++) if (seen[i][0] === sha) return { ok: true, dup: true, id: sha.slice(0, 12) };
    }
    var P = PropertiesService.getScriptProperties(), ck = 'n' + day, count = parseInt(P.getProperty(ck) || '0', 10) || 0;
    if (count >= DAY_MAX) return no_('full', 'The Atlas has taken all the photos it can for today. Try again tomorrow.');
    var keys = P.getKeys(); for (var k = 0; k < keys.length; k++) if (/^n\d{8}$/.test(keys[k]) && keys[k] !== ck) P.deleteProperty(keys[k]);
    var name = Utilities.formatDate(now, 'UTC', 'yyyy-MM-dd') + '_' + (place || 'pin') + '_' + sha.slice(0, 12) + '.jpg';
    var file = folder_().createFile(Utilities.newBlob(bytes, 'image/jpeg', name));
    var row = { 'When (UTC)': Utilities.formatDate(now, 'UTC', "yyyy-MM-dd'T'HH:mm:ss'Z'"), 'Place id': place, 'Name': text_(o.name, 120), 'Lat': lat, 'Lon': lon, 'Credit': text_(o.credit, 60),
      'Terms': String(o.terms), 'App': /^[0-9A-Za-z][0-9A-Za-z. -]{0,23}$/.test(String(o.app || '')) ? String(o.app) : '', 'Bytes': bytes.length, 'SHA-256': sha, 'Drive file': safe_(file.getId()), 'Key': safe_(key), 'T': t, 'Sig': safe_(sig) };
    file.setDescription(JSON.stringify(row).slice(0, 4000));
    sheet.appendRow(COLS.map(function (c) { return row[c]; }));
    P.setProperty(ck, String(count + 1));
    return { ok: true, id: sha.slice(0, 12) };
  } finally { lock.releaseLock(); }
}

/* what a maintainer's session asks for, with the review key: the rows, one picture, or a picture put in the bin once dealt with */
function review_(o) {
  var key = key_();
  if (typeof o.key !== 'string' || o.key !== key) return no_('key', 'That needs the review key.');
  if (o.do === 'list') {
    var sheet = tab_(), n = sheet.getLastRow(), rows = [];
    if (n > 1) {
      var from = Math.max(2, n - 500 + 1), vals = sheet.getRange(from, 1, n - from + 1, COLS.length).getValues();
      for (var i = 0; i < vals.length; i++) rows.push({ n: from + i, v: vals[i].map(function (c) { return c instanceof Date ? c.toISOString() : c; }) });
    }
    return { ok: true, cols: COLS, rows: rows };
  }
  if (o.do === 'fetch' || o.do === 'drop') {
    var file = inbox_(o.file);
    if (!file) return no_('file', 'There is no such picture in the photo folder.');
    if (o.do === 'drop') { file.setTrashed(true); return { ok: true }; }
    return { ok: true, name: file.getName(), b64: Utilities.base64Encode(file.getBlob().getBytes()) };
  }
  return no_('words', 'That is not something the receiver does.');
}

/* a picture in the photo folder, by its Drive id: nothing else in the owner's Drive is ever handed over or binned */
function inbox_(id) {
  if (!/^[A-Za-z0-9_-]{5,120}$/.test(String(id || ''))) return null;
  try {
    var f = DriveApp.getFileById(String(id));
    if (f.isTrashed() || !/\.jpg$/.test(f.getName())) return null;
    var want = folder_().getId(), P = f.getParents();
    while (P.hasNext()) if (P.next().getId() === want) return f;
  } catch (err) {}
  return null;
}

/* the review key: made once, kept in the script's properties and in a text file in the private folder */
function key_() {
  var P = PropertiesService.getScriptProperties(), k = P.getProperty('review');
  if (k) return k;
  return newReviewKey();
}
function newReviewKey() {
  var k = (Utilities.getUuid() + Utilities.getUuid()).replace(/-/g, '');
  folder_().createFile('Atlas photo review key.txt', k, 'text/plain');
  PropertiesService.getScriptProperties().setProperty('review', k);
  return k;
}

/* the Photos tab of the answer sheet, made with its headings the first time */
function tab_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet() || SpreadsheetApp.openById(SHEET_ID), sheet = ss.getSheetByName(TAB);
  if (!sheet) sheet = ss.insertSheet(TAB);
  if (sheet.getLastRow() < 1) { sheet.appendRow(COLS); try { sheet.setFrozenRows(1); } catch (err) {} }
  return sheet;
}

/* the private folder the pictures go in: made the first time, and found again by the id kept in the script's own properties */
function folder_() {
  var P = PropertiesService.getScriptProperties(), id = P.getProperty('folder');
  if (id) { try { return DriveApp.getFolderById(id); } catch (err) {} }
  var f = DriveApp.createFolder(FOLDER); P.setProperty('folder', f.getId()); return f;
}

/* words for a cell: one line, cut, and never beginning with a sign a spreadsheet reads as a formula */
function text_(v, n) {
  var s = String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]+/g, ' ').replace(/\s+/g, ' ').replace(/^[\s=+\-@]+/, '').replace(/\s+$/, '');
  s = s.slice(0, n);
  return s ? "'" + s : s;      /* a leading apostrophe makes a cell plain words: a sheet would otherwise read "1850" as a number and "March 5" as a date. tools/photo_inbox.py takes it off again. */
}
/* a made-up word (an id, a key, a signature): only one that begins with a sign a sheet reads as a sum needs the apostrophe */
function safe_(s) { s = String(s == null ? '' : s); return /^[=+\-@]/.test(s) ? "'" + s : s; }
function num_(v, max) { return typeof v === 'number' && isFinite(v) && Math.abs(v) <= max ? Math.round(v * 1e6) / 1e6 : ''; }
function hex_(bytes) { var s = ''; for (var i = 0; i < bytes.length; i++) { var b = (bytes[i] & 255).toString(16); s += b.length < 2 ? '0' + b : b; } return s; }
function no_(why, say) { return { ok: false, why: why, say: say }; }
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
