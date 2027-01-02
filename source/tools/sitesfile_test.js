// The page in a browser now that the places are a file beside it, data/sites.js (January 2, 2027; tools/make.py, tools/sitesjs.py).
// The owner, of a second sooner on a phone for every page opened: "I think we should do that." The page used to hold the list of
// places, 15 MB that had to be read before anything else could be fetched or shown. What must hold in a browser:
//   - a first visit fetches a small page and, beside it, the places; a link to a place opens that place;
//   - tests and the app still find the places' text in the page's d-sites block once it has started;
//   - when the file does not arrive (a dropped connection on a first visit) the page says so and offers Reload, and Reload works;
//   - a second visit with no signal opens from the copy kept on the device, places and all (sw.js keeps the file with the page).
// The build's side is tools/sitesfile_test.py; the Android app taking newer places from the file is tools/app_parts.js.
//   node tools/sitesfile_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
const PHONE = { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true };
const up = p => p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 1000, null, { timeout: 90000 });
(async () => {
  const b = await chromium.launch();
  // ---- a first visit, by a link to a place
  { const c = await b.newContext({ ...PHONE, serviceWorkers: 'block' }), p = await c.newPage(), errs = [], got = {};
    p.on('pageerror', e => errs.push(String(e.message)));
    p.on('response', async r => { const u = r.url().replace(/^https?:\/\/[^/]+\//, ''); if (/^(index\.html)?([?#].*)?$/.test(u)) got.page = (await r.body().catch(() => Buffer.alloc(0))).length; if (u.indexOf('data/sites.js') === 0) got.data = u; });
    await p.goto(url + '#pig-rock-speculator'); await up(p);
    await p.waitForFunction(() => { const d = document.querySelector('#v-detail'); return d && !d.hidden && !document.querySelector('#d-wait'); }, null, { timeout: 30000 }).catch(() => {});
    ok('the page that comes is small: under 1.5 MB (it was 15 MB)', got.page > 50000 && got.page < 1.5e6, got.page);
    ok('the places come beside it, in data/sites.js with the build\'s stamp in the address', /^data\/sites\.js\?v=\d+$/.test(got.data || ''), got.data);
    const st = await p.evaluate(() => { const t = document.getElementById('d-sites').textContent; let D = {}; try { D = JSON.parse(t); } catch (e) {} const d = document.querySelector('#v-detail'); return { n: (D.sites || []).length, app: window.__atlasNM.sites().length, v: D.v, open: !!d && !d.hidden, title: d ? (d.querySelector('h2') || {}).textContent || '' : '', nodata: !!document.querySelector('#nodata') }; });
    ok('the page\'s d-sites block holds the places\' text once the page has started, as tests and the app expect', st.n > 1000 && st.n === st.app && (got.data || '').endsWith('v=' + st.v), JSON.stringify(st));
    ok('a link to a place opens that place', st.open && /Pig Rock/i.test(st.title), JSON.stringify(st));
    ok('nothing is said about places not loading, and no errors', !st.nodata && errs.length === 0, errs.join(' | '));
    await c.close(); }
  // ---- the file does not arrive
  { const c = await b.newContext({ ...PHONE, serviceWorkers: 'block' }), p = await c.newPage(), errs = []; let block = true, loads = 0;
    p.on('pageerror', e => errs.push(String(e.message))); p.on('framenavigated', f => { if (f === p.mainFrame()) loads++; });
    await p.route('**/data/sites.js*', r => block ? r.abort() : r.continue());
    await p.goto(url); await p.waitForSelector('#nodata', { timeout: 30000 }).catch(() => {});
    const box = await p.evaluate(() => { const n = document.querySelector('#nodata'), g = n && n.querySelector('button'), r = n && n.getBoundingClientRect(); return n ? { text: n.textContent, button: g ? g.textContent : '', tall: g ? Math.round(g.getBoundingClientRect().height) : 0, in: r.left >= 0 && r.right <= innerWidth && r.top >= 0 && r.bottom <= innerHeight, role: n.getAttribute('role') } : null; });
    ok('when the places do not arrive the page says so, in a box that fits a phone', !!box && /places did not load/i.test(box.text) && box.in && box.role === 'alert', JSON.stringify(box));
    ok('... with a Reload button big enough to tap', !!box && box.button === 'Reload' && box.tall >= 36, JSON.stringify(box));
    ok('... and the only error is that one, named plainly', errs.length === 1 && /places did not load/i.test(errs[0]), errs.join(' | '));
    block = false; const before = loads;
    if (box) { await p.click('#nodata button'); await up(p).catch(() => {}); }
    const after = await p.evaluate(() => ({ n: window.__atlasNM ? window.__atlasNM.sites().length : 0, nodata: !!document.querySelector('#nodata') })).catch(() => ({ n: 0 }));
    ok('Reload loads the page again, and with the file there the places are in and the box is gone', loads > before && after.n > 1000 && !after.nodata, JSON.stringify([loads, before, after]));
    await c.close(); }
  // ---- a second visit with no signal: the kept copy has the places
  { const c = await b.newContext({ ...PHONE }), p = await c.newPage(), errs = [];
    p.on('pageerror', e => errs.push(String(e.message)));
    await p.goto(url); await up(p);
    const kept = await p.evaluate(async () => { await navigator.serviceWorker.ready; for (let i = 0; i < 100; i++) { const ks = (await caches.keys()).filter(k => k.indexOf('atlas-shell-') === 0); for (const k of ks) { const urls = (await (await caches.open(k)).keys()).map(r => r.url.replace(/^https?:\/\/[^/]+\//, '')); if (urls.some(u => u.indexOf('data/sites.js?v=') === 0) && navigator.serviceWorker.controller) return urls.sort(); } await new Promise(r => setTimeout(r, 300)); } return []; });
    ok('the copy kept on the device holds the page, the app, the map library and the places', kept.some(u => u.indexOf('data/sites.js?v=') === 0) && kept.some(u => u.indexOf('app.js?v=') === 0) && kept.some(u => u.indexOf('leaflet.js') === 0) && kept.length >= 4, kept.join(' '));
    await c.setOffline(true); let opened = true;
    await p.reload().catch(() => { opened = false; }); if (opened) await up(p).catch(() => { opened = false; });
    const off = opened ? await p.evaluate(() => ({ n: window.__atlasNM.sites().length, nodata: !!document.querySelector('#nodata') })) : { n: 0 };
    ok('with no signal the page opens again from that copy, places and all', opened && off.n > 1000 && !off.nodata, JSON.stringify(off));
    ok('no errors on that page', errs.length === 0, errs.join(' | '));
    await c.close(); }
  console.log('\n' + (fails.length ? fails.length + ' FAILED' : 'sites file page test: all passed')); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
