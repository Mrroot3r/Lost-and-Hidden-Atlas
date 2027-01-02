// The list is in the order its sort says, however the order is worked out (January 2027). With 37,000 places the list's sort took
// 200 ms on a desk computer and most of a second on a phone, every time the list was drawn again: each pair of places was compared
// by name with localeCompare, half a million times. Names are now ranked once and compared as numbers (sortSites, nameRank in
// app.js), and a place is looked up by its id in a table instead of by searching the whole list (byId). This test does not time
// anything: it checks that the order is still the one the plain rule gives, and that a name that was not there when the ranks were
// worked out (a pin of the reader's own, added or renamed) still lands in its place.
//   node tools/sort_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, serviceWorkers: 'block' }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(url); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 1000, null, { timeout: 90000 }); await p.waitForTimeout(800);
  // the sort's select is inside the Filters panel at phone size: set it as a change made there
  const sort = async k => { await p.evaluate(k => { const s = document.querySelector('#sort'); s.value = k; s.dispatchEvent(new Event('change', { bubbles: true })); }, k); await p.waitForTimeout(500); };
  // the first place where the list breaks the rule, or null: cmp(a, b) > 0 means b must not come after a
  const broken = rule => p.evaluate(rule => {
    const D = JSON.parse(document.getElementById('d-sites').textContent), REG = {}; D.states.forEach(st => st.regions.forEach(r => { REG[r[0]] = r[1]; }));
    const star = s => { const n = +(s && s.sr); return n >= 1 && n <= 5 ? n : 0; }, nm = (x, y) => x.name.localeCompare(y.name);
    const cmp = { name: nm, stars: (x, y) => star(y) - star(x) || nm(x, y), reg: (x, y) => (REG[x.reg] || '').localeCompare(REG[y.reg] || '') || nm(x, y) }[rule];
    const v = window.__atlasNM.visible(); for (let i = 1; i < v.length; i++) { if (cmp(v[i - 1], v[i]) > 0) return { at: i, a: v[i - 1].name, b: v[i].name, n: v.length }; } return { n: v.length }; }, rule);
  await sort('name'); let r = await broken('name');
  ok('sorted by name, every place is at or after the one before it, by the rule the browser compares names with', r.n > 1000 && r.at === undefined, JSON.stringify(r));
  const rows = await p.evaluate(() => [...document.querySelectorAll('#list > li > button.item b')].slice(0, 30).map(n => n.textContent));
  ok('and the rows on the page are the first of that order', rows.length >= 20 && rows.every((x, i) => i === 0 || rows[i - 1].localeCompare(x) <= 0), rows.slice(0, 6).join(' | '));
  await sort('stars'); r = await broken('stars');
  ok('sorted by stars, most stars first and by name inside one rating (with no start place)', r.n > 1000 && r.at === undefined, JSON.stringify(r));
  await sort('reg'); r = await broken('reg');
  ok('sorted by region, by the region\'s name and then the place\'s', r.n > 1000 && r.at === undefined, JSON.stringify(r));
  // a name that was not there when the names were ranked
  await p.evaluate(() => { const c = window.__atlasMap.getCenter(); window.__atlasNM.addMine({ id: 'my-sort-test', mine: true, name: 'Mmm a pin made for the sort test', name2: '', town: '', years: '', reg: '', cat: 'curio', st: 'standing', prec: 'exact', acc: 'view', eff: 'walk', conf: 'lead', lat: c.lat, lon: c.lng, tags: [], story: '', look: '', hook: '', accn: '', links: [], now: false }); });
  await sort('stars'); await sort('name'); r = await broken('name');
  const at = await p.evaluate(() => { const v = window.__atlasNM.visible(), i = v.findIndex(s => s.id === 'my-sort-test'); return { i: i, n: v.length, before: i > 0 ? v[i - 1].name : '', after: i >= 0 && i + 1 < v.length ? v[i + 1].name : '' }; });
  ok('a pin of the reader\'s own, added later, lands in its place by name', r.at === undefined && at.i > 0 && at.i < at.n - 1 && at.before.localeCompare('Mmm a pin made for the sort test') <= 0 && 'Mmm a pin made for the sort test'.localeCompare(at.after) <= 0, JSON.stringify([r, at]));
  // renamed: the same pin under a name that sorts near the start
  await p.evaluate(() => { const s = window.__atlasNM.custom().find(x => x.id === 'my-sort-test'); s.name = 'Aaa the pin renamed for the sort test'; });
  await sort('stars'); r = await broken('stars'); await sort('name'); const r2 = await broken('name');
  const at2 = await p.evaluate(() => { const v = window.__atlasNM.visible(), i = v.findIndex(s => s.id === 'my-sort-test'); return { i: i, n: v.length }; });
  ok('renamed, it moves to its new place', r.at === undefined && r2.at === undefined && at2.i >= 0 && at2.i < at.i && at2.i < 400, JSON.stringify([r, r2, at2, at.i]));
  // a place is found by its id: one of the Atlas's, the reader's own, and none for an id that is not there
  const by = await p.evaluate(() => { const N = window.__atlasNM; return { a: (N.byId('bannerman') || {}).id, mine: (N.byId('my-sort-test') || {}).name, none: N.byId('no-such-place-anywhere') === undefined, same: N.byId('bannerman') === N.sites().find(s => s.id === 'bannerman') }; });
  ok('a place is found by its id: one of the Atlas\'s, one of the reader\'s own, and nothing for an id that is not there', by.a === 'bannerman' && by.same && /renamed/.test(by.mine || '') && by.none, JSON.stringify(by));
  await p.evaluate(() => { location.hash = '#my-sort-test'; }); await p.waitForTimeout(600);
  ok('and the reader\'s own pin opens by its link', await p.evaluate(() => { const d = document.querySelector('#v-detail'); return !d.hidden && /renamed for the sort test/.test(d.textContent); }));
  ok('no errors on the page', errs.length === 0, errs.join(' | '));
  console.log('\n' + (fails.length ? fails.length + ' FAILED' : 'sort test: all passed')); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
