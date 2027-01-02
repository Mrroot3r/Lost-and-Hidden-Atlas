// The page fetches a place's old map from the shelf that holds it (January 2027). The old-map pictures were two thirds of the
// published site, which had passed the 1 GB GitHub allows, so they live in four repositories of their own, each with a site
// (tools/topo_shelf.py says how a picture gets there; tools/topo_shelf_test.py and tools/shelf_test.py check that). In the page's
// data a place whose picture is on a shelf carries the shelf's number (tm.s), and the page's data gives the shelves' address once
// (tsh, with {n} for the number). This test marks a place as shelved in the open page and watches where the picture is asked for.
//   - the website: a shelved place's picture comes from the shelf's address, under its stamp, for the overlay on the map and for
//     the picture on the place page; a place that is not shelved asks the Atlas's own topo/ folder, as before
//   - the Android app's page (second address): the same, and the picture is kept on the phone, so the next time nothing is asked
// The shelves themselves are never asked: their address is answered here.
//   node tools/shelfpage_test.js http://localhost:8766/index.html [http://localhost:8772/]
const { chromium, devices } = require('playwright');
const WEB = process.argv[2] || 'http://localhost:8766/index.html', APP = process.argv[3] || '';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
(async () => {
  const b = await chromium.launch(); const errs = [];
  const PIC = Buffer.from(await (await fetch(WEB.replace(/[^/]*$/, 'topo/bannerman.webp'))).arrayBuffer());      // a real picture to answer with: the tests' places keep theirs in the Atlas
  ok('(the Atlas keeps the pictures of the places the tests use)', PIC.length > 2000 && PIC.slice(8, 12).toString() === 'WEBP', PIC.length);
  const open = async (url, opt, base) => { const c = await b.newContext(Object.assign({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, serviceWorkers: 'block' }, opt || {})), p = await c.newPage(); p.on('pageerror', e => errs.push(String(e.message)));
    if (base) await c.addInitScript(x => { try { localStorage.setItem('atlas-base', x); } catch (e) {} }, base);
    const asked = []; p.on('request', r => { const u = r.url(); if (/\/topo\/[^/]+\.webp/.test(u)) asked.push(u); });
    await c.route(/^https:\/\/mrroot3r\.github\.io\/Lost-and-Hidden-Atlas-maps-\d+\//, r => r.fulfill({ status: 200, contentType: 'image/webp', headers: { 'access-control-allow-origin': '*' }, body: PIC }));
    await p.goto(url); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 1000, null, { timeout: 90000 }); return { c, p, asked }; };
  // mark a place as being on shelf n, as the build does when the shelf's site lists its picture: its whole record first, so the mark is not written over
  const shelve = (p, id, n) => p.evaluate(async ([id, n]) => { await window.__atlasNM.need(id); const s = window.__atlasNM.sites().find(x => x.id === id); s.tm.s = n; return { v: s.tm.v, y: s.tm.y, tsh: window.__atlasNM.shelves() }; }, [id, n]);
  const overlay = async p => { await p.waitForFunction(() => { const i = document.querySelector('.leaflet-hist-pane img'); return i && i.complete && i.naturalWidth > 0; }, null, { timeout: 15000 }).catch(() => {}); return p.evaluate(() => { const i = document.querySelector('.leaflet-hist-pane img'); return i ? { src: i.src, w: i.naturalWidth } : null; }); };
  const histOn = p => p.evaluate(() => { const u = JSON.parse(localStorage.getItem('lost-hidden-atlas-v1') || '{}'); return !u.ui || u.ui.hist !== false; });

  // ---- the website
  { const { c, p, asked } = await open(WEB);
    const m = await shelve(p, 'bannerman', 2);
    ok('the page\'s data gives the shelves\' address once, with {n} for a shelf\'s number', typeof m.tsh === 'string' && m.tsh.indexOf('{n}') > 0 && /^https:\/\//.test(m.tsh), m.tsh);
    await p.evaluate(() => { location.hash = '#bannerman'; }); const o = await overlay(p), want = 'https://mrroot3r.github.io/Lost-and-Hidden-Atlas-maps-2/topo/bannerman.webp?' + m.v;
    ok('a shelved place\'s old map is laid over the map from its shelf\'s address, under the picture\'s stamp', !!o && o.src === want && o.w > 100, JSON.stringify(o));
    ok('and the Atlas\'s own folder is not asked for it', asked.indexOf(want) >= 0 && !asked.some(u => u.indexOf('github.io') < 0 && /\/topo\/bannerman\.webp/.test(u)), asked.join(' '));
    // the picture on the place page (Maps & links)
    await p.evaluate(() => { const t = document.querySelector('#t-links'); if (t) t.click(); }); await p.waitForTimeout(500);
    const pic = await p.evaluate(() => { const i = [...document.querySelectorAll('#d-links img')].find(x => /USGS map/.test(x.alt)); return i ? i.src : ''; });
    ok('the old map\'s picture on the place page comes from the shelf too', pic === want, pic);
    // a place that is not on a shelf
    asked.length = 0; const j = await p.evaluate(async () => { await window.__atlasNM.need('joliet-iron-works'); const s = window.__atlasNM.sites().find(x => x.id === 'joliet-iron-works'); return { v: s.tm.v, s: s.tm.s || 0 }; });
    await p.evaluate(() => { location.hash = '#joliet-iron-works'; }); await p.waitForFunction(v => { const i = document.querySelector('.leaflet-hist-pane img'); return i && i.src.indexOf('joliet-iron-works') > 0 && i.complete && i.naturalWidth > 0; }, j.v, { timeout: 15000 }).catch(() => {});
    const o2 = await p.evaluate(() => { const i = document.querySelector('.leaflet-hist-pane img'); return i ? i.src : ''; });
    ok('a place that is not on a shelf asks the Atlas\'s own topo/ folder, as before', j.s === 0 && o2 === WEB.replace(/[^/]*$/, 'topo/joliet-iron-works.webp?' + j.v) && !asked.some(u => u.indexOf('github.io') >= 0), JSON.stringify([j, o2, asked]));
    await c.close(); }

  // ---- the Android app's page
  if (APP) { const { c, p, asked } = await open(APP, { ...devices['Pixel 7'], serviceWorkers: 'block' }, 'http://localhost:9/');      // an Atlas address that does not answer: the app must not go looking for newer places during the test
    const m = await shelve(p, 'bannerman', 3), want = 'https://mrroot3r.github.io/Lost-and-Hidden-Atlas-maps-3/topo/bannerman.webp?' + m.v;
    await p.evaluate(() => { location.hash = '#bannerman'; }); const o = await overlay(p);
    ok('in the app, a shelved place\'s old map is fetched from its shelf\'s address', !!o && /^blob:/.test(o.src) && o.w > 100 && asked.filter(u => u === want).length === 1 && !asked.some(u => u !== want && /bannerman\.webp/.test(u)), JSON.stringify([o, asked]));
    const kept = await p.evaluate(async () => (await (await caches.open('atlas-topo')).keys()).map(r => r.url));
    ok('and kept on the phone', kept.some(u => /bannerman/.test(u)), kept.join(' '));
    asked.length = 0; await p.evaluate(() => { location.hash = '#joliet-iron-works'; }); await p.waitForTimeout(1500); await p.evaluate(() => { location.hash = '#bannerman'; }); const o3 = await overlay(p);
    ok('opened again, it comes from the phone and the shelf is not asked', !!o3 && /^blob:/.test(o3.src) && !asked.some(u => u === want), JSON.stringify([o3, asked]));
    await c.close(); }

  ok('no errors on the page', errs.length === 0, errs.join(' | '));
  console.log('\n' + (fails.length ? fails.length + ' FAILED' : 'shelf page test: all passed')); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
