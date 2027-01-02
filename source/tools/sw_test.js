// The page opens from the copy kept on the device (the owner, January 1, 2027: "even though I've opened the Atlas on this browser multiple
// times, it still takes like 30 seconds to load. And that's too long. Like if I'm clicking a link to a direct place, it should load
// really fast"). The page held every place and was 62 MB; sw.js fetched it fresh at every visit, so every visit waited for all of it.
// Now sw.js answers with the copy it has, and the next build is fetched behind the reader's back: when it is in, the page says "Newer
// places are in" and Reload opens it at once.
// This test serves a build itself, because it has to make the site slow and then put a newer build out:
//   node tools/sw_test.js [the built site's folder, default dist/web beside tools/]
// Run it after changing src/sw.js, the registration of sw.js or siteNew() in app.js, or how make.py stamps the version.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const DIR = path.resolve(process.argv[2] || path.join(__dirname, '..', 'dist', 'web')), PORT = 8793, URL0 = 'http://localhost:' + PORT + '/';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
const TYPES = { html: 'text/html; charset=utf-8', js: 'text/javascript', json: 'application/json', css: 'text/css', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', svg: 'image/svg+xml' };
(async () => {
  const VJ = JSON.parse(fs.readFileSync(path.join(DIR, 'version.json'), 'utf8')), V1 = VJ.w || VJ.v, V2 = String(Number(V1) + 1);      // w: the build's stamp since the places went out in two parts (v stays '0' for older Android apps)
  // what the site is doing: slow = ms it takes to hand over the page after saying it has one; v2 = a newer build is out; down = no answer at all
  const site = { slow: 0, v2: false, down: false, pages: 0 };
  let page2 = null; const stamp = s => s.split(V1).join(V2);
  const srv = http.createServer((q, r) => { if (site.down) { q.socket.destroy(); return; }
    let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html'; const f = path.join(DIR, p);
    if (!f.startsWith(DIR) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); r.end('no'); return; }
    const ext = f.split('.').pop(), isPage = /index\.html$/.test(f), small = isPage || /(sw\.js|version\.json)$/.test(f);
    let body = fs.readFileSync(f); if (site.v2 && small) { if (isPage) { page2 = page2 || Buffer.from(stamp(body.toString('utf8'))); body = page2; } else body = Buffer.from(stamp(body.toString('utf8'))); }
    r.writeHead(200, { 'content-type': TYPES[ext] || 'application/octet-stream', 'cache-control': 'no-cache' });
    if (isPage) { site.pages++; r.flushHeaders(); setTimeout(() => r.end(body), site.slow); } else r.end(body); });
  await new Promise(res => srv.listen(PORT, res));
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  // a visit: from an empty tab, so that it is a real load of the page and not a move within the one already open
  const open = async (limit) => { await p.goto('about:blank'); const t0 = Date.now(); await p.goto(URL0 + '#bannerman', { waitUntil: 'commit', timeout: 120000 });
    await p.waitForFunction(() => { const d = document.querySelector('#v-detail'); return d && !d.hidden && !document.querySelector('#d-wait') && d.textContent.length > 400 && /Bannerman/.test(d.textContent); }, null, { timeout: limit || 120000 }).catch(() => {});
    const shown = await p.evaluate(() => { const d = document.querySelector('#v-detail'); return !!(d && !d.hidden && !document.querySelector('#d-wait') && d.textContent.length > 400 && /Bannerman/.test(d.textContent)); }).catch(() => false); return { ms: Date.now() - t0, shown: shown }; };
  const ver = () => p.evaluate(() => { const s = [...document.scripts].find(x => /app\.js\?v=/.test(x.src)); return s ? s.src.split('v=')[1] : ''; });
  const box = () => p.evaluate(() => { const n = document.querySelector('#sitenew'); return n && !n.hidden ? n.textContent : ''; });
  const kept = () => p.evaluate(async () => { const ks = await caches.keys(); for (const k of ks) { if (k.indexOf('atlas-shell-') === 0 && await (await caches.open(k)).match('./')) return k; } return ''; });

  // ---- a first visit: the page comes from the site, and a copy is kept
  const A = await open();
  ok('a first visit opens the place', A.shown, JSON.stringify(A));
  await p.waitForFunction(() => navigator.serviceWorker && navigator.serviceWorker.controller, null, { timeout: 60000 }).catch(() => {});
  let k1 = ''; for (let i = 0; i < 60 && !k1; i++) { k1 = await kept(); if (!k1) await p.waitForTimeout(500); }
  ok('a copy of the page is kept on the device', k1 === 'atlas-shell-' + V1, k1);
  await p.waitForTimeout(1500);
  ok('a first visit is not told that newer places are in', (await box()) === '', await box());
  // another file of the site, opened in the tab by its own address, is that file: only the page's own address is answered with the kept page
  { await p.goto(URL0.replace(/[^/]*$/, 'version.json')); const t = await p.evaluate(() => document.body.innerText).catch(() => ''); let j = null; try { j = JSON.parse(t); } catch (e) {}
    ok('another file of the site opened in the tab is that file, not the page', !!j && j.places > 100 && !(await p.$('#map')), t.slice(0, 80));
    await p.goto('about:blank'); const D0 = await open(20000); ok('and the page still opens after it', D0.shown && (await kept()) === k1, JSON.stringify([D0, await kept()])); }

  // ---- the next visit does not wait for the site: the site takes 20 seconds to hand the page over, and the place is there long before
  site.slow = 20000; const n0 = site.pages;
  const B = await open(12000);
  ok('with the site taking 20 s over the page, the place opens from the kept copy within 10 s', B.shown && B.ms < 10000, JSON.stringify(B));
  ok('and it is the build that was kept', (await ver()) === V1, await ver());

  // ---- a newer build is out: it is fetched behind the page, and the page says so when it is in
  site.slow = 0; site.v2 = true;
  const C = await open(20000);
  ok('with a newer build out, the visit still opens at once from the kept copy (the older build)', C.shown && (await ver()) === V1, JSON.stringify([C, await ver()]));
  let said = ''; for (let i = 0; i < 80 && !said; i++) { said = await box(); if (!said) await p.waitForTimeout(500); }
  ok('when the newer build is in, the page says so', /Newer places are in/.test(said) && /Reload/.test(said), said);
  // the notice comes as the new script takes over, which is after it has the new page and just before it throws the old store away
  const shells = () => p.evaluate(async () => { const out = []; for (const k of await caches.keys()) { if (k.indexOf('atlas-shell-') === 0) out.push(k + ((await (await caches.open(k)).match('./')) ? ' (page)' : '')); } return out; });
  const S1 = await shells(); let S2 = S1; for (let i = 0; i < 20 && S2.length > 1; i++) { await p.waitForTimeout(300); S2 = await shells(); }
  ok('the newer build\'s page is already kept when the notice shows', S1.indexOf('atlas-shell-' + V2 + ' (page)') >= 0, JSON.stringify(S1));
  ok('and the older copy is thrown away', S2.length === 1 && S2[0] === 'atlas-shell-' + V2 + ' (page)', JSON.stringify(S2));
  site.slow = 20000;      // Reload must not wait for the site either
  const t0 = Date.now(); await p.click('#sitenew-go');
  await p.waitForFunction(() => { const d = document.querySelector('#v-detail'); const s = [...document.scripts].find(x => /app\.js\?v=/.test(x.src)); return d && !d.hidden && !document.querySelector('#d-wait') && d.textContent.length > 400 && /Bannerman/.test(d.textContent) && s; }, null, { timeout: 12000 }).catch(() => {});
  const D = { ms: Date.now() - t0, v: await ver(), box: await box() };
  ok('Reload opens the newer build at once, on the same place, and the notice is gone', D.v === V2 && D.ms < 10000 && D.box === '', JSON.stringify(D));

  // ---- "Later" puts the notice away
  site.slow = 0; site.v2 = false; page2 = null;      // the site goes back to the first build, which is "newer" to nobody: no notice
  await p.evaluate(() => window.__atlasSiteNew && window.__atlasSiteNew()); await p.waitForTimeout(200);
  ok('(the notice can be shown)', /Newer places are in/.test(await box()), await box());
  await p.click('#sitenew button:has-text("Later")'); await p.waitForTimeout(200);
  ok('Later puts the notice away', (await box()) === '', await box());
  await p.evaluate(() => window.__atlasSiteNew()); await p.waitForTimeout(200);
  ok('and it is not shown again for a while (three hours), in this tab or another', (await box()) === '' && (await p.evaluate(() => +localStorage.getItem('atlas-sitenew-later') > 0)), await box());
  await p.evaluate(() => { localStorage.setItem('atlas-sitenew-later', String(Date.now() - 4 * 36e5)); window.__atlasSiteNew(); }); await p.waitForTimeout(200);
  ok('after the three hours it is', /Newer places are in/.test(await box()), await box());
  await p.evaluate(() => { document.querySelector('#sitenew').hidden = true; });

  // ---- no signal at all: the kept copy still opens, as it always did
  site.down = true;
  const E = await open(20000);
  ok('with the site not answering at all, the place still opens, write-up and all (its file of data/p/ was kept when it was first opened)', E.shown, JSON.stringify(E));
  const kp = await p.evaluate(async () => (await (await caches.open('atlas-places')).keys()).map(r => r.url.split('/').pop()));
  ok('the write-ups are kept in a store of their own, one copy of each file', kp.length >= 1 && new Set(kp.map(x => x.slice(0, 2))).size === kp.length, JSON.stringify(kp.slice(0, 4)));

  ok('no errors on the page', errs.length === 0, errs.join(' | '));
  console.log('\n' + (fails.length ? fails.length + ' FAILED' : 'sw test: all passed')); await b.close(); srv.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
