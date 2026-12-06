// "Sign what I send" (the owner, December 5, 2026: "is there some sort of way to have a this was sent from this installation of the app").
// A switch in Settings, off unless the reader turns it on. With it on, what the device sends through the form ends with one bracketed
// mark, a signature made with a key that was made on the device and cannot be taken off it. tools/sigrule.py checks the mark; this test
// walks the whole road: the page signs, Python checks.
// Run it after changing sigInit(), sigTag(), signLink() or shareLinks():  node tools/sign_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const { execFileSync } = require('child_process'); const fs = require('fs'), os = require('os'), path = require('path');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const RULE = path.join(__dirname, 'sigrule.py');
const ENT = { kind: 'entry.1512318193', place: 'entry.1603685238', where: 'entry.1784127289', text: 'entry.245411565', source: 'entry.1131631114', access: 'entry.2120312031', credit: 'entry.623303993' };
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, permissions: ['clipboard-read', 'clipboard-write'] }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(url + '#joliet-iron-works'); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(900);
  // a problem report is the nearest thing with a Send link on every place page
  const problem = async note => { await p.evaluate(() => { const d = document.querySelector('#prob'); if (d && !d.open) document.querySelector('#t-prob').click(); }); await p.waitForTimeout(200);
    await p.check('#prob input[value="The pin is in the wrong spot"]'); await p.fill('#prob-note', note); await p.waitForTimeout(1200);
    return p.evaluate(E => { const a = document.querySelector('#prob a.share-form'); if (!a) return null; const u = new URL(a.href), o = {}; Object.keys(E).forEach(k => { o[k] = u.searchParams.get(E[k]) || ''; }); o.len = Math.max(...[...u.searchParams.values()].map(v => v.length)); return o; }, ENT); };
  let row = await problem('It is across the road');
  ok('to begin with nothing is signed: no reader is given a mark they did not ask for', !!row && !/signed by this phone/.test(row.text), JSON.stringify(row));
  ok('and no key has been made on the device', await p.evaluate(async () => !(await indexedDB.databases()).some(d => /atlas-key/.test(d.name))));
  // Settings
  await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(400);
  ok('Settings has the switch, off', await p.evaluate(() => { const x = document.querySelector('#set-sign'); return !!x && !x.checked && !document.querySelector('#sign-copy'); }));
  await p.evaluate(() => { const x = document.querySelector('#set-sign'); x.closest('details').open = true; x.click(); }); await p.waitForTimeout(900);
  const key = await p.evaluate(async () => { const k = document.querySelector('#sign-key'), cp = document.querySelector('#sign-copy'); if (!k || !cp) return null; cp.click(); await new Promise(r => setTimeout(r, 300)); return { id: k.textContent.trim(), pub: await navigator.clipboard.readText() }; });
  ok('switched on, it shows the key\'s short name and copies the public half', !!key && /^[0-9a-f]{8}$/.test(key.id) && /^[A-Za-z0-9_-]{87}$/.test(key.pub), JSON.stringify(key));
  const id = execFileSync('python3', [RULE, 'id', key ? key.pub : 'x']).toString().trim();
  ok('the short name is the one the checker works out from the key', !!key && id === key.id, id);
  await p.click('#sheet-x'); await p.waitForTimeout(200);
  await p.goto(url + '#joliet-iron-works'); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(900);
  row = await problem('It is across the road,\n  by the gate');
  ok('with the switch on, what is sent ends with the mark, which carries this device\'s public key', !!row && /\[signed by this phone v2 t=\d+ p=[A-Za-z0-9_-]{87} s=[A-Za-z0-9_-]{86}\]$/.test(row.text) && row.text.indexOf('p=' + key.pub) > 0, JSON.stringify(row));
  ok('and the words are all still there before it', /^Problem: The pin is in the wrong spot\. It is across the road,\s+by the gate \[signed/.test(row.text), row.text);
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'sign-')), keys = path.join(dir, 'keys.txt'); fs.writeFileSync(keys, key.id + ' ' + key.pub + ' the test phone\n');
  const check = r => JSON.parse(execFileSync('python3', [RULE, 'check', keys, JSON.stringify(r)]).toString());
  let got = check(row);
  ok('the checker knows the row for the listed phone\'s', got.ok === true && got.who === 'the test phone' && got.k === key.id, JSON.stringify(got));
  got = check(Object.assign({}, row, { kind: 'A visit report', source: 'I was there', access: 'View from the public way', text: 'I typed more on the form. ' + row.text }));
  ok('and still does when the sender chose and filled in the form\'s other answers by hand (what broke the owner\'s first two rows)', got.ok === true, JSON.stringify(got));
  got = check(Object.assign({}, row, { text: row.text.replace(/\s+/g, ' ') }));
  ok('and still does when the form has tidied the spaces and line breaks', got.ok === true, JSON.stringify(got));
  got = check(Object.assign({}, row, { place: row.place.replace('Joliet', 'Juliet') }));
  ok('a row whose place was changed after signing is refused', got.ok === false && got.tag === true, JSON.stringify(got));
  // a long report: the mark must survive the form's limit
  row = await problem('long '.repeat(400));
  ok('a long report is cut to make room, and the mark is whole', row.len <= 1500 && /s=[A-Za-z0-9_-]{86}\]$/.test(row.text) && check(row).ok === true, row.len + ' ' + row.text.slice(-60));
  // the key
  const kept = await p.evaluate(async () => { const db = await new Promise((res, rej) => { const r = indexedDB.open('lost-hidden-atlas-key'); r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error); });
    const pair = await new Promise((res, rej) => { const q = db.transaction('k').objectStore('k').get('pair'); q.onsuccess = () => res(q.result); q.onerror = () => rej(q.error); });
    let out = 'kept'; try { await crypto.subtle.exportKey('jwk', pair.privateKey); out = 'LEAKED'; } catch (e) {}
    return { out: out, ls: JSON.stringify(localStorage).length, inLs: /"d":|privateKey/.test(JSON.stringify(localStorage)) }; });
  ok('the private half cannot be taken off the device, and is in no backup', kept.out === 'kept' && !kept.inLs, JSON.stringify(kept));
  await p.reload(); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(900);
  row = await problem('Again');
  ok('after the app is closed and opened the same key signs', !!row && row.text.indexOf('p=' + key.pub) > 0 && check(row).ok === true, row && row.text.slice(-130));
  ok('no name is sent until one is saved', !row.credit, row.credit);
  // a name to credit, saved once in Settings
  await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(400);
  await p.evaluate(() => { const x = document.querySelector('#set-credit'); x.closest('details').open = true; }); await p.fill('#set-credit', 'Test Walker'); await p.locator('#set-credit').blur(); await p.waitForTimeout(300); await p.click('#sheet-x');
  await p.reload(); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(900);
  row = await problem('With a name');
  ok('a name saved in Settings is filled into the form\'s "Name to credit?" every time', row.credit === 'Test Walker' && check(row).ok === true, JSON.stringify(row.credit));
  // switched off again
  await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(400);
  await p.evaluate(() => { const x = document.querySelector('#set-sign'); x.closest('details').open = true; x.click(); }); await p.waitForTimeout(300); await p.click('#sheet-x');
  await p.reload(); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(900);
  row = await problem('Off now');
  ok('switched off, nothing is signed again', !!row && !/signed by this phone/.test(row.text), row && row.text);
  ok('no script errors', errs.length === 0, errs.join(' | ').slice(0, 300));
  await b.close(); console.log(fails.length ? fails.length + ' FAILED' : 'sign test passed'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
