/* Checks how the Android app gets the write-ups of the places through boot.js, in a desktop browser at phone size (January 2027).
   The page holds what the map, the list and the filters read; a place's write-up, sources and pin note are in 256 files of data/p/,
   each named with a stamp of its content (tools/make.py; the website's side is tools/parts_test.js and tools/sw_test.js).
   The app carries all 256, and none of this can be tried on a phone from here:
     1. built-in: with no signal at all a place opens whole, from the files built into the app
     2. a file the app does not carry (the site is newer than the app and nothing was downloaded yet): fetched from the Atlas
        address when its place is opened, and kept on the phone
     3. an update: the newer page comes with only the files whose content changed, and nothing built in is read to find that out
     4. after the update, with no signal: the changed place shows its new write-up, another place still opens from the built-in files,
        and a word that is only in a write-up is found
   Run it after any change to boot.js, to need(), needAll() or detFetch() in app.js, to android-app/scripts/make-www.js or to the
   split in tools/make.py:
     cd android-app && node scripts/make-www.js <built site> && cd ..
     node source/tools/app_parts.js <built site, with android-app/ in it>      (it starts its own little servers)
   Needs Playwright. Exits 1 on any failure. */
const { chromium, devices } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const REPO = path.resolve(process.argv[2] || '.');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.webp': 'image/webp' };
/* serves the first of the folders that has the file; hits counts what was asked for under data/p/ */
function serve(dirs) { const hits = []; return new Promise(res => { const s = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html'; if (p.indexOf('/data/p/') === 0) hits.push(p.slice(8));
  const f = dirs.map(d => path.join(d, p)).find(f => fs.existsSync(f) && !fs.statSync(f).isDirectory());
  if (!f) { r.writeHead(404, { 'Access-Control-Allow-Origin': '*' }); r.end('not found'); return; }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream', 'Access-Control-Allow-Origin': '*', 'Cache-Control': 'no-store' }); fs.createReadStream(f).pipe(r);
}); s.listen(0, '127.0.0.1', () => res({ url: 'http://localhost:' + s.address().port + '/', hits: hits, close: () => s.close() })); }); }
const pbOf = id => { let h = 0x811c9dc5; for (let i = 0; i < id.length; i++) { h ^= id.charCodeAt(i); h = Math.imul(h, 0x01000193); } return ('0' + ((h >>> 0) & 255).toString(16)).slice(-2); };
const fails = []; const ok = (name, cond, detail) => { console.log((cond ? 'ok   ' : 'FAIL ') + name + (cond || detail === undefined ? '' : '  [' + detail + ']')); if (!cond) fails.push(name); };
(async () => {
  const www = path.join(REPO, 'android-app', 'www');
  if (!fs.existsSync(path.join(www, 'index.html'))) { console.error('No android-app/www. Run: cd android-app && node scripts/make-www.js <built site>'); process.exit(1); }
  // the site's places are in data/sites.js, beside its page, since January 2, 2027 (tools/sitesjs.js); the app carries the file and takes newer places from the site's
  const SJ = require('./sitesjs.js'), dtxt = SJ.text(REPO), D = JSON.parse(dtxt);
  const VJ = JSON.parse(fs.readFileSync(path.join(REPO, 'version.json'), 'utf8')), V = SJ.stamp(REPO), NV = String(+V + 1);
  ok('(the site is built in two parts: its data names 256 files, and version.json has the build\'s stamp as "stamp" and its form, with v and w kept at 0 for older apps)', typeof D.pb === 'string' && D.pb.length === 2048 && VJ.v === '0' && VJ.w === '0' && VJ.form === SJ.FORM && VJ.stamp === D.v && V === D.v, JSON.stringify([String(D.pb).length, VJ, D.v]));
  const wpage = fs.readFileSync(path.join(www, 'index.html'), 'utf8'), wdata = fs.existsSync(path.join(www, 'data', 'sites.js')) ? fs.readFileSync(path.join(www, 'data', 'sites.js'), 'utf8') : '';
  ok('the app carries the places\' file, and its page reads it before the start-up script, with nothing fetched ahead', wdata === fs.readFileSync(path.join(REPO, 'data', 'sites.js'), 'utf8') && wpage.indexOf('<script type="application/json" id="d-sites"></script>\n<script src="data/sites.js"></script>') > 0 && wpage.indexOf('<script src="data/sites.js"></script>') < wpage.indexOf('<script src="boot.js"></script>') && wpage.indexOf('rel="preload"') < 0, JSON.stringify([wdata.length, wpage.indexOf('data/sites.js'), wpage.indexOf('boot.js'), wpage.indexOf('rel="preload"')]));
  const name = (pb, b) => b + '-' + pb.substr(parseInt(b, 16) * 8, 8) + '.json';
  const carried = fs.existsSync(path.join(www, 'data', 'p')) ? fs.readdirSync(path.join(www, 'data', 'p')) : [];
  ok('the app carries all 256 files', carried.length === 256 && carried.indexOf(name(D.pb, '00')) >= 0, carried.length);
  // two places in different files: P1's write-up changes in the newer build, P2's does not; P3's file is the one the app "does not carry" in case 2
  const known = ['bannerman', 'joliet-iron-works', 'pig-rock-speculator', 'fort-frederick', 'central-warehouse', 'kinzua-bridge'].map(id => D.sites.find(s => s.id === id)).filter(Boolean).filter((s, i, a) => a.findIndex(x => pbOf(x.id) === pbOf(s.id)) === i);
  if (known.length < 3) { console.error('This check needs three places with write-ups in three different files.'); process.exit(1); }
  const P1 = known[0], B1 = pbOf(P1.id), P2 = known[1], B2 = pbOf(P2.id), P3 = known[2], B3 = pbOf(P3.id);
  /* a copy of the site one build newer, in which only P1's write-up changed */
  const nw = fs.mkdtempSync(path.join(os.tmpdir(), 'atlas-newer-p-')); fs.mkdirSync(path.join(nw, 'data', 'p'), { recursive: true });
  const f1 = JSON.parse(fs.readFileSync(path.join(REPO, 'data', 'p', name(D.pb, B1)), 'utf8')), WORD = 'zyxquonkery';
  f1[P1.id].story = 'Changed in the newer build, ' + WORD + '. ' + f1[P1.id].story;
  const STAMP = 'abcd1234', pb2 = D.pb.substr(0, parseInt(B1, 16) * 8) + STAMP + D.pb.substr(parseInt(B1, 16) * 8 + 8);
  fs.writeFileSync(path.join(nw, 'data', 'p', B1 + '-' + STAMP + '.json'), JSON.stringify(f1));
  fs.writeFileSync(path.join(nw, 'version.json'), JSON.stringify(Object.assign({}, VJ, { stamp: NV })));
  fs.writeFileSync(path.join(nw, 'data', 'sites.js'), SJ.wrap(dtxt.split(D.pb).join(pb2).split(V).join(NV)));
  /* the same newer build at an address that gives out its places another way (a form this app was not built for), and one whose file is not the Atlas's */
  const nw3 = fs.mkdtempSync(path.join(os.tmpdir(), 'atlas-newer-f-')), nw4 = fs.mkdtempSync(path.join(os.tmpdir(), 'atlas-newer-x-'));
  for (const d of [nw3, nw4]) { fs.mkdirSync(path.join(d, 'data'), { recursive: true }); }
  fs.writeFileSync(path.join(nw3, 'version.json'), JSON.stringify(Object.assign({}, VJ, { form: SJ.FORM + 1, stamp: NV }))); fs.copyFileSync(path.join(nw, 'data', 'sites.js'), path.join(nw3, 'data', 'sites.js'));
  fs.writeFileSync(path.join(nw4, 'version.json'), JSON.stringify(Object.assign({}, VJ, { stamp: NV }))); fs.writeFileSync(path.join(nw4, 'data', 'sites.js'), 'var somethingElse=1;\n');
  const app = await serve([www]), site = await serve([REPO]), site2 = await serve([nw, REPO]), site3 = await serve([nw3, REPO]), site4 = await serve([nw4, REPO]), DEAD = 'http://localhost:9/';
  const browser = await chromium.launch();
  async function open(base, hash, block) {
    const c = await browser.newContext({ ...devices['Pixel 7'] }), p = await c.newPage(), errs = [], reqs = [], asked = [];      /* asked: what was asked of the Atlas address for the places themselves */
    p.on('pageerror', e => errs.push(e.message)); p.on('request', r => { const u = r.url(); if (u.indexOf(app.url) !== 0 && /\/(data\/sites\.js|index\.html)(\?|$)/.test(u)) asked.push(u.replace(/^https?:\/\/[^/]+\//, '').split('?')[0]); if (u.indexOf('/data/p/') >= 0) reqs.push((u.indexOf(app.url) === 0 ? 'app:' : 'atlas:') + u.replace(/^.*\/data\/p\//, '').split('?')[0]); });
    await c.addInitScript(b => { try { localStorage.setItem('atlas-base', b); } catch (e) {} }, base);
    if (block) await p.route(app.url + 'data/p/' + block, r => r.fulfill({ status: 404, body: 'not built in' }));
    const load = async h => { await p.goto('about:blank'); await p.goto(app.url + (h || '')); await p.waitForFunction(() => window.__atlasMap && window.__atlasNM, null, { timeout: 60000 }); };
    await load(hash);
    // the page of the place asked for, not the one that was open before it: the place is whole and its own write-up is on the page
    const shown = async id => { await p.waitForFunction(i => { const d = document.querySelector('#v-detail'), s = window.__atlasNM.sites().find(x => x.id === i); return d && !d.hidden && !document.querySelector('#d-wait') && decodeURIComponent(location.hash.slice(1)) === i && s && window.__atlasNM.whole(i) && (s.story || '').length > 50 && d.textContent.indexOf(s.story.slice(0, 40)) >= 0; }, id, { timeout: 15000 }).catch(() => {});
      return p.evaluate(i => { const d = document.querySelector('#v-detail'), s = window.__atlasNM.sites().find(x => x.id === i); return { ok: !!(d && !d.hidden && !document.querySelector('#d-wait') && window.__atlasNM.whole(i) && s && (s.story || '').length > 50 && d.textContent.indexOf((s.story || '').slice(0, 40)) >= 0), story: s ? (s.story || '').slice(0, 60) : '', failed: !!document.querySelector('#d-wait-fail') }; }, id); };
    const kept = () => p.evaluate(async () => { const c = await caches.open('atlas-data'); return (await c.keys()).map(r => r.url.replace(/^https?:\/\/[^/]+\//, '')).sort(); });
    return { c, p, errs, reqs, asked, load, shown, kept };
  }
  // ---- 1: no signal at all
  let t = await open(DEAD, '#' + P1.id);
  const s1 = await t.shown(P1.id);
  ok('with no signal, a place opens whole from the files built into the app', s1.ok && t.reqs.indexOf('app:' + name(D.pb, B1)) >= 0 && !t.reqs.some(x => x.indexOf('atlas:') === 0), JSON.stringify([s1, t.reqs.slice(0, 3)]));
  await t.p.waitForFunction(() => window.__atlasNM.parts().have === 256, null, { timeout: 60000 }).catch(() => {});
  const all1 = await t.p.evaluate(() => ({ have: window.__atlasNM.parts().have, left: window.__atlasNM.sites().filter(x => !x.mine && !window.__atlasNM.whole(x.id)).length }));
  ok('a little after it starts the app has every write-up in hand, so a search needs no signal', all1.have === 256 && all1.left === 0 && !t.reqs.some(x => x.indexOf('atlas:') === 0), JSON.stringify(all1));
  ok('no page errors (1)', t.errs.length === 0, t.errs.join(' | ')); await t.c.close();
  // ---- 2: a file the app does not carry
  t = await open(site.url, '#' + P3.id, name(D.pb, B3));
  const s3 = await t.shown(P3.id), k3 = await t.kept();
  ok('a file the app does not carry comes from the Atlas address when its place is opened, and is kept', s3.ok && t.reqs.indexOf('atlas:' + name(D.pb, B3)) >= 0 && k3.indexOf('data/p/' + name(D.pb, B3)) >= 0, JSON.stringify([s3, t.reqs.filter(x => x.indexOf(B3 + '-') >= 0), k3.filter(x => /data\/p\//.test(x))]));
  ok('no page errors (2)', t.errs.length === 0, t.errs.join(' | ')); await t.c.close();
  // ---- 3: the Atlas address holds a newer build in which one write-up changed
  t = await open(site2.url, '');
  await t.p.waitForFunction(() => { const x = document.getElementById('banner'); return x && !x.hidden && /New places downloaded/.test(x.textContent); }, null, { timeout: 60000 }).catch(() => {});
  const k4 = await t.kept(), kp = k4.filter(x => /^data\/p\//.test(x));
  ok('an update was downloaded', k4.indexOf('atlas-sites.json') >= 0, k4.join(' '));
  ok('the newer places were taken from the file beside the site\'s page, and the page itself was not asked for', t.asked.indexOf('data/sites.js') >= 0 && t.asked.indexOf('index.html') < 0, t.asked.join(' '));
  ok('with it came the one file whose content changed, and no other', kp.join() === 'data/p/' + B1 + '-' + STAMP + '.json' && site2.hits.join() === B1 + '-' + STAMP + '.json', JSON.stringify([kp, site2.hits]));
  await t.p.waitForFunction(() => window.__atlasNM.parts().have === 256, null, { timeout: 60000 }).catch(() => {});
  const twice = t.reqs.filter(x => x.indexOf('app:') === 0).length;
  ok('and no built-in file was read a second time only to see that it is there', twice <= 256, twice);
  // ---- 4: after the update, with no signal
  await t.p.route(site2.url + '**', r => r.abort()); t.reqs.length = 0;
  await t.load('#' + P1.id); const s4 = await t.shown(P1.id);
  ok('after the update, with no signal, the changed place shows its new write-up', s4.ok && s4.story.indexOf(WORD) >= 0, JSON.stringify(s4));
  await t.p.evaluate(i => { location.hash = '#' + i; }, P2.id); const s5 = await t.shown(P2.id);
  ok('and another place still opens, from the files built into the app', s5.ok && t.reqs.indexOf('app:' + name(D.pb, B2)) >= 0, JSON.stringify([s5, t.reqs.filter(x => x.indexOf(B2 + '-') >= 0)]));
  await t.p.evaluate(() => window.__atlasNM.all()); await t.p.click('#tab-list').catch(() => {}); await t.p.fill('#q', WORD); await t.p.evaluate(() => document.querySelector('#q').blur()); await t.p.waitForTimeout(700);
  const found = await t.p.evaluate(() => window.__atlasNM.visible().map(s => s.id));
  ok('a word that is only in the new write-up finds its place', found.length === 1 && found[0] === P1.id, JSON.stringify(found));
  ok('nothing was asked of the Atlas address for a write-up after the update', !t.reqs.some(x => x.indexOf('atlas:') === 0), t.reqs.filter(x => x.indexOf('atlas:') === 0).join(' '));
  ok('no page errors (3, 4)', t.errs.length === 0, t.errs.join(' | ')); await t.c.close();
  // ---- 5: an address that gives out its places another way than this app was built for
  t = await open(site3.url, '');
  const c5 = await t.p.evaluate(() => window.ATLAS.check().then(r => ({ state: r.state }), e => ({ err: String(e.message) }))), k5 = await t.kept();
  ok('a site that gives out its places another way is left alone: nothing newer, nothing fetched, nothing kept', c5.state === 'same' && t.asked.length === 0 && k5.indexOf('atlas-sites.json') < 0, JSON.stringify([c5, t.asked, k5.slice(0, 3)]));
  ok('no page errors (5)', t.errs.length === 0, t.errs.join(' | ')); await t.c.close();
  // ---- 6: an address whose data/sites.js is not the Atlas's
  t = await open(site4.url, '');
  const c6 = await t.p.evaluate(() => window.ATLAS.check().then(r => ({ state: r.state }), e => ({ err: String(e.message) }))), k6 = await t.kept();
  ok('a file that is not the Atlas\'s is refused in plain words, and the places in use stay', /does not hold an Atlas/.test(c6.err || '') && k6.indexOf('atlas-sites.json') < 0 && (await t.p.evaluate(() => window.__atlasNM.sites().length)) > 1000, JSON.stringify([c6, k6.slice(0, 3)]));
  ok('no page errors (6)', t.errs.length === 0, t.errs.join(' | ')); await t.c.close();
  await browser.close(); app.close(); site.close(); site2.close(); site3.close(); site4.close(); for (const d of [nw, nw3, nw4]) fs.rmSync(d, { recursive: true, force: true });
  console.log('\n' + (fails.length ? fails.length + ' FAILED' : 'app parts test: all passed')); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
