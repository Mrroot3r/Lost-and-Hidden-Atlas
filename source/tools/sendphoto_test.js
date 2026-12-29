// "Add your photo" (the owner, December 6, 2026: "I want to be able to have photos from other people and me. It needs to be easy. It
// needs to be like select photo, upload, boom, boom, boom ... as minimal typing as possible").
// On a place page: tap, pick photos in the phone's own picker, tap Send. The first time one tick for the licence; never any typing
// that is not offered as optional. Each photo is made smaller and loses everything but its pixels on the device, then goes to the
// receiver (source/receiver/photos.gs), which this test stands in for. With "Sign what I send" on, each photo is signed, and Python
// checks the signature against the bytes that arrived.
// Run it after changing phBtn(), phBox(), phDraw(), phTap(), phShrink(), phPost() or the receiver's address:  node tools/sendphoto_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const { execFileSync } = require('child_process'); const fs = require('fs'), os = require('os'), path = require('path'), crypto = require('crypto');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const RULE = path.join(__dirname, 'sigrule.py'), TO = 'https://receiver.invalid/photos';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + String(got).slice(0, 600) + ']')); if (!cond) fails.push(what); };
const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'sendph-'));
// three made-up photographs. The first is a wide camera picture turned on its side by its EXIF (orientation 6), with a camera name in it
// that must not leave the device; the others are plain. And one file that is no picture at all.
execFileSync('python3', ['-c', `
import sys
from PIL import Image, ImageDraw
d = sys.argv[1]
def pic(name, w, h, col, exif=None):
    im = Image.new('RGB', (w, h), col); g = ImageDraw.Draw(im)
    for i in range(0, max(w, h), 97): g.line([(i, 0), (w - i // 3, h)], fill=(i % 255, 90, 160), width=5)
    im.save(d + '/' + name, 'JPEG', quality=92, **({'exif': exif} if exif else {}))
ex = Image.Exif(); ex[0x010F] = 'SECRETCAMERA-42.6501'; ex[0x0112] = 6
pic('wide.jpg', 3000, 2000, (120, 140, 90), ex.tobytes()); pic('two.jpg', 1200, 900, (90, 110, 150)); pic('three.jpg', 800, 1000, (150, 100, 90)); pic('four.jpg', 1000, 800, (70, 70, 140))
open(d + '/notes.jpg', 'w').write('this is not a picture at all')
`, dir]);
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  // the stand-in receiver: it keeps what it was sent and answers as told
  const got = []; let answer = () => ({ status: 200, body: { ok: true, id: 'abc123def456' } });
  await c.route(TO, async route => { const r = route.request(); got.push({ method: r.method(), type: r.headers()['content-type'] || '', body: r.postData() || '' }); const a = answer(got.length);
    if (a.abort) return route.abort(); await route.fulfill({ status: a.status, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(a.body) }); });
  const open = async id => { await p.goto(url + '#' + id); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(900); };
  const on = async (id, to) => { await p.evaluate(u => window.__atlasPhotoTo(u), to === undefined ? TO : to);      // the address is read when a place page is drawn: open another place, then this one
    await p.evaluate(i => { location.hash = '#' + window.__atlasNM.sites().find(q => !q.mine && q.id !== i).id; }, id); await p.waitForTimeout(700); await p.evaluate(i => { location.hash = '#' + i; }, id); await p.waitForTimeout(900); };
  const pick = async names => { await p.setInputFiles('#ph-file', names.map(n => path.join(dir, n))); await p.waitForFunction(() => { const x = document.querySelector('#sendph'); return x && !x.querySelector('.ph-wait'); }, null, { timeout: 20000 }); await p.waitForTimeout(200); };
  const box = () => p.evaluate(() => { const x = document.querySelector('#sendph'); if (!x) return null; const s = x.querySelector('#ph-send'), k = x.querySelector('#ph-ok');
    return { thumbs: x.querySelectorAll('.sendph-t img').length, tick: !!k, ticked: !!(k && k.checked), send: s ? s.textContent.trim() : '', off: !!(s && s.disabled), credit: !!x.querySelector('#ph-credit'), says: x.textContent.replace(/\s+/g, ' ').trim(), again: !!x.querySelector('#ph-again') }; });
  const store = () => p.evaluate(() => JSON.parse(localStorage.getItem('lost-hidden-atlas-v1') || '{}'));
  const sent = i => { const o = JSON.parse(got[i].body), bytes = Buffer.from(o.img || '', 'base64'); return { o, bytes }; };
  const dims = b64 => p.evaluate(d => new Promise(res => { const i = new Image(); i.onload = () => res([i.naturalWidth, i.naturalHeight]); i.onerror = () => res(null); i.src = 'data:image/jpeg;base64,' + d; }), b64);

  await open('joliet-iron-works'); await on('joliet-iron-works', '');      // the built site may carry the real receiver's address: this test never sends to it
  ok('with no receiver set up, a place page has no "Add your photo"', await p.locator('#d-addphoto').count() === 0);
  await on('joliet-iron-works');
  const where = await p.evaluate(() => { const a = document.querySelector('#d-addphoto'), m = document.querySelector('#d-morephotos'); return { there: !!a, label: a ? a.textContent.trim() : '', beside: !!(a && m && a.closest('.dmore') && a.closest('.dmore') === m.closest('.dmore')), rows: new Set([...document.querySelectorAll('#d-tabs button')].map(x => Math.round(x.getBoundingClientRect().top))).size, file: (document.querySelector('#ph-file') || {}).accept || '', many: !!(document.querySelector('#ph-file') || {}).multiple }; });
  ok('with one, the page has "Add your photo" beside "More photos", and the block of buttons is no taller', where.there && where.label === 'Add your photo' && where.beside && where.rows <= 3, JSON.stringify(where));
  ok('it opens the phone\'s own picker, for pictures, several at once', where.file === 'image/*' && where.many, JSON.stringify(where));

  // the first time
  await pick(['wide.jpg']);
  let x = await box();
  ok('picking a photo shows it, with one tick to give and a Send button that waits for it', !!x && x.thumbs === 1 && x.tick && !x.ticked && x.off && /^Send 1 photo$/.test(x.send), JSON.stringify(x));
  ok('the tick says, in one line, that the photo is theirs and how it is shared', /I took/.test(x.says) && /CC BY 4\.0/.test(x.says) && /credit/i.test(x.says), x && x.says);
  ok('a name to credit is offered, never demanded', x.credit && /optional/i.test(await p.evaluate(() => (document.querySelector('#ph-credit') || {}).placeholder || '')));
  ok('nothing has been sent yet', got.length === 0);
  await p.check('#ph-ok'); await p.click('#ph-send'); await p.waitForFunction(() => /Sent/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 });
  ok('one tap sends it: one message to the receiver, as plain text so the browser asks no leave first', got.length === 1 && got[0].method === 'POST' && /^text\/plain/.test(got[0].type), JSON.stringify(got.map(g => [g.method, g.type])));
  let s = sent(0);
  ok('it says which place: the id, the name and the position, the terms agreed to, and no name when none was given', s.o.v === 1 && s.o.place === 'joliet-iron-works' && /Joliet Iron Works/.test(s.o.name) && Math.abs(s.o.lat - 41.5) < 1 && Math.abs(s.o.lon + 88) < 1 && s.o.terms === 'p1' && s.o.credit === '' && /^web /.test(s.o.app), JSON.stringify(Object.assign({}, s.o, { img: '...' })));
  const d0 = await dims(s.o.img);
  ok('the picture is a JPEG made smaller on the device: 1600 on its long side, and upright (the camera had it on its side)', s.bytes[0] === 0xFF && s.bytes[1] === 0xD8 && !!d0 && d0[0] === 1067 && d0[1] === 1600 && s.bytes.length < 1500000 && s.bytes.length > 20000, JSON.stringify([d0, s.bytes.length]));
  ok('nothing but pixels leaves: no camera data, no place the photo was taken', s.bytes.indexOf('Exif') < 0 && s.bytes.indexOf('SECRETCAMERA') < 0);
  ok('unsigned, since signing is off unless switched on', !('p' in s.o) && !('s' in s.o), Object.keys(s.o).join());
  x = await box();
  ok('the page says it was sent and that it shows once it has been looked at', /Sent 1 photo/.test(x.says) && /looked at/.test(x.says), x.says);
  let u = await store();
  ok('the tick is remembered, and that a photo was sent for this place', (u.set || {}).photoOk === 'p1' && ((u.sentPh || {})['joliet-iron-works'] || {}).n === 1, JSON.stringify([u.set, u.sentPh]));
  ok('the diary notes it, without the picture', await p.evaluate(() => { const L = window.__atlasDbg.log().filter(l => l[1] === 'photo' && /sent/.test(l[2])); return L.length === 1 && L[0][2].length < 300 && /joliet-iron-works/.test(L[0][2]); }));

  // every time after: pick, send. Two at once, with a name typed once.
  await pick(['two.jpg', 'three.jpg']);
  x = await box();
  ok('the second time there is no tick to give: pick, then Send', x.thumbs === 2 && !x.tick && !x.off && /^Send 2 photos$/.test(x.send), JSON.stringify(x));
  await p.fill('#ph-credit', '  Test   Reader '); await p.click('#ph-send'); await p.waitForFunction(() => /Sent 2/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 });
  ok('two photos go as two messages, each credited to the name', got.length === 3 && sent(1).o.credit === 'Test Reader' && sent(2).o.credit === 'Test Reader' && sent(1).o.img !== sent(2).o.img, JSON.stringify(got.length));
  const d2 = await dims(sent(2).o.img);
  ok('a small photo is not blown up', !!d2 && d2[0] === 800 && d2[1] === 1000, JSON.stringify(d2));
  u = await store();
  ok('the name is kept in Settings, so it is typed once', (u.set || {}).creditName === 'Test Reader' && u.sentPh['joliet-iron-works'].n === 3, JSON.stringify([u.set, u.sentPh]));
  await pick(['four.jpg']); x = await box();
  ok('and after that the name is only stated, with nothing to fill in', !x.credit && /Test Reader/.test(x.says), JSON.stringify(x));

  // the receiver says no, then the connection drops, then it works
  answer = () => ({ status: 200, body: { ok: false, why: 'full', say: 'The Atlas has taken all the photos it can for today. Try again tomorrow.' } });
  await p.click('#ph-send'); await p.waitForFunction(() => !!document.querySelector('#sendph #ph-again'), null, { timeout: 20000 });
  x = await box(); u = await store();
  ok('when the receiver says no, the page gives its words, counts nothing, and offers to try again', /all the photos it can for today/.test(x.says) && x.again && u.sentPh['joliet-iron-works'].n === 3 && !/Sent 1/.test(x.says), JSON.stringify([x, u.sentPh]));
  answer = () => ({ abort: true }); const n0 = got.length;
  await p.click('#ph-again'); await p.waitForTimeout(600); await p.waitForFunction(() => !!document.querySelector('#sendph #ph-again'), null, { timeout: 20000 });
  x = await box();
  ok('with no connection it says so in plain words and still offers to try again', x.again && /could not be sent|No connection/i.test(x.says) && got.length > n0, JSON.stringify(x));
  answer = () => ({ status: 200, body: { ok: true, id: 'x' } });
  await p.click('#ph-again'); await p.waitForFunction(() => /Sent 1 photo/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 });
  u = await store();
  ok('trying again sends it', u.sentPh['joliet-iron-works'].n === 4, JSON.stringify(u.sentPh));
  // the same picture sent a second time is one picture: it goes out (the receiver keeps it once), and the count of what was sent does not grow
  { const g0 = got.length; await p.click('#ph-cancel'); await pick(['two.jpg']); await p.click('#ph-send'); await p.waitForFunction(() => /Sent 1 photo/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 });
    u = await store(); const q = u.sentPh['joliet-iron-works'];
    ok('a picture sent a second time is not counted twice', got.length === g0 + 1 && q.n === 4 && Array.isArray(q.h) && q.h.length === 4 && new Set(q.h).size === 4, JSON.stringify(q)); }

  // ---- a mark on one photo of several (the owner, December 7, 2026: a "sign or plaque" mark, and "make sure it works for multiple
  //      send ... to only mark the one as, because I was often selecting multiple pictures"; and of an odd find at a place: "click the
  //      place, add a photo to the place, and then put the picture on there and mark it as an odd find. And like maybe that should be
  //      the way to do it"). Under each picture in the box: "Sign" (a plaque, a cornerstone, a house number: for reading, not for
  //      showing) and, on a place's page, "Odd find". One or neither, each picture by itself; it goes in front of the name.
  { await p.click('#ph-cancel'); await pick(['wide.jpg', 'two.jpg', 'three.jpg']);
    const marks = () => p.evaluate(() => [...document.querySelectorAll('#sendph .sendph-t')].map(t => { const a = t.querySelector('.phm-sign'), b = t.querySelector('.phm-odd'); return (a ? (a.getAttribute('aria-pressed') === 'true' ? 'S' : 's') : '-') + (b ? (b.getAttribute('aria-pressed') === 'true' ? 'O' : 'o') : '-'); }).join(' '));
    const tap = (i, c) => p.evaluate(([i, c]) => document.querySelectorAll('#sendph .sendph-t')[i].querySelector(c).click(), [i, c]);
    ok('each picture in the box has its own Sign and Odd find marks, none set', await marks() === 'so so so', await marks());
    await tap(1, '.phm-sign'); await tap(2, '.phm-odd');
    ok('a mark is set on the one picture tapped and no other', await marks() === 'so So sO', await marks());
    await tap(2, '.phm-sign'); const m1 = await marks(); await tap(2, '.phm-odd');
    ok('a picture is a sign or an odd find, not both: one mark takes the other off', m1 === 'so So So' && await marks() === 'so So sO', m1 + ' / ' + await marks());
    await p.evaluate(() => document.querySelector('#sendph .sendph-t .sendph-x').click()); await p.waitForTimeout(200);
    ok('leaving a picture out keeps the marks on the others', await marks() === 'So sO', await marks());
    const g1 = got.length; await p.click('#ph-send'); await p.waitForFunction(() => /Sent/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 });
    const a = sent(g1).o, b2 = sent(g1 + 1).o;
    ok('each goes with its mark in front of the place\'s name: "Sign: ..." and "Odd find: ..."', got.length === g1 + 2 && /^Sign: Joliet Iron Works/.test(a.name) && /^Odd find: Joliet Iron Works/.test(b2.name) && a.place === 'joliet-iron-works' && b2.place === 'joliet-iron-works', JSON.stringify([a.name, b2.name, a.place]));
    await p.click('#ph-cancel'); }

  // a file that is no picture
  const n1 = got.length; await pick(['notes.jpg']); x = await box();
  ok('a file that is not a picture is said to be unreadable, and there is nothing to send', !!x && x.thumbs === 0 && /could not be read/i.test(x.says) && (x.send === '' || x.off) && got.length === n1, JSON.stringify(x));

  // signed
  await p.evaluate(() => window.__atlasNM.setPref('sign', true)); await p.waitForTimeout(900);
  const n2 = got.length; await pick(['two.jpg']); await p.click('#ph-send'); await p.waitForFunction(() => /Sent 1 photo/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 });
  s = sent(n2);
  ok('with "Sign what I send" on, the photo carries the device\'s key, the minute and a signature', /^[A-Za-z0-9_-]{87}$/.test(s.o.p || '') && /^[A-Za-z0-9_-]{86}$/.test(s.o.s || '') && typeof s.o.t === 'number' && Math.abs(s.o.t - Date.now() / 60000) < 3, JSON.stringify(Object.assign({}, s.o, { img: '...' })));
  const keys = path.join(dir, 'keys.txt'); fs.writeFileSync(keys, execFileSync('python3', [RULE, 'id', s.o.p || 'x']).toString().trim() + ' ' + s.o.p + ' contributor: Test Reader\n');
  const check = (row) => JSON.parse(execFileSync('python3', [RULE, 'photo', keys, JSON.stringify(row)]).toString());
  const sha = crypto.createHash('sha256').update(s.bytes).digest('hex'), row = { place: s.o.place, lat: s.o.lat, lon: s.o.lon, sha: sha, key: s.o.p, t: s.o.t, sig: s.o.s };
  let v = check(row);
  ok('the checker finds the signature good for the bytes that arrived, and knows whose key it is', v.ok === true && v.who === 'contributor: Test Reader' && v.owner === false, JSON.stringify(v));
  v = check(Object.assign({}, row, { sha: crypto.createHash('sha256').update(Buffer.concat([s.bytes, Buffer.from([0])])).digest('hex') }));
  ok('another picture under the same signature does not pass', v.ok === false && v.tag === true, JSON.stringify(v));
  v = check(Object.assign({}, row, { place: 'some-other-place' }));
  ok('nor the same picture moved to another place', v.ok === false, JSON.stringify(v));
  await p.evaluate(() => window.__atlasNM.setPref('sign', false));

  // a pin of the reader's own
  await p.evaluate(() => { const c = window.__atlasMap.getCenter(); window.__atlasNM.addMine({ id: 'my-tree', mine: true, name: 'Old tree by the house', name2: '', town: '', years: '', reg: '', cat: 'curio', st: 'standing', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: +(c.lat + 0.0131).toFixed(6), lon: +(c.lng + 0.0177).toFixed(6), tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false }); });
  await on('my-tree');
  const mine = await p.evaluate(() => { const a = document.querySelector('#d-addphoto'); return { there: !!a, label: a ? a.textContent.trim() : '', pin: window.__atlasNM.custom().find(q => q.id === 'my-tree') }; });
  ok('a pin of my own has it too, worded as sending', mine.there && /Send a photo/.test(mine.label), JSON.stringify(mine));
  const n3 = got.length; await pick(['three.jpg']); await p.click('#ph-send'); await p.waitForFunction(() => /Sent 1 photo/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 });
  s = sent(n3);
  ok('it goes with the pin\'s name and position and no place id, so it can be matched to the pin when that is sent', s.o.place === '' && s.o.name === 'Old tree by the house' && s.o.lat === mine.pin.lat && s.o.lon === mine.pin.lon, JSON.stringify(Object.assign({}, s.o, { img: '...' })));

  await p.click('#ph-cancel'); await pick(['two.jpg']);
  ok('on a pin of my own a picture can be marked a sign; "Odd find" is the pin\'s own kind, not a mark here', await p.evaluate(() => { const t = document.querySelector('#sendph .sendph-t'); return !!t.querySelector('.phm-sign') && !t.querySelector('.phm-odd'); }));
  await p.click('#ph-cancel');

  // ---- a photo sent from a pin of my own, beside places the Atlas has: the box asks which place it shows (the owner, December 26,
  //      2026: "I was adding them from pins that weren't like attached to buildings ... I took them right in front of the building and
  //      they were on a walk ... there might just need to be a button that's like, click this, attach it to an existing pin. Because
  //      you're not always submitting ones for a building that doesn't exist yet"). Up to three public places within 150 m, the
  //      nearest first with how far each is, and "A place that is not on the Atlas yet". The nearest is chosen to begin with when
  //      it is within 60 m; farther than that, the reader chooses. Sent for a place, the photo carries that place's id, the pin's
  //      own name and the pin's own position, and is no odd find.
  const J = await p.evaluate(() => { const j = window.__atlasNM.sites().find(q => q.id === 'joliet-iron-works'); return { lat: j.lat, lon: j.lon, name: j.name }; });
  const mk = (id, name, dLat) => p.evaluate(([id, name, la, lo]) => { window.__atlasNM.addMine({ id: id, mine: true, auto: true, name: name, name2: '', town: '', years: '', reg: '', cat: 'landmark', st: 'standing', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: la, lon: lo, tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false }); }, [id, name, +(J.lat + dLat).toFixed(6), J.lon]);
  // what the box should offer for a pin: the public places within 150 m, nearest first, three at most
  const want = id => p.evaluate(i => { const m = window.__atlasNM.custom().find(q => q.id === i), k = Math.cos(m.lat * Math.PI / 180);
    return window.__atlasNM.sites().filter(q => !q.mine).map(q => [q.id, Math.hypot((q.lat - m.lat) * 111320, (q.lon - m.lon) * 111320 * k)]).filter(x => x[1] <= 150).sort((a, b) => a[1] - b[1]).slice(0, 3).map(x => [x[0], Math.round(x[1])]); }, id);
  const ofBox = () => p.evaluate(() => { const f = document.querySelector('#sendph #ph-of'); if (!f) return null; const R = [...f.querySelectorAll('input[type=radio]')];
    return { asks: (f.querySelector('legend') || {}).textContent || '', vals: R.map(r => r.value), on: (R.find(r => r.checked) || {}).value, says: R.map(r => r.closest('label').textContent.replace(/\s+/g, ' ').trim()) }; });
  const sendNow = async () => { const n0 = got.length; await p.click('#ph-send'); await p.waitForFunction(() => /Sent 1 photo/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 }); const o = JSON.parse(got[got.length - 1].body || '{}'); return { n: got.length - n0, o: o }; };
  await mk('my-shot', 'Photo spot \u00b7 1:35 PM', 0.00027); await on('my-shot');      // 30 m north of Joliet Iron Works
  const shot = await p.evaluate(() => window.__atlasNM.custom().find(q => q.id === 'my-shot')), W1 = await want('my-shot');
  await pick(['two.jpg']); let F = await ofBox();
  ok('(the made-up pin stands 30 m from Joliet Iron Works, the nearest place)', W1.length >= 1 && W1[0][0] === 'joliet-iron-works' && W1[0][1] >= 25 && W1[0][1] <= 35, JSON.stringify(W1));
  ok('sending a photo from a pin of my own beside places the Atlas has, the box asks which place it shows', !!F && /which place/i.test(F.asks), JSON.stringify(F));
  ok('it lists the places within 150 m, nearest first, three at most, then "not on the Atlas yet"', !!F && JSON.stringify(F.vals) === JSON.stringify(W1.map(x => x[0]).concat([''])) && /Joliet Iron Works/.test(F.says[0]) && /\d+ ?(ft|m)\b/.test(F.says[0]) && /not on the Atlas yet/i.test(F.says[F.says.length - 1]), JSON.stringify(F));
  ok('the nearest is chosen to begin with, being within 60 m', !!F && F.on === 'joliet-iron-works', F && F.on);
  let r = await sendNow();
  ok('sent, it goes for that place, with the pin\'s own name and position, and not as an odd find', r.n === 1 && r.o.place === 'joliet-iron-works' && r.o.name === 'Photo spot \u00b7 1:35 PM' && Math.abs(r.o.lat - shot.lat) < 1e-6 && Math.abs(r.o.lon - shot.lon) < 1e-6, JSON.stringify(Object.assign({}, r.o, { img: '...' })));
  await p.click('#ph-cancel'); await pick(['three.jpg']); await p.check('#sendph #ph-of input[value=""]'); r = await sendNow();
  ok('with "not on the Atlas yet" chosen it goes as the pin\'s own photo, as before', r.n === 1 && r.o.place === '' && r.o.name === 'Photo spot \u00b7 1:35 PM' && Math.abs(r.o.lat - shot.lat) < 1e-6, JSON.stringify(Object.assign({}, r.o, { img: '...' })));
  await p.click('#ph-cancel'); await pick(['two.jpg', 'three.jpg']); await p.check('#sendph #ph-of input[value=""]'); await p.click('#sendph .sendph-t .phm-sign'); await p.waitForTimeout(200); F = await ofBox();
  ok('the choice stays as it was set when a picture is marked', !!F && F.on === '', F && F.on); await p.click('#ph-cancel');
  await mk('my-far', 'Photo spot \u00b7 1:40 PM', 0.0009); await on('my-far'); const W2 = await want('my-far');      // 100 m north
  await pick(['two.jpg']); F = await ofBox();
  ok('100 m from the nearest place the same places are offered, and none is chosen for the reader', W2.length >= 1 && W2[0][1] > 60 && !!F && JSON.stringify(F.vals) === JSON.stringify(W2.map(x => x[0]).concat([''])) && F.on === '', JSON.stringify([W2, F]));
  await p.check('#sendph #ph-of input[value="' + W2[0][0] + '"]'); r = await sendNow();
  ok('chosen by hand, the photo goes for that place', r.n === 1 && r.o.place === W2[0][0], r.o.place); await p.click('#ph-cancel');
  await p.evaluate(() => { const c = window.__atlasMap.getCenter(); window.__atlasNM.addMine({ id: 'my-lone', mine: true, name: 'Photo spot \u00b7 2:00 PM', name2: '', town: '', years: '', reg: '', cat: 'landmark', st: 'standing', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: +(c.lat + 0.0131).toFixed(6), lon: +(c.lng + 0.0177).toFixed(6), tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false }); });
  await on('my-lone'); const W3 = await want('my-lone'); await pick(['two.jpg']); F = await ofBox();
  ok('a pin with no place within 150 m is asked nothing', W3.length === 0 && F === null, JSON.stringify([W3, F])); await p.click('#ph-cancel');
  await on('my-tree'); await pick(['two.jpg']);
  ok('an odd find\'s pin keeps its own offer and is not asked this', await ofBox() === null); await p.click('#ph-cancel');
  // ---- "Tap the building" (the owner, December 26, 2026, chose it on a card: he drops a pin and sends, and whoever looks cannot tell
  //      which of the houses round the pin it was). For a photo of a place the Atlas does not have, sent from a pin of the reader's
  //      own, the box offers one tap on the satellite view: the pin goes onto the building tapped and the photo goes with that spot.
  //      Doing nothing keeps the pin (a ruin or a wood has no roof to tap).
  const tapState = () => p.evaluate(() => { const x = document.querySelector('#sendph'), t = x && x.querySelector('#ph-tap'), bar = document.querySelector('#addbar');
    return { offer: !!t && t.getClientRects().length > 0, says: t ? t.textContent.replace(/\s+/g, ' ').trim() : '', thumbs: x ? x.querySelectorAll('.sendph-t img').length : 0,
      bar: bar && !bar.hidden ? bar.textContent.replace(/\s+/g, ' ').trim() : '', sat: (document.querySelector('#lb-sat') || { getAttribute: () => '' }).getAttribute('aria-pressed') === 'true', z: window.__atlasMap.getZoom(),
      mid: [window.__atlasMap.getCenter().lat, window.__atlasMap.getCenter().lng] }; });
  const movedTo = id => p.evaluate(i => (JSON.parse(localStorage.getItem('lost-hidden-atlas-v1') || '{}').moved || {})[i] || null, id);
  const tapMap = async (dx, dy) => { const at = await p.evaluate(([dx, dy]) => { const M = window.__atlasMap, r = M.getContainer().getBoundingClientRect(), c = M.getSize(), pt = [c.x / 2 + dx, c.y / 2 + dy], g = M.containerPointToLatLng(pt); return { x: r.left + pt[0], y: r.top + pt[1], lat: g.lat, lon: g.lng }; }, [dx, dy]); await p.mouse.click(at.x, at.y); await p.waitForTimeout(700); return at; };
  const lone = (id, name, dLat, dLon) => p.evaluate(([id, name, dLat, dLon]) => { const j = window.__atlasNM.sites().find(q => q.id === 'joliet-iron-works'); window.__atlasNM.addMine({ id: id, mine: true, name: name, name2: '', town: '', years: '', reg: '', cat: 'landmark', st: 'standing', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: +(j.lat + dLat).toFixed(6), lon: +(j.lon + dLon).toFixed(6), tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false }); }, [id, name, dLat, dLon]);
  const mineAt = id => p.evaluate(i => window.__atlasNM.custom().find(q => q.id === i), id);
  await p.evaluate(() => document.getElementById('lb-streets').click());

  await on('joliet-iron-works'); await pick(['two.jpg']);
  ok('a photo sent from a place\'s own page is not asked to tap a building', !(await tapState()).offer); await p.click('#ph-cancel');
  await on('my-tree'); await pick(['two.jpg']);
  ok('nor is an odd find\'s pin, which is beside a building and not one', !(await tapState()).offer); await p.click('#ph-cancel');
  await on('my-shot'); await pick(['two.jpg']); let T = await tapState();
  ok('nor while the reader says it shows a place the Atlas has', !T.offer, JSON.stringify(T));
  await p.check('#sendph #ph-of input[value=""]'); T = await tapState();
  ok('with "not on the Atlas yet" chosen, the box offers "Tap the building"', T.offer && /Tap the building/.test(T.says), JSON.stringify(T));
  await p.click('#ph-cancel');

  await lone('my-tap', 'Photo spot \u00b7 3:00 PM', 0.02, 0.02); await on('my-tap'); const before = await mineAt('my-tap');
  await pick(['two.jpg']); T = await tapState();
  ok('a pin with no place near it is offered it too, and says it can be left out', T.offer && /ruin|woods/i.test(T.says), JSON.stringify(T));
  const g0 = got.length; await p.click('#ph-tap-go'); await p.waitForTimeout(800); T = await tapState();
  ok('one press shows the satellite view close up on the pin, and says what to do; nothing is sent', T.sat && T.z === 19 && Math.abs(T.mid[0] - before.lat) < 1e-4 && Math.abs(T.mid[1] - before.lon) < 1e-4 && /Tap the building/.test(T.bar) && /Cancel/.test(T.bar) && got.length === g0 && T.thumbs === 1, JSON.stringify(T));
  const at = await tapMap(90, 30); T = await tapState(); const mv = await movedTo('my-tap');
  ok('a tap on the map puts the pin on that spot', !!mv && Math.abs(mv[0] - at.lat) < 2e-5 && Math.abs(mv[1] - at.lon) < 2e-5, JSON.stringify([mv, at]));
  ok('the map goes back to the layer it was on, the bar goes, and the photos are still there to send', !T.sat && T.bar === '' && T.thumbs === 1 && /on the building/i.test(T.says), JSON.stringify(T));
  let R = await sendNow();
  ok('and the photo is sent with the building\'s spot, not where the pin was', R.n === 1 && R.o.place === '' && Math.abs(R.o.lat - at.lat) < 2e-5 && Math.abs(R.o.lon - at.lon) < 2e-5 && Math.abs(R.o.lon - before.lon) > 1e-4, JSON.stringify([R.o.lat, R.o.lon, at]));
  await p.click('#ph-cancel');

  await lone('my-keep', 'Photo spot \u00b7 3:10 PM', 0.02, 0.03); await on('my-keep'); const keep = await mineAt('my-keep');
  await pick(['three.jpg']); await p.click('#ph-tap-go'); await p.waitForTimeout(500); await p.click('#add-cancel'); await p.waitForTimeout(300); T = await tapState();
  ok('Cancel keeps the pin where it is and puts the map back', (await movedTo('my-keep')) === null && !T.sat && T.bar === '' && T.offer && T.thumbs === 1, JSON.stringify(T));
  await p.click('#ph-tap-go'); await p.waitForTimeout(700);
  const k2 = await tapMap(0, -6); T = await tapState(); const mv2 = await movedTo('my-keep');
  ok('a tap on the pin itself ends it too, with the pin where it was', T.bar === '' && !T.sat && (!mv2 || (Math.abs(mv2[0] - keep.lat) < 3e-5 && Math.abs(mv2[1] - keep.lon) < 3e-5)), JSON.stringify([T, mv2, keep, k2]));
  await p.click('#ph-tap-go'); await p.waitForTimeout(500); await p.click('#mapback'); await p.waitForTimeout(400); T = await tapState();
  ok('leaving the place ends it, so a later tap on the map moves nothing', T.bar === '' && !T.sat, JSON.stringify(T));

  // a pin the reader moved (dragged onto the building) before sending: the spot it was moved to is what goes, for its photo and for itself
  await lone('my-dragged', 'Photo spot \u00b7 3:20 PM', 0.02, 0.04); const dr = await mineAt('my-dragged');
  await p.evaluate(([la, lo]) => window.__atlasDbg.move('my-dragged', la, lo), [dr.lat + 0.0003, dr.lon + 0.0002]); await on('my-dragged');
  await pick(['two.jpg']); R = await sendNow();
  ok('a photo from a pin the reader has moved goes with the spot it was moved to', R.n === 1 && Math.abs(R.o.lat - (dr.lat + 0.0003)) < 2e-6 && Math.abs(R.o.lon - (dr.lon + 0.0002)) < 2e-6, JSON.stringify([R.o.lat, R.o.lon, dr.lat, dr.lon]));
  await p.click('#ph-cancel'); await p.click('#lead-send'); await p.waitForTimeout(300);
  const href = await p.evaluate(() => [...document.querySelectorAll('.sendrow .sharebox a')].map(a => decodeURIComponent(a.href.replace(/\+/g, ' '))).join(' '));
  ok('and so does the pin itself, sent to the public Atlas', href.includes((dr.lat + 0.0003).toFixed(5)) && href.includes((dr.lon + 0.0002).toFixed(5)) && !href.includes(dr.lat.toFixed(5)), href.slice(0, 400));
  ok('no script errors', errs.length === 0, JSON.stringify(errs));
  await b.close(); fs.rmSync(dir, { recursive: true, force: true });
  console.log(fails.length ? fails.length + ' FAILED' : 'send photo test passed'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.log('FAIL the test itself broke: ' + (e && e.message)); process.exit(1); });
