/* Checks the Android app's page logic in a desktop browser, with a stand-in for the phone's background recorder.
   It cannot test the real recorder (that is Java, in android-app/android); it tests that the page drives it correctly:
   start, a refused permission, points collected after the page was away, a restart after Android killed the recorder,
   stop, share, delete, and the Back button.
     cd android-app && node scripts/make-www.js && python3 -m http.server -d www 8772 &
     node source/tools/app_smoke.js http://localhost:8772/
   Needs Playwright (npm install playwright; npx playwright install chromium). Exits 1 on any failure.
   NOT for dist/web: pointed at the hosted build it waits for "Start a field log" and fails. The phone-size test of the
   hosted build is tools/smoke.js. A pull request that changes no app code (place lists, pictures, hours) does not need this one. */
const { chromium, devices } = require('playwright');
const URL0 = process.argv[2] || 'http://localhost:8772/';
(async () => {
  const proxy = process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY, bypass: 'localhost,127.0.0.1' } } : {};
  const browser = await chromium.launch(proxy); const errs = [], fails = [];
  const ok = (name, cond, detail) => { console.log((cond ? 'ok   ' : 'FAIL ') + name + (detail !== undefined ? '  [' + detail + ']' : '')); if (!cond) fails.push(name); };
  const ctx = await browser.newContext({ ...devices['Pixel 7'], permissions: ['geolocation'], geolocation: { latitude: 42.8533, longitude: -73.8946, accuracy: 8 } });
  // the stand-in phone: once started it "records" a point every 400 ms, 5 m further north, whether or not the page is open
  await ctx.addInitScript(base => {
    try { localStorage.setItem('atlas-base', base); } catch (e) {}
    const K = 'mock-phone', get = () => JSON.parse(localStorage.getItem(K) || '{"rec":false,"running":false,"logId":"","t0":0,"base":[],"frozen":{},"calls":[]}'), put = s => localStorage.setItem(K, JSON.stringify(s));
    const pts = (s, id) => { if (s.frozen[id]) return s.frozen[id]; if (s.logId !== id) return []; const a = (s.base || []).slice(); if (!s.t0) return a; const n = Math.floor((Date.now() - s.t0) / 400); for (let i = 0; i < n; i++) a.push([+(42.8533 + a.length * 5 / 111320).toFixed(5), -73.8946, Math.round(s.t0 / 1000 + i * 0.4)]); return a; };
    window.__phonePoints = id => pts(get(), id);
    window.Capacitor = { isNativePlatform: () => true, nativePromise: (plugin, m, o) => new Promise((res, rej) => {
      const s = get(); s.calls.push(m);
      const st = () => ({ recording: s.rec, running: s.running, logId: s.logId, started: s.t0, count: pts(s, s.logId).length, fine: true, background: false, gps: true, battery: false, version: 'test', android: 36, phone: 'Stand-in', fixes: 0, kept: 0, lastAccuracy: 8, lastFixAgo: 1, error: '' });
      if (plugin !== 'FieldLog') { rej(new Error('no such plugin')); return; }
      if (m === 'status') res(st());
      else if (m === 'start') { if (window.__denyStart) { put(s); rej(new Error('Precise location was not allowed.')); return; }
        s.base = (s.rec && s.logId === o.logId) ? pts(s, o.logId) : []; s.t0 = Date.now(); s.rec = true; s.running = true; s.logId = o.logId; put(s); res(st()); return; }
      else if (m === 'stop') { s.frozen[s.logId] = pts(s, s.logId); s.rec = false; s.running = false; res(st()); }
      else if (m === 'points') res({ points: pts(s, o.logId).slice(o.from || 0) });
      else if (m === 'remove') { delete s.frozen[o.logId]; res({}); }
      else if (m === 'fixes') res({ text: s.frozen[o.logId] ? '1796000000,42.853300,-73.894600,8.0,1.2,f,k,42.85330,-73.89460\n1796000002,42.853310,-73.894600,8.5,1.2,f,s\n1796000004,42.853700,-73.894600,9.0,1.1,f,k,42.85370,-73.89460\n' : '' })   // the recorder's own fix log, for the debug report
      else if (m === 'media') res({ access: 'all', items: [   // one photo and one 5-second video inside the asked-for time range, and a screenshot that must be ignored
        { kind: 'image', id: 1, name: 'P1.jpg', taken: (o.from + 62) * 1000, modified: o.from + 62, bucket: 'Camera' },
        { kind: 'image', id: 2, name: 'shot.png', taken: (o.from + 63) * 1000, modified: o.from + 63, bucket: 'Screenshots' },
        { kind: 'image', id: 4, name: 'Screenshot_20261201-101500.png', taken: (o.from + 64) * 1000, modified: o.from + 64, bucket: 'Pictures' },   // a screenshot kept in another folder: told by its name
        { kind: 'video', id: 3, name: 'V1.mp4', taken: (o.from + 70) * 1000, modified: o.from + 70, duration: 5000, bucket: 'Camera' }] })
      else if (m === 'share') { s.lastShare = { name: o.name, mime: o.mime, b64: (o.base64 || '').length, text: (o.text || '').length }; res({}); }
      else if (m === 'targets') { s.targets = { r: o.r, n: (o.list || []).length, first: (o.list || [])[0] }; res({}); }   // Near me: what the recorder should buzz near
      else if (m === 'marks') res({ marks: (s.marks || []).slice(o.from || 0) })
      else if (m === 'saveBackup') res({ where: 'Download/Lost Hidden Atlas/' + o.name, bytes: o.text.length })
      else if (m === 'recent') res({ access: 'all', items: [   // the phone's newest photos, newest first: one with a place in it, one without, and a screenshot that must be left out
        { kind: 'image', id: 9002, name: 'IMG_NOPLACE.jpg', taken: 1796400200000, modified: 1796400200, bucket: 'Camera' },
        { kind: 'image', id: 9003, name: 'Screenshot_20261204-150000.png', taken: 1796400100000, modified: 1796400100, bucket: 'Screenshots' },
        { kind: 'image', id: 9001, name: 'IMG_PLACE.jpg', taken: 1796400000000, modified: 1796400000, bucket: 'Camera' },
        { kind: 'image', id: 9005, name: 'IMG_ATPLACE.jpg', taken: 1796399000000, modified: 1796399000, bucket: 'Camera' }] })
      else if (m === 'photoPlace') res(o.id === 9001 ? { la: 42.853300, lo: -73.894600 } : o.id === 9005 && window.__atPlace ? window.__atPlace : { none: true })   // where a photo says it was taken
      else if (m === 'thumb') { s.thumbs = (s.thumbs || []).concat([o.size]).slice(-6);   // a preview is a dot; asked for at full size (to send a photo to the Atlas) it is a real picture
        if (o.size > 1024) { const c = document.createElement('canvas'); c.width = 1200; c.height = 900; const g = c.getContext('2d'); g.fillStyle = '#7a8a6a'; g.fillRect(0, 0, 1200, 900); g.fillStyle = '#a5503c'; g.fillRect(200, 250, 800, 500); res({ data: c.toDataURL('image/jpeg', 0.9) }); }
        else res({ data: 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7' }); }
      else res({});
      put(s); }) };
  }, URL0);
  const page = await ctx.newPage(); page.on('pageerror', e => errs.push(e.message));
  const phone = () => page.evaluate(() => JSON.parse(localStorage.getItem('mock-phone') || '{}'));
  const log = () => page.evaluate(() => { const U = JSON.parse(localStorage.getItem('lost-hidden-atlas-v1') || '{}'); const l = (U.logs || [])[0]; return l ? { id: l.id, pts: l.pts.length, notes: l.notes.length, rec: U.rec === l.id, t1: l.t1, media: (l.media || []).map(m => m.k + ':' + m.n).join() } : null; });
  const reopen = async () => { await page.goto('about:blank'); await page.goto(URL0); await page.waitForTimeout(4500); };
  await page.goto(URL0); await page.waitForTimeout(3000);
  ok('page starts through boot.js in app mode', await page.evaluate(() => !!(window.ATLAS && ATLAS.native)));
  ok('places are listed', await page.locator('#list .item').count() > 50);
  await page.click('#tab-log'); await page.waitForTimeout(600);
  ok('Log tab explains background recording', /screen off/.test(await page.locator('#v-log').innerText()));
  ok('battery button offered when Android may pause the app', await page.getByRole('button', { name: 'Stop Android pausing it' }).count() === 1);
  // tapping the tab you are on must not move the page (the owner, December 5, 2026: "If you tap log while it's already selected, it's going to scroll slightly").
  // The phone's tips were taken away at every redraw and put back a moment later, when the phone answered, so everything under them hopped.
  { const h = await page.evaluate(() => { const v = document.querySelector('#v-log'), a = v.scrollHeight, n = v.querySelectorAll('button').length; document.querySelector('#tab-log').click(); return [a, v.scrollHeight, n, v.querySelectorAll('button').length]; });
    ok('tapping Log again leaves the phone\'s tips where they are: the page is the same height at once', h[0] === h[1] && h[2] === h[3], JSON.stringify(h));
    await page.waitForTimeout(500); ok('and still one battery button after the phone has answered again', await page.getByRole('button', { name: 'Stop Android pausing it' }).count() === 1); }
  await page.evaluate(() => { window.__denyStart = true; }); await page.getByRole('button', { name: 'Start a field log', exact: true }).click(); await page.waitForTimeout(800);
  ok('refused permission: clear message and no empty log left behind', /could not start/i.test(await page.locator('#banner').textContent()) && (await log()) === null && !(await page.isVisible('#recbar')));
  await page.evaluate(() => { window.__denyStart = false; }); await page.getByRole('button', { name: 'Start a field log', exact: true }).click(); await page.waitForTimeout(5000);
  await page.click('#rec-note'); await page.fill('#rec-text', 'cellar hole'); await page.keyboard.press('Enter'); await page.waitForTimeout(500);   // adding a note also saves the log
  let l = await log(); ok('recording: points arrive from the phone', l && l.rec && l.pts >= 6, l && l.pts);
  const tg = (await phone()).targets || {}; ok('Near me: the recorder is handed the places and leads to buzz near', tg.r === 100 && tg.n > 20 && Array.isArray(tg.first) && tg.first.length === 4 && typeof tg.first[2] === 'string', JSON.stringify(tg).slice(0, 120));
  await page.evaluate(() => { const s = JSON.parse(localStorage.getItem('mock-phone')); s.marks = [[null, null, Math.round(Date.now() / 1000)]]; localStorage.setItem('mock-phone', JSON.stringify(s)); }); await page.waitForTimeout(3200);   // "Mark here" tapped on the notification
  ok('a mark from the notification becomes a note with a position', await page.evaluate(() => { const l = JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).logs[0]; const n = l.notes.find(x => x.mk); return !!(n && n.x === 'Mark 1' && n.la != null); }));
  const before = (await log()).pts; await page.goto('about:blank'); await page.waitForTimeout(4000); await page.goto(URL0); await page.waitForTimeout(4500);
  l = await log(); ok('page away 4 s: the points recorded meanwhile are collected', l.rec && l.pts >= before + 8, before + ' -> ' + l.pts);
  // Android killed the recorder: it still wants to record but is not running
  await page.evaluate(() => { const s = JSON.parse(localStorage.getItem('mock-phone')); s.base = window.__phonePoints(s.logId); s.t0 = 0; s.running = false; localStorage.setItem('mock-phone', JSON.stringify(s)); });
  const atKill = (await phone()).base.length; await reopen();
  l = await log(); ok('after a kill: recorder restarted in the same log, nothing lost', (await phone()).running && l.rec && l.pts >= atKill, atKill + ' -> ' + l.pts);
  await page.click('#rec-stop'); await page.waitForTimeout(200); await page.click('#rec-stop'); await page.waitForTimeout(1500);
  l = await log(); const ph = await phone(); const saved = (ph.frozen[l.id] || []).length;
  ok('stop: every point the phone saved is in the log', !l.rec && !!l.t1 && l.pts === saved, l.pts + ' of ' + saved);
  ok('the note and the mark were kept', l.notes === 2);
  ok('a backup file is written when a log ends', (await phone()).calls.includes('saveBackup'));
  // the phone's fix log (the owner, December 5, 2026: "please start recording the accuracy"): summed up in the diary when a log ends, and whole in the debug report
  { const dl = await page.evaluate(() => window.__atlasDbg.log().filter(x => x[1] === 'fixes').map(x => x[2]));
    ok('when a log ends the diary says what the phone\'s fixes were: how many, from where, the accuracy claimed, any jump', dl.length === 1 && /3 fixes/.test(dl[0]) && /blended/.test(dl[0]) && /8\.5 m in the middle/.test(dl[0]) && /1 jump: 43 m in 2 s/.test(dl[0]), dl.join(' | '));
    const R = JSON.parse(await page.evaluate(() => window.__atlasDbg.report()));
    ok('the debug report carries the fixes of each walk, and the phone\'s status', R.where === 'android' && R.walks.length === 1 && /,f,k,42\.85330/.test(R.walks[0].fx || '') && !!R.phone && R.phone.phone === 'Stand-in', JSON.stringify([R.where, (R.walks[0] || {}).fx, R.phone && R.phone.phone]).slice(0, 200)); }
  ok('photos and video from the walk are matched when it ends; screenshots are left out', l.media === 'i:P1.jpg,v:V1.mp4', l.media);
  ok('the log lists them', /1 photo · 1 video/.test(await page.locator('.logitem').first().innerText()));
  // A walk's photo sent to the public Atlas from its own card (the owner, December 7, 2026: "my field log from that location needs to
  // have a picture to submit photos right from the photo menu. Because right now I have to go and scroll ... through all my photos").
  // The card of a photo that sits on a pin gets "Send to the Atlas": the phone hands the photo over at full size, and the place's
  // own "Add your photo" box opens with it in, so the tick, the name, the sending and the trying again are the same.
  { const TO = 'https://receiver.invalid/photos', got = [];
    await ctx.route(TO, async route => { got.push(route.request().postData() || ''); await route.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: '{"ok":true,"id":"x"}' }); });
    await page.evaluate(u => { const x = document.querySelector('#sheet-x'); if (x && !document.querySelector('#sheet').hidden) x.click(); location.hash = ''; window.__atlasPhotoTo(u); }, TO); await page.waitForTimeout(300);
    const w = await page.evaluate(() => { const U = JSON.parse(localStorage.getItem('lost-hidden-atlas-v1') || '{}'), l = (U.logs || []).find(x => !x.loose && (x.media || []).some(m => m.k === 'i')); if (!l) return null;
      const L = window.__atlasTrack.log(l.id), m = L.media.find(q => q.k === 'i'), v = L.media.find(q => q.k === 'v');
      if (m.la == null && L.pts.length) { m.la = L.pts[0][0]; m.lo = L.pts[0][1]; } delete m.nt;      // whatever the timing of this run: the photo has a place, and belongs to no note (a note's photo gets no pin of its own)
      window.__atlasTrack.pins(l.id); return { log: l.id, pic: m.id, pp: m.pp || '', vid: v ? v.id : null, pin: m.pp ? window.__atlasNM.custom().find(q => q.id === m.pp) : null }; });
    ok('the walk of this test has a photo, and the photo has its pin', !!w && !!w.pp && !!w.pin, JSON.stringify(w));
    if (w && w.pp) {
      await page.evaluate(([l, m]) => window.__atlasTrack.media(l, m), [w.log, w.pic]); await page.waitForTimeout(600);
      const card = await page.evaluate(() => { const v = document.querySelector('#mview'), b = v && v.querySelector('#mv-send'); return v ? { send: !!b, says: b ? b.textContent.trim() : '', pin: !!v.querySelector('#mv-pin') } : null; });
      ok('the card of a photo on a pin has "Send to the Atlas" beside the way to its pin', !!card && card.send && card.says === 'Send to the Atlas' && card.pin, JSON.stringify(card));
      await page.evaluate(() => window.__atlasPhotoTo('')); await page.evaluate(([l, m]) => window.__atlasTrack.media(l, m), [w.log, w.pic]); await page.waitForTimeout(500);
      ok('with no receiver there is no such button', await page.evaluate(() => !!document.querySelector('#mview') && !document.querySelector('#mview #mv-send')));
      await page.evaluate(u => window.__atlasPhotoTo(u), TO); await page.evaluate(([l, m]) => window.__atlasTrack.media(l, m), [w.log, w.pic]); await page.waitForTimeout(500);
      await page.click('#mview #mv-send'); await page.waitForFunction(() => !!document.querySelector('#sendph #ph-send'), null, { timeout: 15000 }); await page.waitForTimeout(300);
      const st = await page.evaluate(() => ({ viewer: !!document.querySelector('#mview'), hash: location.hash.slice(1), thumbs: document.querySelectorAll('#sendph .sendph-t img').length, send: (document.querySelector('#ph-send') || {}).textContent, asked: JSON.parse(localStorage.getItem('mock-phone') || '{}').thumbs }));
      ok('a tap closes the card, opens the pin, and puts the photo in the box ready to send: no hunting through the phone\'s photos', !st.viewer && st.hash === w.pp && st.thumbs === 1 && /^Send 1 photo$/.test(st.send || ''), JSON.stringify(st));
      ok('the phone was asked for the photo at full size, not for a preview', (st.asked || []).includes(1600), JSON.stringify(st.asked));
      const of = await page.evaluate(() => { const f = document.querySelector('#sendph #ph-of'), r = f && f.querySelector('input:checked'); return f ? { on: r ? r.value : null, n: f.querySelectorAll('input').length } : null; });
      ok('the box asks which place the photo shows, the pin standing beside one the Atlas has (the owner, December 26, 2026)', !!of && of.n >= 2 && typeof of.on === 'string', JSON.stringify(of));
      if (await page.locator('#ph-ok').count()) await page.check('#ph-ok');
      await page.click('#ph-send'); await page.waitForFunction(() => /Sent 1 photo/.test((document.querySelector('#sendph') || {}).textContent || ''), null, { timeout: 20000 });
      const o = got.length ? JSON.parse(got[0]) : {}, dims = await page.evaluate(d => new Promise(res => { const i = new Image(); i.onload = () => res([i.naturalWidth, i.naturalHeight]); i.onerror = () => res(null); i.src = 'data:image/jpeg;base64,' + d; }), o.img || '');
      ok('it goes as one photo, for the place the box named, with the pin\'s own name and position and the picture the phone handed over', got.length === 1 && o.place === (of ? of.on : '') && o.name === w.pin.name && Math.abs(o.lat - w.pin.lat) < 1e-5 && Math.abs(o.lon - w.pin.lon) < 1e-5 && !!dims && dims[0] === 1200 && dims[1] === 900, JSON.stringify(Object.assign({}, o, { img: (o.img || '').length })) + ' ' + JSON.stringify(dims));
      ok('the diary says the photo was sent from its card', await page.evaluate(() => window.__atlasDbg.log().some(x => x[1] === 'photo' && /from its card/.test(x[2]))));
      if (w.vid != null) { await page.evaluate(([l, m]) => window.__atlasTrack.media(l, m), [w.log, w.vid]); await page.waitForTimeout(500);
        ok('a video\'s card has no such button', await page.evaluate(() => !!document.querySelector('#mview') && !document.querySelector('#mview #mv-send'))); await page.keyboard.press('Escape'); }
      // sent already: the card says so and where it stands, and offers no second send (the owner, December 7, 2026: "it's not super
      // clear if you've already sent ... same with pictures")
      const card2 = () => page.evaluate(() => { const v = document.querySelector('#mview'), t = v && v.querySelector('#mv-sent'); return v ? { send: !!v.querySelector('#mv-send'), says: t ? t.textContent.replace(/\s+/g, ' ').trim() : '' } : null; });
      await page.evaluate(([l, m]) => window.__atlasTrack.media(l, m), [w.log, w.pic]); await page.waitForTimeout(600);
      let again = await card2();
      ok('opened again, the card says the photo was sent and that it waits to be looked at, and has no second Send', !!again && !again.send && /^Sent to the Atlas /.test(again.says) && /waiting to be looked at/.test(again.says), JSON.stringify(again));
      const h12 = require('crypto').createHash('sha256').update(Buffer.from(o.img || '', 'base64')).digest('hex').slice(0, 12);
      await page.evaluate(x => window.__atlasPhotoDone({ [x]: 'joliet-iron-works' }), h12); await page.evaluate(([l, m]) => window.__atlasTrack.media(l, m), [w.log, w.pic]); await page.waitForTimeout(600);
      again = await card2();
      ok('once somebody has taken it for a place, the card says it is on the Atlas', !!again && !again.send && /on the Atlas$/.test(again.says), JSON.stringify(again) + ' ' + h12);
      await page.evaluate(() => { window.__atlasPhotoDone({}); const v = document.querySelector('#mview'); if (v) v.remove(); location.hash = ''; }); await page.waitForTimeout(300); }
    await ctx.unroute(TO); await page.click('#tab-log'); await page.waitForTimeout(600); }      // back to the Log tab, where the next checks carry on
  await page.click('#v-log .logmore'); await page.waitForTimeout(300);      // sharing, the kit and Delete sit behind the open walk's More
  await page.getByRole('button', { name: 'Share route (GPX)' }).click(); await page.waitForTimeout(400);
  ok('GPX goes to the Android share sheet', (await phone()).calls.includes('share'));
  await page.getByRole('button', { name: 'Episode kit' }).click(); await page.waitForTimeout(400);
  ok('Episode kit opens on a finished log', /Episode kit/.test(await page.locator('.kit').innerText()) && await page.getByRole('button', { name: 'Share the whole kit' }).count() === 1);
  await page.getByRole('button', { name: 'Share the whole kit' }).click(); await page.waitForTimeout(500);
  let sh = (await phone()).lastShare || {}; ok('the kit text goes to the share sheet', /-episode-kit\.txt$/.test(sh.name || '') && sh.text > 300 && sh.mime === 'text/plain', JSON.stringify(sh));
  await page.getByRole('button', { name: 'Draw the route map' }).click(); await page.waitForSelector('.kitpic img', { timeout: 60000 }); await page.getByRole('button', { name: 'Share the picture' }).click(); await page.waitForTimeout(1500);
  sh = (await phone()).lastShare || {}; ok('the route map picture goes to the share sheet as a PNG', /-route-map\.png$/.test(sh.name || '') && sh.b64 > 20000 && sh.mime === 'image/png' && sh.text === 0, JSON.stringify(sh));
  await page.getByRole('button', { name: 'Delete' }).click(); await page.getByRole('button', { name: 'Really delete?' }).click(); await page.waitForTimeout(400);
  ok('deleting a log removes the phone file too', (await phone()).calls.includes('remove') && (await log()) === null);
  await page.click('#tab-list'); await page.locator('#list .item').first().click(); await page.waitForTimeout(600); await page.click('#lb-opt'); await page.waitForTimeout(300);
  const seq = []; for (let i = 0; i < 3; i++) { seq.push(await page.evaluate(() => window.atlasBack())); await page.waitForTimeout(150); }
  ok('Back closes the sheet, then the place, then leaves the app', seq.join() === 'true,true,false', seq.join());
  await page.click('#lb-opt'); await page.waitForTimeout(300); await page.click('#sheet-set'); await page.waitForTimeout(400);
  ok('Settings open from the gear and hold the data-source section', (await page.locator('#sheet-t').textContent()) === 'Settings' && await page.locator('#at-base').count() === 1);
  await page.selectOption('#set-units', 'km'); await page.waitForTimeout(300);
  ok('settings reach the recorder', (await phone()).calls.includes('configure'));
  await page.click('#sheet-x'); await page.click('#tab-near'); await page.waitForTimeout(2500);   // opening Near switches location on
  ok('Near tab lists what is close, nearest first', await page.locator('#near-list .nmitem').count() > 3 && /From where you are/.test(await page.locator('#near-st').innerText()), (await page.locator('#near-list .nmitem').count()) + ' rows; ' + (await page.locator('#near-st').innerText()).replace(/\s+/g, ' ').slice(0, 60) + '; ' + (await page.locator('#near-list .nmitem').first().innerText()).replace(/\s+/g, ' ').slice(0, 60));
  await page.selectOption('#near-al', '0'); await page.waitForTimeout(600);
  ok('Near me: switching the alert off reaches the recorder', ((await phone()).targets || {}).r === 0);
  await page.click('#lb-opt'); await page.waitForTimeout(300);
  await page.click('#sheet-x'); await page.click('#tab-log'); await page.waitForTimeout(300);
  // the photo details (data/photos.json) are not built into the app: they must come from the Atlas address, or pictures found on
  // Wikimedia Commons never show in the app and every other place asks Wikipedia each time (found November 25, 2026)
  { const ph = await page.evaluate(async () => { const b0 = window.ATLAS.base; window.ATLAS.setBase('http://localhost:8766/');
      try { const r = await window.ATLAS.fetch('data/photos.json'); const j = await r.json(); return { ok: r.ok, n: Object.keys(j.p || {}).length }; } catch (e) { return { err: String(e).slice(0, 80) }; } finally { window.ATLAS.setBase(b0); } });
    ok('the app gets the photo details from the Atlas address', ph.ok === true && ph.n > 100, JSON.stringify(ph)); }
  // ---- a place from a photo, with no walk recorded (the owner, December 5, 2026: "a way to add places from photos when no log is running. I took a
  //      photo of the playhouse after stopping the log and had no way to turn it into a place ... More, and then import photo")
  { const mine = () => page.evaluate(() => window.__atlasNM.sites().filter(x => x.mine).map(x => ({ id: x.id, name: x.name, lat: x.lat, lon: x.lon, mv: x.mv })));
    const far = (a, b) => Math.hypot((a[0] - b[0]) * 111195, (a[1] - b[1]) * 111195 * Math.cos(a[0] * Math.PI / 180));
    await page.evaluate(() => { const x = document.querySelector('#sheet-x'); if (x && !document.querySelector('#sheet').hidden) x.click(); }); await page.waitForTimeout(200);
    const n0 = (await mine()).length;
    await page.click('#lb-opt'); await page.waitForTimeout(400);
    ok('Map options has "Make a place from a photo"', await page.locator('#photo-place').count() === 1);
    await page.click('#photo-place'); await page.waitForTimeout(600);
    const pick = await page.evaluate(() => [...document.querySelectorAll('#sheet-b .pickph')].map(b => b.getAttribute('aria-label')));
    ok('it shows the phone\'s newest photos, newest first, and leaves the screenshot out', pick.length === 3 && /IMG_NOPLACE/.test(pick[0]) && /IMG_PLACE/.test(pick[1]) && /IMG_ATPLACE/.test(pick[2]), pick.join(' | '));
    await page.click('#sheet-b .pickph[data-id="9001"]'); await page.waitForTimeout(900);
    let M = await mine(); const made = M[M.length - 1];
    ok('picking a photo that says where it was taken makes a pin there', M.length === n0 + 1 && !!made && far([made.lat, made.lon], [42.8533, -73.8946]) < 2 && /^Photo spot/.test(made.name), JSON.stringify(made));
    ok('the pin\'s page opens with the photo on it', await page.evaluate(id => { const b = document.querySelector('#v-detail #phpin'); return !!b && b.querySelectorAll('.phs .ph').length === 1 && !document.querySelector('#v-detail').hidden; }, made && made.id));
    ok('and says the photo was added from the phone, with no walk to show', await page.evaluate(() => { const b = document.querySelector('#v-detail #phpin'); return !!b && /added from the phone/.test(b.textContent) && ![...b.querySelectorAll('button')].some(x => /Show the walk/.test(x.textContent)); }));
    await page.click('#tab-log'); await page.waitForTimeout(400);
    ok('no walk is listed for it in the Log tab', await page.evaluate(() => !/without a walk/i.test(document.querySelector('#v-log').textContent) && document.querySelectorAll('#v-log .logrow, #v-log .logitem').length === 0));
    await page.click('#lb-opt'); await page.waitForTimeout(300); await page.click('#photo-place'); await page.waitForTimeout(500);
    await page.click('#sheet-b .pickph[data-id="9001"]'); await page.waitForTimeout(800);
    ok('picking the same photo again opens its pin and makes no second one', (await mine()).length === n0 + 1 && await page.evaluate(id => location.hash === '#' + id, made.id));
    const mid = await page.evaluate(() => { const c = window.__atlasMap.getCenter(); return [c.lat, c.lng]; });
    await page.click('#lb-opt'); await page.waitForTimeout(300); await page.click('#photo-place'); await page.waitForTimeout(500);
    await page.click('#sheet-b .pickph[data-id="9002"]'); await page.waitForTimeout(900);
    M = await mine(); const loose = M[M.length - 1];
    ok('a photo with no place in it gets its pin in the middle of the map, to be moved', M.length === n0 + 2 && far([loose.lat, loose.lon], mid) < 30 && loose.mv === 1, JSON.stringify([loose, mid]));
    ok('and the app says so', /no location/i.test(await page.locator('#banner').innerText()));
    ok('the diary has both', (await page.evaluate(() => window.__atlasDbg.log().filter(x => x[1] === 'photo').map(x => x[2]))).filter(x => /IMG_PLACE|IMG_NOPLACE/.test(x)).length >= 2);
    // deleting such a pin takes its photo with it: there is no walk left to show the photo on
    const left = await page.evaluate(id => { window.__atlasTrack.unpin(id); const l = window.__atlasTrack.log('loose'); return { pins: window.__atlasNM.sites().filter(x => x.mine).length, media: l ? l.media.map(m => m.n) : null }; }, made.id);
    ok('deleting the pin takes its photo out of the app too', left.pins === n0 + 1 && !!left.media && !left.media.includes('IMG_PLACE.jpg') && left.media.includes('IMG_NOPLACE.jpg'), JSON.stringify(left)); }
    // a photo taken at a place the Atlas already has, one sent in by a reader (the owner, December 6, 2026: his photo of the tiles in the park
    // "did nothing", three times: each pick made a pin that stepped aside for the public place, so nothing opened and nothing could be found)
    const tip = await page.evaluate(() => { const b = window.__atlasNM.sites().find(x => x.tip && !x.mine); window.__atPlace = { la: b.lat + 0.00018, lo: b.lon }; return { id: b.id, name: b.name }; });
    await page.waitForTimeout(600);      // what is kept on the device is written a moment after a change
    const nBefore = await page.evaluate(() => JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).custom.length);
    const pick9005 = async () => { await page.click('#lb-opt'); await page.waitForTimeout(300); await page.click('#photo-place'); await page.waitForTimeout(500); await page.click('#sheet-b .pickph[data-id="9005"]'); await page.waitForTimeout(900); };
    await pick9005();
    const ask = await page.evaluate(() => ({ open: !!document.querySelector('#sheet-b #twin-open'), make: !!document.querySelector('#sheet-b #twin-make'), says: document.querySelector('#sheet-b').textContent, sheet: !document.querySelector('#sheet').hidden }));
    ok('a photo taken at a place the Atlas already has stops and asks: open that place, or make a pin of your own anyway', ask.sheet && ask.open && ask.make && ask.says.indexOf(tip.name) >= 0 && /already has/i.test(ask.says), JSON.stringify(ask).slice(0, 300));
    await page.waitForTimeout(600);
    ok('nothing is kept while it asks', await page.evaluate(n => JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).custom.length === n, nBefore));
    await page.click('#twin-open'); await page.waitForTimeout(900);
    const twin = await page.evaluate(() => ({ hash: location.hash, shown: !document.querySelector('#v-detail').hidden, kept: JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).custom.length, sheet: !document.querySelector('#sheet').hidden }));
    ok('"Open that place" opens it and makes no pin', twin.hash === '#' + tip.id && twin.shown && !twin.sheet && twin.kept === nBefore, JSON.stringify(twin));
    // the owner, the same day: "I'd like it to make a new pin, or at least have an option to make a new pin anyways, because it is a slightly different spot"
    await pick9005(); await page.click('#twin-make'); await page.waitForTimeout(1200);
    const own = await page.evaluate(() => { const u = JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')), id = location.hash.slice(1), s = window.__atlasNM.sites().find(x => x.id === id);
      return { id: id, mine: !!(s && s.mine), keep: !!(u.keep || {})[id], n: u.custom.length, photo: document.querySelectorAll('#v-detail #phpin .phs .ph').length, shown: !document.querySelector('#v-detail').hidden }; });
    ok('"Make my own pin here anyway" makes one that shows beside the Atlas\'s place, with the photo on it', own.mine && own.keep && own.n === nBefore + 1 && own.photo === 1 && own.shown, JSON.stringify(own));
    await pick9005();
    ok('and picking that photo again opens that pin, with no second one and no question', await page.evaluate(o => location.hash === '#' + o.id && !document.querySelector('#sheet-b #twin-make') && JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).custom.length === o.n, own));
    ok('the diary says which place it was, and what was chosen', await page.evaluate(id => { const L = window.__atlasDbg.log().filter(x => x[1] === 'photo' && /IMG_ATPLACE/.test(x[2])); return L.some(x => x[2].indexOf(id) >= 0) && L.some(x => /anyway/.test(x[2])); }, tip.id));
  // A photo for a pin that is already there (the owner, December 6, 2026: the church pin he had made lost its photo with its walk, and there
  // was no way to put one on it again). It is in the pin's own menu, so the page gains nothing until a photo is on it.
  { await page.evaluate(() => { const x = document.querySelector('#sheet-x'); if (x && !document.querySelector('#sheet').hidden) x.click(); }); await page.waitForTimeout(200);
    await page.evaluate(() => { const c = window.__atlasMap.getCenter(); window.__atlasNM.addMine({ id: 'my-church', mine: true, name: 'Church on the avenue', name2: '', town: '', years: '', reg: '', cat: 'worship', st: 'standing', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: c.lat + 0.0131, lon: c.lng + 0.0177, tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false }); location.hash = '#my-church'; });
    await page.waitForTimeout(900);
    const menuAdd = async () => { await page.click('#d-more'); await page.waitForTimeout(200); await page.locator('#d-menu [role=menuitem]', { hasText: 'Add a photo' }).click(); await page.waitForTimeout(700); };
    const st = () => page.evaluate(() => { const u = JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')), l = (u.logs || []).find(x => x.loose);
      return { hash: location.hash, on: ((l && l.media) || []).filter(m => m.pp === 'my-church').map(m => m.id), shown: document.querySelectorAll('#v-detail #phadd .phs .ph').length, says: (document.querySelector('#v-detail #phadd') || {}).textContent || '', sheet: !document.querySelector('#sheet').hidden }; });
    ok('a pin of my own has "Add a photo" in its menu', await page.evaluate(() => location.hash === '#my-church' && !document.querySelector('#v-detail').hidden) && await page.locator('#d-menu [role=menuitem]', { hasText: 'Add a photo' }).count() === 1);
    await menuAdd();
    const pk = await page.evaluate(() => ({ t: document.querySelector('#sheet-t').textContent, n: document.querySelectorAll('#sheet-b .pickph').length, says: document.querySelector('#sheet-b .pickp').textContent, sheet: !document.querySelector('#sheet').hidden }));
    ok('it opens the phone\'s photos, saying which pin they are for', pk.sheet && pk.t === 'Add a photo' && pk.n === 3 && /Church on the avenue/.test(pk.says), JSON.stringify(pk));
    await page.click('#sheet-b .pickph[data-id="9002"]'); await page.waitForTimeout(900);
    const a1 = await st();
    ok('a tap puts the photo on the pin: the page shows it, no new pin is made', a1.hash === '#my-church' && a1.on.join() === '9002' && a1.shown === 1 && /Added from the phone/.test(a1.says) && !a1.sheet, JSON.stringify(a1));
    await menuAdd(); await page.click('#sheet-b .pickph[data-id="9001"]'); await page.waitForTimeout(900);
    const a2 = await st();
    ok('a second photo joins the first', a2.on.sort().join() === '9001,9002' && a2.shown === 2, JSON.stringify(a2));
    await menuAdd();
    const used = await page.evaluate(() => [...document.querySelectorAll('#sheet-b .pickph.used')].map(b => b.dataset.id).sort().join());
    await page.click('#sheet-b .pickph[data-id="9002"]'); await page.waitForTimeout(900);
    const a3 = await st();
    ok('the picker marks the photos already on the pin, and a tap on one takes it off again', used === '9001,9002' && a3.on.join() === '9001' && a3.shown === 1, JSON.stringify([used, a3]));
    ok('the diary says what was added and taken off', await page.evaluate(() => { const L = window.__atlasDbg.log().filter(x => x[1] === 'photo' && /my-church/.test(x[2])); return L.some(x => /added/.test(x[2])) && L.some(x => /taken off/.test(x[2])); }));
    await page.evaluate(() => window.__atlasTrack.unpin('my-church')); await page.waitForTimeout(700);
    ok('deleting the pin takes its added photos out with it', await page.evaluate(() => { const u = JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')), l = (u.logs || []).find(x => x.loose); return !u.custom.some(x => x.id === 'my-church') && !((l && l.media) || []).some(m => m.pp === 'my-church'); }));
    const pub = await page.evaluate(() => { const b = window.__atlasNM.sites().find(x => !x.mine); location.hash = '#' + b.id; return b.id; }); await page.waitForTimeout(900);
    await page.click('#d-more'); await page.waitForTimeout(200);
    ok('a place of the Atlas\'s own has no such item', await page.evaluate(id => location.hash === '#' + id, pub) && await page.locator('#d-menu [role=menuitem]', { hasText: 'Add a photo' }).count() === 0);
    await page.keyboard.press('Escape'); await page.evaluate(() => { location.hash = ''; }); await page.waitForTimeout(300); }
  // "Things to try" in Settings: in the app the list holds what only the app can do
  await page.evaluate(() => { const x = document.querySelector('#sheet-x'); if (x && !document.querySelector('#sheet').hidden) x.click(); }); await page.waitForTimeout(200);
  await page.click('#lb-opt'); await page.waitForTimeout(300); await page.click('#sheet-set'); await page.waitForTimeout(400);
  ok('in the app, "Things to try" lists what only the app has', await page.evaluate(() => { const ids = [...document.querySelectorAll('#try-sec .tryrow')].map(r => r.dataset.id); return ids.includes('photo-place') && ids.includes('kept-photos'); }));      /* two that only the app has and that are still to be tried again ('blend-off' came out of the list once the owner had marked it as working, December 26, 2026) */
  await page.click('#sheet-x');
  // Places outside the Atlas's rule (December 23, 2026): their file is built into the app, so the switch works with no signal
  { const asked = []; page.on('request', r => { if (/data\/off\//.test(r.url())) asked.push(r.url()); });
    const n = await page.evaluate(() => (JSON.parse(document.getElementById('d-sites').textContent).off || {}).n || 0);
    await page.evaluate(() => window.__atlasSet('offPlaces', true)); await page.waitForFunction(() => window.__atlasNM.sites().some(x => x.off), null, { timeout: 8000 }).catch(() => {});
    const got = await page.evaluate(() => window.__atlasNM.sites().filter(x => x.off).length);
    ok('in the app, the places outside the rule come from a file built into it', n > 0 && got === n && asked.length >= 1 && asked.every(u => u.split('/data/off/')[0] + '/' === URL0.replace(/index\.html$/, '')), got + ' of ' + n + '; asked ' + asked.join(' '));
    await page.evaluate(() => window.__atlasSet('offPlaces', false)); await page.waitForTimeout(300); }
  ok('no script errors', errs.length === 0, errs.join(' | ').slice(0, 300));
  await browser.close(); console.log(fails.length ? fails.length + ' FAILED' : 'app smoke test passed'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
