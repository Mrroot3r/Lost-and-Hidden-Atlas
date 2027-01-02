// Places outside the Atlas's rule: off the map unless the reader asks for them.
// The owner, December 23, 2026, after the year line (a standing building put up by 1945) took 55 places off: "maybe there could be a toggle for
// unfitting places ... then you have the thing for the Indian burial sites and stuff. Maybe it could be like that. Where it's like they're still on
// the atlas, but they don't show up by default"; and "Make it a hard rule, but also make a toggle. I don't want to clutter the map with stuff people
// aren't interested in ... though I would like to see the filters or what got filtered."
// So the places taken off (tools/off.py) travel in a second file that the app fetches only when "Show places outside the Atlas's rule" is switched
// on under the gear. Switched off, which is how it starts, none of them is fetched, drawn, listed or found by a search.
// Run it after changing offMore(), sites(), the switch in Settings, the "Outside the rule" filter, or how make.py writes data/off/:
//   node tools/offplaces_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + String(got).slice(0, 400) + ']')); if (!cond) fails.push(what); };
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  const asked = []; p.on('request', r => { if (/data\/off\//.test(r.url())) asked.push(r.url()); });
  const load = async () => { await p.goto(url); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(900); };
  const settings = async () => { await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(400); };
  const shut = async () => { await p.evaluate(() => { const x = document.querySelector('#sheet-x'); if (x) x.click(); }); await p.waitForTimeout(300); };
  const state = () => p.evaluate(() => { const S = window.__atlasNM.sites(), off = S.filter(s => s.off); return { all: S.length, off: off.length, why: [...new Set(off.map(s => s.off))].sort().join(), vis: window.__atlasNM.visible().length, visOff: window.__atlasNM.visible().filter(s => s.off).length, first: off.length ? off[0].id : '' }; });
  await load();
  const D = await p.evaluate(() => { const d = JSON.parse(document.getElementById('d-sites').textContent); return { off: d.off || null, n: d.sites.length, inMain: d.sites.filter(s => s.off).length }; });
  ok('the place data says how many places are outside the rule and which file holds them, and none of them is among the places themselves', !!D.off && D.off.n > 0 && /^[0-9a-f]{8}$/.test(D.off.h || '') && D.inMain === 0, JSON.stringify(D));
  const n = D.off ? D.off.n : 0;
  let s = await state();
  ok('a first visit shows none of them, and has not asked for their file', s.off === 0 && asked.length === 0, JSON.stringify(s) + ' ' + asked.join(' '));
  await settings();
  const sw = await p.evaluate(() => { const e = document.querySelector('#set-offPlaces'); if (!e) return null; const l = e.closest('label'); return { on: e.checked, text: l ? l.textContent : '' }; });
  ok('Settings has a switch for them, off to begin with', !!sw && sw.on === false, JSON.stringify(sw));
  ok('and that near misses are among them', !!sw && /near miss/i.test(sw.text), sw && sw.text);
  ok('it says what they are and how many', !!sw && /outside the Atlas/i.test(sw.text) && /1945/.test(sw.text) && new RegExp('\\b' + n + '\\b').test(sw.text), sw && sw.text);
  await p.evaluate(() => document.querySelector('#set-offPlaces').click()); await p.waitForFunction(() => window.__atlasNM.sites().some(x => x.off), null, { timeout: 15000 }).catch(() => {});
  await shut(); const on = await state();
  ok('switched on, their file is fetched once', asked.length === 1 && /data\/off\/[0-9a-f]{8}\.json/.test(asked[0]), asked.join(' '));
  ok('and every one of them is on the map and in the list, with why it is outside the rule', on.off === n && on.all === s.all + n && on.vis === s.vis + n && /^(late|modern|nearmiss|notwanted)(,(late|modern|nearmiss|notwanted))*$/.test(on.why), JSON.stringify(on));
  // what got filtered: one chip lists them and nothing else
  await p.evaluate(() => { const f = document.querySelector('#filters'); if (f && !f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(300);
  const chip = () => p.evaluate(() => { const c = [...document.querySelectorAll('#f-more .chip')].find(x => /Outside the rule/i.test(x.textContent)); return c ? { pressed: c.getAttribute('aria-pressed'), fold: document.querySelector('#f-more').open } : null; });
  ok('Filters, under "More filters", gains "Outside the rule"', !!(await chip()), JSON.stringify(await chip()));
  await p.evaluate(() => { [...document.querySelectorAll('#f-more .chip')].find(x => /Outside the rule/i.test(x.textContent)).click(); }); await p.waitForTimeout(500);
  const only = await state(); const badge = await p.evaluate(() => (document.getElementById('fcount') || {}).textContent || '');
  ok('pressed, it leaves those places and no others, and counts as one filter', only.vis === n && only.visOff === n && /\b1\b/.test(badge), JSON.stringify(only) + ' badge ' + badge);
  await p.evaluate(() => { [...document.querySelectorAll('#f-more .chip')].find(x => /Outside the rule/i.test(x.textContent)).click(); }); await p.waitForTimeout(400);
  await p.evaluate(() => { const f = document.querySelector('#filters'); if (f && f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
  // its page says so
  await p.evaluate(id => { location.hash = '#' + id; }, on.first); await p.waitForFunction(() => { const h = document.querySelector('#v-detail h2'); return h && !document.querySelector('#v-detail').hidden; }, null, { timeout: 10000 }).catch(() => {}); await p.waitForTimeout(500);
  const pg = await p.evaluate(() => { const t = [...document.querySelectorAll('#v-detail .tag')].find(x => /Outside the rule/i.test(x.textContent)); return t ? { text: t.textContent, title: t.title } : null; });
  ok('the page of such a place is marked "Outside the rule", and the mark says why', !!pg && /1945|modern|not what the Atlas is for|close to what the Atlas is for/i.test(pg.title), JSON.stringify(pg));
  await p.evaluate(() => { location.hash = ''; }); await p.waitForTimeout(300);
  // a near miss (December 26, 2026) says so in words of its own: another of these places, given that reason for a moment
  const was = await p.evaluate(id => { const s = window.__atlasNM.sites().find(x => x.off && x.id !== id); const w = [s.id, s.off]; s.off = 'nearmiss'; location.hash = '#' + s.id; return w; }, on.first);
  await p.waitForFunction(() => { const h = document.querySelector('#v-detail h2'); return h && !document.querySelector('#v-detail').hidden; }, null, { timeout: 10000 }).catch(() => {}); await p.waitForTimeout(500);
  const pn = await p.evaluate(() => { const t = [...document.querySelectorAll('#v-detail .tag')].find(x => /Outside the rule/i.test(x.textContent)); return t ? { text: t.textContent, title: t.title } : null; });
  ok('a near miss says so in words of its own: close to what the Atlas is for, not "not what the Atlas is for"', !!pn && /close to what the Atlas is for/i.test(pn.title) && !/not what/i.test(pn.title), JSON.stringify(pn));
  await p.evaluate(a => { const s = window.__atlasNM.sites().find(x => x.id === a[0]); s.off = a[1]; location.hash = ''; }, was); await p.waitForTimeout(300);
  // it stays chosen, and comes back by itself the next time the app opens
  await load(); const again = await state();
  ok('opened again with the switch on, they are fetched and shown without asking', again.off === n, JSON.stringify(again));
  // switched off again: gone, and the filter with them
  await settings(); await p.evaluate(() => document.querySelector('#set-offPlaces').click()); await p.waitForTimeout(600); await shut(); const off = await state();
  ok('switched off, they are gone from the map and the list', off.off === 0 && off.all === s.all && off.vis === s.vis, JSON.stringify(off));
  await p.evaluate(() => { const f = document.querySelector('#filters'); if (f && !f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(300);
  ok('and so is the "Outside the rule" filter', !(await chip()));
  // a search does not find one while the switch is off
  const name = await p.evaluate(async h => { const r = await fetch('data/off/' + h + '.json'); const j = await r.json(); return (j.sites || j)[0].name; }, D.off.h);
  // Before a word is typed the places' write-ups are fetched (window.__atlasNM.all()): they come in behind a search since January 2027, and the
  // list and the map grow as they do, so a count read while they were still coming did not match what was drawn a moment later.
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', name); await p.waitForTimeout(900);
  const found = await p.evaluate(nm => window.__atlasNM.visible().filter(x => x.name === nm).length, name);
  ok('with the switch off a search for one of them by name does not find it', found === 0, name + ': ' + found);
  // a reader who had planned a stop at a place that has since come off the map: the Trip tab lists what is on the map, and its count says the same
  { const c2 = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), q = await c2.newPage(); q.on('pageerror', e => errs.push(String(e.message)));
    const offId = on.first, real = await p.evaluate(() => window.__atlasNM.sites().find(x => !x.off && !x.mine).id);
    await c2.addInitScript(t => { if (location.protocol !== 'about:' && !localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1', JSON.stringify({ v: 1, home: { id: 'alb', by: 1 }, trip: t })); }, [offId, real]);
    await q.goto(url); await q.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await q.waitForTimeout(900);
    const badge1 = await q.evaluate(() => document.getElementById('trip-n').textContent); await q.click('#tab-trip'); await q.waitForTimeout(400);
    const rows = await q.evaluate(() => document.querySelectorAll('#v-trip .stops > *').length);
    ok('a trip with one stop on the map and one taken off counts one stop, as the Trip tab lists one', badge1 === '1' && rows === 1, 'count ' + badge1 + ', listed ' + rows);
    const kept = await q.evaluate(() => (JSON.parse(localStorage.getItem('lost-hidden-atlas-v1') || '{}').trip || []).length);
    ok('the stop that is off the map is not thrown away: it is still in what the phone keeps', kept === 2, String(kept));
    await c2.close(); }
  ok('no script errors', errs.length === 0, errs.join(' | ').slice(0, 300));
  await b.close(); console.log(fails.length ? fails.length + ' FAILED' : 'off places test passed'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
