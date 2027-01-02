// A place's write-up comes when it is wanted (January 2027). The page held every place whole and was 62 MB; the owner timed a direct
// link at two minutes on a first visit ("if I'm clicking a link to a direct place, it should load really fast ... I want the first
// experience to be better too"). The page now holds what the map, the list and the filters read, and a place's write-up, sources and
// pin note are fetched from data/p/ when the place is opened (tools/make.py, "a place in two parts" in app.js; tools/parts_test.py
// checks the files themselves).
//   - a direct link fetches one file of data/p/ and shows the place whole;
//   - the filters that read the old map and the build dates work before any write-up is here;
//   - words typed in the search box are found in names at once and in the write-ups once those are in;
//   - with no connection the place says so and offers to try again, and Back still works.
// Run it after changing need(), needAll(), select(), selWait(), wantAll(), qMore() or the split in tools/make.py:
//   node tools/parts_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
(async () => {
  const b = await chromium.launch(); const errs = [];
  // no service worker here: the test counts and blocks the page's own fetches (tools/sw_test.js covers what sw.js keeps)
  const open = async (hash) => { const c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, serviceWorkers: 'block' }), p = await c.newPage(); p.on('pageerror', e => errs.push(String(e.message)));
    const got = []; p.on('request', r => { const m = /data\/p\/([0-9a-f]{2})-[0-9a-f]{8}\.json/.exec(r.url()); if (m) got.push(m[1]); });
    await p.goto(url + (hash || '')); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 1000, null, { timeout: 90000 }); return { c, p, got }; };
  const page = p => p.evaluate(() => { const d = document.querySelector('#v-detail'); return { shown: !!d && !d.hidden, waiting: !!document.querySelector('#d-wait'), failed: !!document.querySelector('#d-wait-fail'), text: d ? d.textContent.length : 0, name: d && d.querySelector('h2') ? d.querySelector('h2').textContent : '', view: ['list', 'detail'].filter(k => !document.querySelector('#v-' + k).hidden).join(',') }; });

  // ---- a direct link: one small fetch, and the place is whole
  { const { c, p, got } = await open('#bannerman');
    await p.waitForFunction(() => { const d = document.querySelector('#v-detail'); return d && !d.hidden && !document.querySelector('#d-wait') && d.textContent.length > 400; }, null, { timeout: 20000 }).catch(() => {});
    const P = await page(p), st = await p.evaluate(() => { const N = window.__atlasNM, s = N.sites().find(x => x.id === 'bannerman'), pr = N.parts(); return { pb: pr.pb.length, have: pr.have, of: pr.of('bannerman'), whole: N.whole('bannerman'), story: (s.story || '').length, links: (s.links || []).length, left: N.sites().filter(x => !x.mine && !N.whole(x.id)).length, all: N.sites().length }; });
    ok('a direct link opens the place, with its write-up', P.shown && !P.waiting && /Bannerman/.test(P.name) && st.story > 200 && st.links > 0 && P.text > st.story, JSON.stringify([P, st.story, st.links]));
    ok('it fetched one file of data/p/, the one the place\'s id sums to', got.length === 1 && got[0] === st.of && st.have === 1, JSON.stringify([got, st.of, st.have]));
    ok('that place is whole now, and nearly all the others are not fetched', st.whole && st.left > st.all * 0.98, JSON.stringify([st.whole, st.left, st.all]));
    // the filters that read the old map and the build dates, with no write-up fetched
    const F = await p.evaluate(() => { const S = window.__atlasNM.sites(); return { tm: S.filter(s => s.tm).length, fast: S.filter(s => s.bd && s.bd.q).length, imp: S.filter(s => s.bd && s.bd.i).length, hi: S.filter(s => s.bd && s.bd.hi != null).length }; });
    ok('the page still knows which places have an old map, were built fast or seem impossible', F.tm > 1000 && F.fast > 100 && F.imp > 10 && F.hi > 100, JSON.stringify(F));
    // from the list: another place, another file
    await p.click('#tab-list'); await p.waitForTimeout(300); if ((await page(p)).view !== 'list') { await p.click('#tab-list'); await p.waitForTimeout(300); }
    const row = await p.evaluate(() => { const N = window.__atlasNM; const r = [...document.querySelectorAll('#list > li > button.item')].find(x => !N.whole(x.dataset.id)); if (!r) return null; r.scrollIntoView({ block: 'center' }); return r.dataset.id; });
    await p.tap('#list > li > button.item[data-id="' + row + '"]'); await p.waitForFunction(() => { const d = document.querySelector('#v-detail'); return d && !d.hidden && !document.querySelector('#d-wait') && d.textContent.length > 300; }, null, { timeout: 15000 }).catch(() => {});
    const P2 = await page(p), st2 = await p.evaluate(id => ({ whole: window.__atlasNM.whole(id), hash: decodeURIComponent(location.hash.slice(1)), have: window.__atlasNM.parts().have }), row);
    ok('a place tapped in the list opens whole too', !!row && P2.shown && !P2.waiting && st2.whole && st2.hash === row && st2.have <= 2, JSON.stringify([row, P2, st2]));
    await c.close(); }

  // ---- a word that is only in a write-up: found once the write-ups are in
  let word = '', wid = '';
  { const { c, p } = await open(''); await p.evaluate(() => window.__atlasNM.all());
    const pick = await p.evaluate(() => { const S = window.__atlasNM.sites().filter(s => !s.mine), cnt = new Map(), own = new Map();
      const slim = s => [s.name, s.name2, s.town, s.years, Array.isArray(s.tags) ? s.tags.join(' ') : s.tags, (s.ar || []).join(' '), (s.bb || []).join(' '), s.sx, s.hrs].filter(Boolean).join(' ').toLowerCase();
      const thin = new Set(); S.forEach(s => slim(s).split(/[^a-z]+/).forEach(w => thin.add(w)));
      S.forEach(s => { new Set(String(s.story || '').toLowerCase().split(/[^a-z]+/).filter(w => w.length >= 11)).forEach(w => { cnt.set(w, (cnt.get(w) || 0) + 1); own.set(w, s.id); }); });
      for (const [w, n] of cnt) { if (n === 1 && !thin.has(w) && ![...thin].some(t => t.indexOf(w) >= 0)) { const s = S.find(x => x.id === own.get(w)); const rest = [s.look, s.hook, s.accn].filter(Boolean).join(' ').toLowerCase(); if (rest.indexOf(w) < 0) return { w: w, id: s.id, n: S.filter(x => [x.story, x.look, x.hook, x.accn, x.name, x.town].filter(Boolean).join(' ').toLowerCase().indexOf(w) >= 0).length }; } } return null; });
    ok('(a word is found that one place\'s write-up has and no name or town does)', !!pick && pick.n >= 1, JSON.stringify(pick));
    if (pick) { word = pick.w; wid = pick.id; } await c.close(); }
  if (word) { const { c, p, got } = await open('');
    // make the files slow, so the list is read before they are in
    await p.route(/data\/p\//, async r => { await new Promise(res => setTimeout(res, 25)); r.continue(); });
    await p.fill('#q', word); await p.evaluate(() => document.querySelector('#q').blur()); await p.waitForTimeout(500);
    const A = await p.evaluate(() => ({ n: window.__atlasNM.visible().length, have: window.__atlasNM.parts().have, bar: getComputedStyle(document.querySelector('.findbar .field')).getPropertyValue('--qp').trim(), more: !document.querySelector('#q-more').hidden }));
    ok('while the write-ups are still coming, the line under the box shows it and no note takes room', A.have < 256 && /^[1-9]\d*%$/.test(A.bar) && !A.more, JSON.stringify(A));
    await p.waitForFunction(() => window.__atlasNM.parts().have === 256, null, { timeout: 60000 }).catch(() => {}); await p.waitForTimeout(700);
    const B = await p.evaluate(id => ({ ids: window.__atlasNM.visible().map(s => s.id), have: window.__atlasNM.parts().have, bar: getComputedStyle(document.querySelector('.findbar .field')).getPropertyValue('--qp').trim(), rows: [...document.querySelectorAll('#list > li > button.item')].map(x => x.dataset.id), left: window.__atlasNM.sites().filter(x => !x.mine && !window.__atlasNM.whole(x.id)).length }), wid);
    ok('all 256 files were fetched, once each, and every place is whole', B.have === 256 && new Set(got).size === 256 && got.length === 256 && B.left === 0, JSON.stringify([B.have, got.length, new Set(got).size, B.left]));
    ok('the place whose write-up has the word is found, and it is in the list', B.ids.indexOf(wid) >= 0 && B.rows.indexOf(wid) >= 0, JSON.stringify([word, wid, B.ids.slice(0, 4), B.rows.slice(0, 4)]));
    ok('it was not found before its write-up came, or was already in by then', A.n <= B.ids.length, JSON.stringify([A.n, B.ids.length]));
    ok('the line under the box is gone when they are all in', B.bar === '0%', B.bar);
    await c.close(); }

  // ---- no connection: the place says so, Try again works when the connection is back, and Back goes back
  { const { c, p } = await open(''); let down = true;
    await p.route(/data\/p\//, r => down ? r.abort() : r.continue());
    const id = await p.evaluate(() => document.querySelector('#list > li > button.item').dataset.id);
    await p.tap('#list > li:nth-child(1) > button.item'); await p.waitForFunction(() => document.querySelector('#d-wait-fail'), null, { timeout: 15000 }).catch(() => {});
    const P = await page(p);
    ok('with the write-up out of reach the place says so, under its name, and offers to try again', P.shown && P.failed && P.name.length > 2 && !!(await p.$('#d-wait-again')), JSON.stringify(P));
    await p.click('#d-wait button:has-text("Back")'); await p.waitForTimeout(300);
    ok('Back goes back to the list', (await page(p)).view === 'list', JSON.stringify(await page(p)));
    await p.tap('#list > li:nth-child(1) > button.item'); await p.waitForFunction(() => document.querySelector('#d-wait-fail'), null, { timeout: 15000 }).catch(() => {});
    down = false; await p.click('#d-wait-again'); await p.waitForFunction(() => { const d = document.querySelector('#v-detail'); return d && !d.hidden && !document.querySelector('#d-wait') && d.textContent.length > 300; }, null, { timeout: 15000 }).catch(() => {});
    const P2 = await page(p), h = await p.evaluate(() => decodeURIComponent(location.hash.slice(1)));
    ok('Try again opens the place once the connection is back', P2.shown && !P2.waiting && h === id, JSON.stringify([P2, h, id]));
    await c.close(); }

  ok('no errors on the page', errs.length === 0, errs.join(' | '));
  console.log('\n' + (fails.length ? fails.length + ' FAILED' : 'parts test: all passed')); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
