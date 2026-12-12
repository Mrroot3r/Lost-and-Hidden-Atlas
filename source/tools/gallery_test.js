// A place's gallery, and odd finds inside a place (the owner, December 7, 2026: "a small gallery would be good, id like to have multiple
// pictures per place", and of odd finds: "Maybe they could be inside the pin or something?" ... "they should still show in map, the
// location data seems accurate enough its helpful").
// A place shows its first photograph as before. When it has more (data/photos.json, 'x': a place's further photographs, each with a few
// words, an odd-find mark and maybe a position of its own) the picture gets a counter and two arrows and can be swiped; the words and the
// credit change with it; the page does not hop. An odd find with a position is a small dot on the map when zoomed right in, and a tap
// on the dot opens the place at that photograph.
// Run it after changing photoBox(), photoBig(), galOf(), drawOdd() or how make.py writes 'x':
//   node tools/gallery_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + String(got).slice(0, 700) + ']')); if (!cond) fails.push(what); };
// three made-up pictures of different shapes, drawn by the browser itself
const PIC = (w, h, col) => `data:image/svg+xml;utf8,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><rect width="100%" height="100%" fill="${col}"/></svg>`)}`;
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  // the place's own first photograph is on Wikimedia, which a test machine may not reach: a drawn picture stands in for anything asked of it
  await c.route(/wikimedia\.org\//, r => r.fulfill({ status: 200, contentType: 'image/svg+xml', body: '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="506"><rect width="100%" height="100%" fill="#b0763a"/></svg>' }));
  const ready = async () => { await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(1200); };
  const go = async id => { await p.evaluate(i => { location.hash = '#' + window.__atlasNM.sites().find(q => !q.mine && q.id !== i && q.id !== 'joliet-iron-works').id; }, id); await p.waitForTimeout(600); await p.evaluate(i => { location.hash = '#' + i; }, id); await p.waitForTimeout(1100); };
  const gal = () => p.evaluate(() => { const f = document.querySelector('#v-detail .dphoto'); if (!f || f.hidden) return null; const i = f.querySelector('img'), n = f.querySelector('.galn'), w = f.querySelector('.galw');
    return { src: i ? i.getAttribute('src').slice(0, 60) : '', n: n ? n.textContent.trim() : '', prev: !!f.querySelector('.galprev'), next: !!f.querySelector('.galnext'), words: w ? w.textContent.replace(/\s+/g, ' ').trim() : '', cap: (f.querySelector('figcaption') || {}).textContent.replace(/\s+/g, ' ').trim(), h: Math.round(f.getBoundingClientRect().height), ih: i ? Math.round(i.getBoundingClientRect().height) : 0 }; });
  await p.goto(url + '#joliet-iron-works'); await ready();
  const J = await p.evaluate(() => { const s = window.__atlasNM.sites().find(q => q.id === 'joliet-iron-works'); return { lat: s.lat, lon: s.lon }; });
  await go('joliet-iron-works'); let G = await gal();
  ok('a place with one photograph shows it as before: no counter, no arrows', !!G && G.n === '' && !G.prev && !G.next && /Photo:/.test(G.cap), JSON.stringify(G));
  const one = G ? G.src : '';
  // three more: a wide one with words, a tall odd find with a position 25 m north of the pin, a plain one
  const rows = [[PIC(1280, 720, '#1d6fa5'), 1280, 720, 'Test Sender', 'CC BY 4.0', 'source/photos/own/x--1.jpg', 'Balcony railing', 0, null, null],
                [PIC(800, 1200, '#7a3b8f'), 800, 1200, 'Another Hand', 'CC BY 4.0', 'source/photos/own/x--2.jpg', 'Carved keystone over the door', 1, +(J.lat + 0.000225).toFixed(6), J.lon],
                [PIC(1000, 1000, '#3d8f5a'), 1000, 1000, 'Test Sender', 'CC BY 4.0', 'source/photos/own/x--3.jpg', '', 0, null, null]];
  await p.evaluate(r => window.__atlasPhotoMore('joliet-iron-works', r), rows); await go('joliet-iron-works'); G = await gal();
  ok('with more photographs it says "1 of 4" and has two arrows; the first is still the place\'s own', !!G && /^1 of 4$/.test(G.n) && G.prev && G.next && G.src === one, JSON.stringify(G));
  const h0 = G ? G.h : 0;
  await p.click('#v-detail .dphoto .galnext'); await p.waitForTimeout(300); G = await gal();
  ok('the next arrow shows the second, with its words and its own credit', !!G && /^2 of 4$/.test(G.n) && /^data:image\/svg/.test(G.src) && /Balcony railing/.test(G.words) && !/Odd find/.test(G.words) && /Photo: Test Sender · CC BY 4\.0/.test(G.cap) && /Lost & Hidden Atlas/.test(G.cap), JSON.stringify(G));
  await p.click('#v-detail .dphoto .galnext'); await p.waitForTimeout(300); G = await gal();
  ok('an odd find is labelled as one, beside its words', !!G && /^3 of 4$/.test(G.n) && /Odd find/.test(G.words) && /Carved keystone over the door/.test(G.words) && /Photo: Another Hand/.test(G.cap), JSON.stringify(G));
  ok('a tall picture is shown whole and the page does not hop: the picture\'s box keeps one height through the gallery', !!G && G.ih > 0 && Math.abs(G.h - h0) <= 22, JSON.stringify([h0, G]));
  await p.click('#v-detail .dphoto .galnext'); await p.waitForTimeout(250); await p.click('#v-detail .dphoto .galnext'); await p.waitForTimeout(300); G = await gal();
  ok('after the last comes the first again', !!G && /^1 of 4$/.test(G.n) && G.src === one, JSON.stringify(G));
  await p.click('#v-detail .dphoto .galprev'); await p.waitForTimeout(300); G = await gal();
  ok('and the other arrow goes back', !!G && /^4 of 4$/.test(G.n) && G.words === '', JSON.stringify(G));
  // a swipe on the picture
  { const r = await p.evaluate(() => { const i = document.querySelector('#v-detail .dphoto .galbox'); i.scrollIntoView({ block: 'center' }); const q = i.getBoundingClientRect(); return { x: q.left + q.width / 2, y: q.top + q.height / 2 }; });
    await p.evaluate(({ x, y }) => { const e = document.querySelector('#v-detail .dphoto .galbox'), ev = (t, X) => e.dispatchEvent(new PointerEvent(t, { bubbles: true, clientX: X, clientY: y, pointerId: 7, pointerType: 'touch' })); ev('pointerdown', x + 60); ev('pointerup', x - 60); }, r); await p.waitForTimeout(300); G = await gal();
    ok('a swipe to the left shows the next one', !!G && /^1 of 4$/.test(G.n), JSON.stringify(G)); }
  // large
  await p.click('#v-detail .dphoto .galnext'); await p.waitForTimeout(250); await p.click('#v-detail .dphoto .galnext'); await p.waitForTimeout(300);
  await p.evaluate(() => { const i = document.querySelector('#v-detail .dphoto img'), q = i.getBoundingClientRect(), ev = t => document.querySelector('#v-detail .dphoto .galbox').dispatchEvent(new PointerEvent(t, { bubbles: true, clientX: q.left + q.width / 2, clientY: q.top + q.height / 2, pointerId: 9, pointerType: 'touch' })); ev('pointerdown'); ev('pointerup'); }); await p.waitForTimeout(400);
  let B = await p.evaluate(() => { const n = document.querySelector('#photobig'); return n && !n.hidden ? { says: n.querySelector('p').textContent.replace(/\s+/g, ' ').trim(), src: n.querySelector('img').getAttribute('src').slice(0, 40), nav: !!n.querySelector('.pbnext') && !!n.querySelector('.pbprev'), n: (n.querySelector('.pbn') || {}).textContent || '' } : null; });
  ok('a tap shows that photograph large, with its words, its credit and the same arrows', !!B && /Carved keystone/.test(B.says) && /Photo: Another Hand/.test(B.says) && B.nav && /3 of 4/.test(B.n), JSON.stringify(B));
  await p.click('#photobig .pbnext'); await p.waitForTimeout(300);
  B = await p.evaluate(() => { const n = document.querySelector('#photobig'); return n && !n.hidden ? { says: n.querySelector('p').textContent.replace(/\s+/g, ' ').trim(), n: (n.querySelector('.pbn') || {}).textContent || '' } : null; });
  ok('the arrow there steps on without leaving the large view', !!B && /4 of 4/.test(B.n) && /Photo: Test Sender/.test(B.says), JSON.stringify(B));
  await p.click('#photobig .pbx'); await p.waitForTimeout(300); G = await gal();
  ok('and the page behind has followed it', !!G && /^4 of 4$/.test(G.n), JSON.stringify(G));
  const rowsN = await p.evaluate(() => new Set([...document.querySelectorAll('#d-tabs button')].map(x => Math.round(x.getBoundingClientRect().top))).size);
  ok('the block of buttons on the place page is no taller for it', rowsN <= 3, rowsN);

  // ---- a place with no photograph of its own but further ones: the first of those is shown
  const bare = await p.evaluate(() => { const S = window.__atlasNM.sites().filter(q => !q.mine); const t = S.find(q => window.__atlasPhotoOf(q) === 0) || S.find(q => window.__atlasPhotoOf(q) === undefined && !(q.links || []).some(l => /wikipedia/i.test(l[1] || ''))); return t ? t.id : null; });
  if (bare) { await p.evaluate(([i, r]) => window.__atlasPhotoMore(i, r), [bare, [rows[0], rows[2]]]); await go(bare); G = await gal();
    ok('a place with no first photograph shows its further ones', !!G && /^1 of 2$/.test(G.n) && /Balcony railing/.test(G.words), JSON.stringify([bare, G])); }
  else ok('a place with no first photograph shows its further ones', false, 'no such place in this build');

  // ---- an odd find with a position: a dot on the map when zoomed right in
  await p.evaluate(() => { location.hash = ''; }); await p.waitForTimeout(400);
  const dots = () => p.evaluate(() => window.__atlasOdd());
  await p.evaluate(j => window.__atlasMap.setView([j.lat, j.lon], 15, { animate: false }), J); await p.waitForTimeout(900);
  let D = await dots();
  ok('zoomed out, an odd find inside a place has no dot of its own', !!D && D.on === 0 && D.all >= 1, JSON.stringify(D));
  await p.evaluate(j => window.__atlasMap.setView([j.lat, j.lon], 18, { animate: false }), J); await p.waitForTimeout(1200); D = await dots();
  ok('zoomed right in, it has one, at its own position', !!D && D.on === 1 && Math.abs(D.at[0][0] - (J.lat + 0.000225)) < 1e-5, JSON.stringify(D));
  await p.evaluate(() => window.__atlasOddTap(0)); await p.waitForTimeout(1200); G = await gal();
  ok('a tap on the dot opens the place at that photograph', /joliet-iron-works/.test(await p.evaluate(() => location.hash)) && !!G && /^3 of 4$/.test(G.n) && /Carved keystone/.test(G.words), JSON.stringify([await p.evaluate(() => location.hash), G]));
  // an old view of a town (tools/oldview.py; the owner, December 11, 2026): the eleventh value is when it was taken
  const oldrow = [PIC(1400, 900, '#8a7a5a'), 1400, 900, 'John C. H. Grabill', 'Public domain', 'https://commons.wikimedia.org/wiki/File:Deadwood_1890.jpg', 'The town from the hill above it', 0, null, null, 'about 1890'];
  await p.evaluate(([r, r2]) => window.__atlasPhotoMore('joliet-iron-works', [r, r2]), [oldrow, rows[0]]); await go('joliet-iron-works');
  const pick = async want => { for (let i = 0; i < 4; i++) { const g = await gal(); if (g && want.test(g.words)) return g; await p.click('#v-detail .dphoto .galnext'); await p.waitForTimeout(250); } return await gal(); };
  G = await pick(/The town from the hill/);
  const tag = await p.evaluate(() => { const t = document.querySelector('#v-detail .dphoto .galw .galold'); return t ? t.textContent : ''; });
  ok('an old view is labelled as one, with when it was taken and what it shows', /Old view/.test(tag) && !!G && /About 1890/.test(G.words) && /The town from the hill above it/.test(G.words), JSON.stringify([tag, G && G.words]));
  ok('it is credited to its photographer and to Wikimedia Commons', !!G && /Photo: John C\. H\. Grabill · Public domain · Wikimedia Commons/.test(G.cap), G && G.cap);
  G = await pick(/Balcony railing/);
  ok('a photograph that is not an old view carries no such label', !!G && !/Old view|About 1890/.test(G.words) && !(await p.evaluate(() => !!document.querySelector('#v-detail .dphoto .galw .galold'))), G && G.words);
  if (bare) { await p.evaluate(([i, r]) => window.__atlasPhotoMore(i, [r]), [bare, oldrow]); await go(bare); G = await gal();
    ok('a town whose only picture is its old view shows it, labelled', !!G && /Old view/.test(G.words) && /About 1890/.test(G.words) && G.n === '', JSON.stringify(G)); }
  ok('no script errors', errs.length === 0, errs.join(' | '));
  await b.close();
  console.log(fails.length ? '\n' + fails.length + ' FAILED' : '\ngallery test passed'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
