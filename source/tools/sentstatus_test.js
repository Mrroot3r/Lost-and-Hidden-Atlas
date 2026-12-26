// What has been sent, and where it stands (the owner, December 7, 2026: "it's not super clear if you've already sent a place to the
// atlas and it hasn't been accepted yet, or if it like is in progress. Same with pictures").
// A pin of the reader's own says "Sent ... waiting to be researched", then "On the public Atlas". A page photos were sent from says how
// many, and what came of each once somebody has looked: on the Atlas, kept for later, not used. Settings has one folded list of it all.
// The phone knows what came of a photo by the first twelve letters of its hash, which it works out itself and keeps (U.sentPh), and
// which the place data carries for every photo that has been dealt with (D.phd, from source/inbox/photos_done.txt).
// Run it after changing sendRow(), phGo(), phPost(), phStat(), sentBox() or how make.py writes 'phd':
//   node tools/sentstatus_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const { execFileSync } = require('child_process'); const fs = require('fs'), os = require('os'), path = require('path'), crypto = require('crypto');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const TO = 'https://receiver.invalid/photos', LS = 'lost-hidden-atlas-v1';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + String(got).slice(0, 700) + ']')); if (!cond) fails.push(what); };
const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'sentst-'));
execFileSync('python3', ['-c', `
import sys
from PIL import Image, ImageDraw
d = sys.argv[1]
def pic(name, w, h, col):
    im = Image.new('RGB', (w, h), col); g = ImageDraw.Draw(im)
    for i in range(0, max(w, h), 97): g.line([(i, 0), (w - i // 3, h)], fill=(i % 255, 90, 160), width=5)
    im.save(d + '/' + name, 'JPEG', quality=92)
pic('one.jpg', 1200, 900, (90, 110, 150)); pic('two.jpg', 800, 1000, (150, 100, 90)); pic('three.jpg', 900, 700, (60, 130, 110))
`, dir]);
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  const got = [];      // the stand-in receiver answers with an id that is NOT the picture's hash: the phone must work the hash out itself
  await c.route(TO, async route => { got.push(route.request().postData() || ''); await route.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ ok: true, id: 'abc123def456' }) }); });
  const ready = async () => { await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(900); await p.evaluate(u => window.__atlasPhotoTo(u), TO); };
  const open = async id => { await p.goto(url + '#' + id); await ready(); };
  const go = async id => { await p.evaluate(i => { location.hash = '#' + window.__atlasNM.sites().find(q => !q.mine && q.id !== i && q.id !== 'joliet-iron-works').id; }, id); await p.waitForTimeout(600); await p.evaluate(i => { location.hash = '#' + i; }, id); await p.waitForTimeout(900); };
  const pick = async names => { await p.setInputFiles('#ph-file', names.map(n => path.join(dir, n))); await p.waitForFunction(() => { const x = document.querySelector('#sendph'); return x && !x.querySelector('.ph-wait'); }, null, { timeout: 20000 }); await p.waitForTimeout(200); };
  const send = async () => { if (await p.locator('#ph-ok').count()) await p.check('#ph-ok'); await p.click('#ph-send'); await p.waitForFunction(() => /Sent/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 }); await p.waitForTimeout(200); };
  const store = () => p.evaluate(k => JSON.parse(localStorage.getItem(k) || '{}'), LS);
  // the app writes its state when its page is left, so a change made from outside is made on another page of the same site, then the app opened
  const patch = async f => { await p.goto(url.replace(/[^/]*$/, 'version.json')); await p.evaluate(([k, src]) => { const U = JSON.parse(localStorage.getItem(k) || '{}'); (new Function('U', src))(U); localStorage.setItem(k, JSON.stringify(U)); }, [LS, f]); };
  const stat = () => p.evaluate(() => { const x = document.querySelector('#v-detail #ph-stat'); return x ? x.textContent.replace(/\s+/g, ' ').trim() : null; });
  const done = async o => { await p.evaluate(x => window.__atlasPhotoDone(x), o); };
  const h12 = i => crypto.createHash('sha256').update(Buffer.from(JSON.parse(got[i]).img || '', 'base64')).digest('hex').slice(0, 12);

  // ---- photos sent for a public place
  await open('joliet-iron-works'); await go('joliet-iron-works');
  ok('a page nothing was sent from says nothing about sent photos', await stat() === null, await stat());
  await pick(['one.jpg', 'two.jpg']); await send();
  let U = await store(), q = (U.sentPh || {})['joliet-iron-works'] || {};
  ok('the phone keeps the first twelve letters of each sent photo\'s hash, worked out from the bytes it sent', got.length === 2 && q.n === 2 && Array.isArray(q.h) && q.h.length === 2 && q.h[0] === h12(0) && q.h[1] === h12(1), JSON.stringify([q, got.length && h12(0), got.length > 1 && h12(1)]));
  ok('the page says at once how many were sent and that they wait to be looked at', /You sent 2 photos/.test(await stat() || '') && /2 waiting to be looked at/.test(await stat() || ''), await stat());
  await go('joliet-iron-works');
  ok('and still says so when the page is opened again', /You sent 2 photos/.test(await stat() || '') && /waiting to be looked at/.test(await stat() || ''), await stat());
  const A = q.h ? q.h[0] : 'x', B = q.h ? q.h[1] : 'y';
  await done({ [A]: 'joliet-iron-works' }); await go('joliet-iron-works');
  ok('once one has been taken for the place, the page says one is on the Atlas and one waits', /1 on the Atlas/.test(await stat() || '') && /1 waiting to be looked at/.test(await stat() || ''), await stat());
  await done({ [A]: 'joliet-iron-works', [B]: 1 }); await go('joliet-iron-works');
  ok('one that was looked at and kept for later is called that', /1 on the Atlas/.test(await stat() || '') && /1 kept for later/.test(await stat() || '') && !/waiting/.test(await stat() || ''), await stat());
  await done({ [A]: 'joliet-iron-works', [B]: 0 }); await go('joliet-iron-works');
  ok('and one that is not used is called that', /1 on the Atlas/.test(await stat() || '') && /1 not used/.test(await stat() || '') && !/waiting|kept/.test(await stat() || ''), await stat());
  const rows = await p.evaluate(() => new Set([...document.querySelectorAll('#d-tabs button')].map(x => Math.round(x.getBoundingClientRect().top))).size);
  ok('the block of buttons on the place page is no taller for it', rows <= 3, rows);

  // ---- photos sent before the phone kept each one's hash (builds 0.1.295 to 0.1.301)
  await patch("U.sentPh=U.sentPh||{}; U.sentPh['fort-frederick']={n:3,d:'2026-12-07'};"); await open('fort-frederick'); await go('fort-frederick');
  ok('photos sent before the app kept track are counted, and the page says it cannot tell what came of them', /You sent 3 photos/.test(await stat() || '') && /before the app kept track/.test(await stat() || '') && !/waiting/.test(await stat() || ''), await stat());

  // ---- a pin of the reader's own
  await p.evaluate(() => { const c = window.__atlasMap.getCenter(); window.__atlasNM.addMine({ id: 'my-barn', mine: true, name: 'Old barn', name2: '', town: '', years: '', reg: '', cat: 'curio', st: 'standing', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: +(c.lat + 0.0331).toFixed(6), lon: +(c.lng + 0.0377).toFixed(6), tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false }); });
  await go('my-barn');
  const pin = () => p.evaluate(() => { const s = document.querySelector('#v-detail #sent-stat'), b = document.querySelector('#v-detail #lead-send'), o = document.querySelector('#v-detail #sent-open'); return { stat: s ? s.textContent.replace(/\s+/g, ' ').trim() : null, cls: s ? s.className : '', btn: b ? b.textContent.trim() : null, pri: !!(b && b.classList.contains('pri')), open: o ? o.textContent.trim() : null }; });
  let P = await pin();
  ok('a pin that was never sent has the Send button and no status', P.stat === null && /^Send to the public Atlas$/.test(P.btn || '') && P.pri, JSON.stringify(P));
  await p.click('#lead-send'); await p.waitForTimeout(300);
  await p.evaluate(() => { const a = document.querySelector('#v-detail .sharebox a'); a.addEventListener('click', e => e.preventDefault()); a.click(); }); await p.waitForTimeout(300);
  await go('my-barn'); P = await pin();
  ok('once sent, its page says so in a line of its own, with the day, and that it waits to be researched', /^Sent /.test(P.stat || '') && /waiting to be researched/.test(P.stat || '') && /\bwait\b/.test(P.cls), JSON.stringify(P));
  ok('and the button no longer reads like a first call: "Send again", not highlighted', /^Send again$/.test(P.btn || '') && !P.pri, JSON.stringify(P));

  // ---- a pin whose place the public Atlas now has (kept showing with "Show my copy")
  await p.evaluate(() => { const j = window.__atlasNM.sites().find(q => q.id === 'joliet-iron-works'); window.__atlasNM.addMine({ id: 'my-works', mine: true, name: 'Iron works ruin', name2: '', town: '', years: '', reg: '', cat: 'landmark', st: 'ruins', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: +(j.lat + 0.00012).toFixed(6), lon: +(j.lon + 0.00010).toFixed(6), tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false }); });
  await patch("U.sent=U.sent||{}; U.sent['my-works']='2026-12-05'; U.keep=U.keep||{}; U.keep['my-works']=1; U.sentPh=U.sentPh||{}; U.sentPh['my-works']={n:1,d:'2026-12-06',h:['0123456789ab']};");
  await open('my-works'); await go('my-works'); P = await pin();
  ok('a sent pin on the spot of a public place says the place is on the public Atlas, by name', /On the public Atlas/.test(P.stat || '') && /Joliet Iron Works/i.test(P.stat || '') && /\bon\b/.test(P.cls) && !/waiting/.test(P.stat || ''), JSON.stringify(P));
  ok('with a button that opens the public place, and no "Send again"', /Open it/.test(P.open || '') && P.btn === null, JSON.stringify(P));
  await p.click('#sent-open'); await p.waitForTimeout(700);
  ok('the button opens it', /joliet-iron-works/.test(await p.evaluate(() => location.hash)), await p.evaluate(() => location.hash));
  // the pin stepping aside: its photos are counted on the public place's page
  await patch("delete U.keep['my-works'];"); await open('joliet-iron-works'); await done({ '0123456789ab': 'joliet-iron-works' }); await go('joliet-iron-works');
  ok('photos sent from a pin that stepped aside are counted on the public place\'s page', /You sent 3 photos/.test(await stat() || '') && /1 on the Atlas/.test(await stat() || ''), await stat());

  // ---- an odd find beside a landmark (the owner, December 7, 2026: "I want to make it so odd finds automatically place anyways since
  //      they are often going right be around existing landmarks"). A sent pin within 40 m of a public place steps aside for it, as the
  //      copy of a place the Atlas now has. An odd find beside a building is not that building: it keeps its pin, and its page does not
  //      claim the building as its public entry. It steps aside only for a public odd find.
  { const odd = await p.evaluate(() => { const S = window.__atlasNM.sites(), j = S.find(q => q.id === 'joliet-iron-works'), c = S.find(q => !q.mine && q.cat === 'curio');
      const mk = (id, name, at, dy) => window.__atlasNM.addMine({ id: id, mine: true, name: name, name2: '', town: '', years: '', reg: '', cat: 'curio', st: 'standing', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: +(at.lat + dy).toFixed(6), lon: at.lon, tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false });
      mk('my-oddj', 'Carved keystone', j, -0.00010); mk('my-oddc', 'The same curiosity', c, 0.00008); return { curio: c.id, name: c.name, jcat: j.cat }; });
    await patch("U.sent=U.sent||{}; U.sent['my-oddj']='2026-12-07'; U.sent['my-oddc']='2026-12-07';"); await open('my-oddj'); await go('my-oddj');
    const shown = await p.evaluate(() => { const S = window.__atlasNM.sites(); return { j: S.some(q => q.id === 'my-oddj'), c: S.some(q => q.id === 'my-oddc') }; }); P = await pin();
    ok('a sent odd find 11 m from a building keeps its pin', odd.jcat !== 'curio' && shown.j, JSON.stringify([odd, shown]));
    ok('and its page says it waits to be researched, not that the building beside it is its public entry', /^Sent /.test(P.stat || '') && /waiting to be researched/.test(P.stat || '') && !/On the public Atlas/.test(P.stat || ''), JSON.stringify(P));
    ok('a sent odd find on the spot of a public odd find still steps aside for it', !shown.c, JSON.stringify([odd, shown]));
    const flip = await p.evaluate(() => { const C = window.__atlasNM.custom(), o = C.find(q => q.id === 'my-oddj'), has = () => window.__atlasNM.sites().some(q => q.id === 'my-oddj'); o.cat = 'landmark'; const a = has(); o.cat = 'curio'; const b = has(); return [a, b]; });
    ok('the rule follows the pin\'s kind at once: made an ordinary place it steps aside, made an odd find again it is back', flip[0] === false && flip[1] === true, JSON.stringify(flip));
    // ---- an odd find's photo goes inside the landmark beside it (December 7, 2026: "Maybe they could be inside the pin or something?").
    //      Sending a photo from an odd-find pin that stands within 60 m of a public place offers that place, ticked: the photo then
    //      goes with the place's id, the words "Odd find: <the pin's name>" and the pin's own position, to sit in that place's gallery
    //      with a dot of its own. Unticked, it goes as the pin's own, as before. An ordinary pin gets no such tick: it is asked which
    //      place its photo shows (sendphoto_test.js).
    const forBox = () => p.evaluate(() => { const k = document.querySelector('#sendph #ph-for'), l = k && k.closest('label'); return k ? { on: k.checked, says: l ? l.textContent.replace(/\s+/g, ' ').trim() : '' } : null; });
    const oddPin = await p.evaluate(() => window.__atlasNM.custom().find(q => q.id === 'my-oddj'));
    await pick(['three.jpg']); let F = await forBox();
    ok('sending a photo from an odd find beside a place offers to put it inside that place, by name, already ticked', !!F && F.on && /Joliet Iron Works/i.test(F.says), JSON.stringify(F));
    let g0 = got.length; await send(); let o = JSON.parse(got[got.length - 1] || '{}');
    ok('ticked, it goes for that place, as an odd find with the pin\'s name and the pin\'s own position', got.length === g0 + 1 && o.place === 'joliet-iron-works' && o.name === 'Odd find: Carved keystone' && Math.abs(o.lat - oddPin.lat) < 1e-6 && Math.abs(o.lon - oddPin.lon) < 1e-6, JSON.stringify(Object.assign({}, o, { img: '...' })));
    const oh = h12(got.length - 1);
    await p.click('#ph-cancel'); await p.setInputFiles('#ph-file', [path.join(dir, 'one.jpg')]); await p.waitForFunction(() => { const x = document.querySelector('#sendph'); return x && !x.querySelector('.ph-wait'); }, null, { timeout: 20000 }); await p.waitForTimeout(200);
    await p.uncheck('#ph-for'); g0 = got.length; await send(); o = JSON.parse(got[got.length - 1] || '{}');
    ok('unticked, it goes as the pin\'s own photo, as before', got.length === g0 + 1 && o.place === '' && o.name === 'Carved keystone', JSON.stringify(Object.assign({}, o, { img: '...' })));
    await p.click('#ph-cancel'); await done({ [oh]: 'joliet-iron-works' }); await go('my-oddj');
    const ins = await p.evaluate(() => { const e = document.querySelector('#v-detail #sent-in'), b = document.querySelector('#v-detail #sent-in-open'); return { says: e ? e.textContent.replace(/\s+/g, ' ').trim() : null, cls: e ? e.className : '', open: !!b }; });
    ok('once that photo has been taken, the pin\'s page says it is on the public Atlas inside that place, with a way there', /on the public Atlas/i.test(ins.says || '') && /Joliet Iron Works/i.test(ins.says || '') && /\bon\b/.test(ins.cls) && ins.open, JSON.stringify(ins));
    await go('my-barn'); await pick(['two.jpg']);
    ok('an odd find with no place near it gets no such offer', await forBox() === null, JSON.stringify(await forBox())); await p.click('#ph-cancel');
    await patch("delete U.sent['my-oddj']; delete U.sent['my-oddc']; U.custom=(U.custom||[]).filter(x=>x.id!=='my-oddj'&&x.id!=='my-oddc'); delete (U.sentPh||{})['my-oddj'];"); await open('joliet-iron-works'); await done({ '0123456789ab': 'joliet-iron-works' }); }

  // ---- one list of it all, in Settings
  const settings = async () => { await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(500); };
  const list = () => p.evaluate(() => { const d = document.querySelector('#sent-sec'); if (!d) return null; return { sum: d.querySelector('summary').textContent.trim(), open: d.open, rows: [...d.querySelectorAll('.sentrow')].map(r => r.textContent.replace(/\s+/g, ' ').trim()) }; });
  await settings(); let S = await list();
  ok('Settings has "What I\'ve sent", folded, saying how much', !!S && /What I.ve sent/.test(S.sum) && /2 places/.test(S.sum) && /6 photos/.test(S.sum) && !S.open, JSON.stringify(S));
  await p.evaluate(() => { document.querySelector('#sent-sec').open = true; }); S = await list();
  ok('it lists each sent pin with where it stands', !!S && S.rows.some(r => /Old barn/.test(r) && /waiting to be researched/.test(r)) && S.rows.some(r => /Iron works ruin/.test(r) && /On the public Atlas/.test(r)), JSON.stringify(S));
  ok('and each place photos were sent for, with what came of them', !!S && S.rows.some(r => /Joliet Iron Works/i.test(r) && /2 photos/.test(r)) && S.rows.some(r => /Fort Frederick/i.test(r) && /3 photos/.test(r)), JSON.stringify(S));
  await p.evaluate(() => { const r = [...document.querySelectorAll('#sent-sec .sentrow')].find(x => /Old barn/.test(x.textContent)); r.querySelector('button').click(); }); await p.waitForTimeout(800);
  ok('tapping a row opens that pin or place', /my-barn/.test(await p.evaluate(() => location.hash)) && /Old barn/.test(await p.evaluate(() => (document.querySelector('#v-detail') || {}).textContent || '')), await p.evaluate(() => location.hash));
  // somebody who has sent nothing sees no such section
  const c2 = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p2 = await c2.newPage();
  await p2.goto(url + '#joliet-iron-works'); await p2.waitForFunction(() => window.__atlasNM && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p2.waitForTimeout(900);
  await p2.click('#lb-opt'); await p2.waitForTimeout(300); await p2.click('#sheet-set'); await p2.waitForTimeout(500);
  ok('with nothing sent, Settings has no such section', await p2.locator('#sent-sec').count() === 0 && await p2.locator('#try-sec').count() === 1);

  ok('no script errors', errs.length === 0, errs.join(' | '));
  await b.close(); fs.rmSync(dir, { recursive: true, force: true });
  console.log(fails.length ? '\n' + fails.length + ' FAILED' : '\nsent status test passed'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
