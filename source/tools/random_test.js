// A random place (the owner, December 27, 2026: "We need a random place button. Maybe it can be weighted towards higher rated, but not
// too strongly. Like, I don't want it to only show 5-star places. I don't want it to only show 4-star places, but like, I'd like the rest
// of them to at least be like more common than 1 stars. A lot of the 2s I've looked at have been interesting enough.").
// "Random", in the bar under the map beside Me, opens one place from those the filters allow. A place with more stars is likelier, by an
// amount chosen in Settings; no place comes twice until the rest have had their turn; a reader's own pins are never drawn.
// Run it after changing randGo(), randPick(), randWeight(), randPool() or the bar (buildBar):
//   node tools/random_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  const load = async () => { await p.goto(url); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 1000, null, { timeout: 90000 }); await p.waitForTimeout(900); };
  const open = () => p.evaluate(() => { try { return decodeURIComponent(location.hash.slice(1)); } catch (e) { return location.hash.slice(1); } });
  const roll = async () => { await p.click('#lb-rand'); await p.waitForTimeout(1250); return open(); };
  const banner = () => p.evaluate(() => { const n = document.querySelector('#banner'); return n && !n.hidden ? n.textContent : ''; });
  await load();

  // ---- the button
  const B = await p.evaluate(() => { const f = document.querySelector('#lfix'), n = document.querySelector('#lb-rand'); if (!n) return null; const r = n.getBoundingClientRect();
    return { ids: [...f.querySelectorAll('.lb')].filter(x => x.getBoundingClientRect().width > 0).map(x => x.id), text: n.textContent.trim(), label: n.getAttribute('aria-label') || '', svg: !!n.querySelector('svg'), x: r.x, r: r.right, w: innerWidth }; });
  ok('the bar under the map has a "Random" button with a picture, named for what it does', !!B && B.text === 'Random' && B.svg && /random place/i.test(B.label), JSON.stringify(B));
  ok('it stands beside Me, which stays last', !!B && B.ids.join() === 'lb-cmp,lb-opt,lb-rand,lb-loc', B && B.ids.join());
  if (!B) { console.log('\n' + fails.length + ' FAILED (no button: the rest was not run)'); await b.close(); process.exit(1); }

  // ---- a tap opens a place, and no place twice
  const N0 = await p.evaluate(() => window.__atlasNM.sites().length);
  const got = []; for (let i = 0; i < 10; i++) got.push(await roll());
  const real = await p.evaluate(ids => { const S = new Map(window.__atlasNM.sites().map(s => [s.id, s])); return ids.map(i => { const s = S.get(i); return s ? { mine: !!s.mine, name: s.name } : null; }); }, got);
  ok('a tap opens a place of the Atlas, on its page', real.every(x => x && !x.mine) && await p.evaluate(() => !!document.querySelector('#mapback') && !document.querySelector('#mapback').hidden), JSON.stringify(got.slice(0, 3)));
  ok('ten taps open ten different places (the button works from a place\'s page too)', new Set(got).size === 10, got.join(' '));
  ok('the map goes to the place', await p.evaluate(id => { const s = window.__atlasNM.sites().find(x => x.id === id), c = window.__atlasMap.getCenter(); return !!s && Math.abs(c.lat - s.lat) < 0.2 && Math.abs(c.lng - s.lon) < 0.2 && window.__atlasMap.getZoom() >= 13; }, got[9]), got[9]);
  ok('with no filter on, nothing is said over the map', (await banner()) === '', await banner());

  // ---- the stars lean it, and by how much is a setting
  const W = await p.evaluate(() => { const N = window.__atlasNM, S = N.sites().filter(s => !s.mine), by = n => S.find(s => +s.sr === n); return [1, 2, 3, 4].map(n => N.randWeight(by(n))).concat([N.randWeight({ id: 'nobody-rated-this' })]); });
  ok('to begin with, one more star makes a place twice as likely', W[1] / W[0] === 2 && W[2] / W[1] === 2 && W[3] / W[2] === 2, JSON.stringify(W));
  ok('what has no stars (a thin pin or a lead from a layer switched on) counts as one star', W[4] === W[0], JSON.stringify(W));
  const draw = () => p.evaluate(() => { const N = window.__atlasNM, pool = N.randPool(); let a = 20261227;
    const rnd = () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const c = [0, 0, 0, 0, 0, 0], plain = [0, 0, 0, 0, 0, 0], T = 8000; pool.forEach(s => plain[+s.sr || 1]++); for (let i = 0; i < T; i++) c[+N.randPick(pool, rnd, new Set()).sr || 1]++;
    return { n: pool.length, got: c.map(x => x / T), plain: plain.map(x => x / pool.length) }; });
  let D = await draw();
  ok('the draw is from the whole Atlas when no filter is on', D.n > N0 * 0.5, D.n + ' of ' + N0);
  ok('of 8,000 draws, places with four stars come up more often than their share, and one-star places less', D.got[4] > D.plain[4] * 1.5 && D.got[1] < D.plain[1] * 0.7, JSON.stringify(D));
  ok('two, three and four stars each come up more often than one star', D.got[2] > D.got[1] && D.got[3] > D.got[1] && D.got[4] > D.got[1], JSON.stringify(D.got));
  ok('it is not only the fours and fives: they are under a third of the draws, and the twos are over a fifth', D.got[4] + D.got[5] < 0.33 && D.got[2] > 0.2, JSON.stringify(D.got));
  const few = await p.evaluate(() => { const N = window.__atlasNM, P = [{ id: 'a', sr: 5 }, { id: 'b', sr: 5 }, { id: 'c', sr: 1 }]; let i = 0; const rnd = () => (i++ % 10) / 10, out = new Set();
    for (let k = 0; k < 30; k++) out.add(N.randPick(P, rnd, new Set(['a', 'b'])).id); const all = N.randPick(P, rnd, new Set(['a', 'b', 'c'])); return { out: [...out], all: all && all.id, none: N.randPick([], rnd, new Set()) }; });
  ok('a place already drawn waits until the others have had their turn, however many stars it has', few.out.join() === 'c', JSON.stringify(few));
  ok('when every place has been drawn the draw starts over, and a draw from nothing gives nothing', !!few.all && few.none == null, JSON.stringify(few));

  // ---- a reader's own pin is never drawn
  await p.evaluate(() => { const c = window.__atlasMap.getCenter(); window.__atlasNM.addMine({ id: 'my-rand-test', mine: true, name: 'Zz my own pin', name2: '', town: 'Nowhere', years: '', reg: '', cat: 'house', st: 'standing', prec: 'exact', acc: 'view', eff: 'drive', conf: 'lead', lat: c.lat + 0.01, lon: c.lng + 0.01, tags: [], story: '', look: '', hook: '', accn: '', links: [] }); });
  await p.waitForTimeout(400);
  const own = await p.evaluate(() => ({ inSites: window.__atlasNM.sites().some(s => s.id === 'my-rand-test'), inPool: window.__atlasNM.randPool().some(s => s.id === 'my-rand-test') }));
  ok('a pin of the reader\'s own is on the map and is never drawn', own.inSites && !own.inPool, JSON.stringify(own));

  // ---- the filters decide what it draws from
  await p.click('#mapback'); await p.waitForTimeout(400);
  await p.click('#filt-btn'); await p.waitForTimeout(400);
  const reg = await p.evaluate(() => { const o = [...document.querySelectorAll('#f-reg option')].map(x => x.value).filter(Boolean); const S = window.__atlasNM.sites(); let best = null; for (const v of o) { const n = S.filter(s => s.reg === v && !s.mine).length; if (n >= 30 && n <= 400 && (!best || n < best[1])) best = [v, n]; } return best; });
  await p.selectOption('#f-reg', reg[0]); await p.waitForTimeout(600);
  const inReg = []; for (let i = 0; i < 6; i++) inReg.push(await roll());
  const regs = await p.evaluate(ids => { const S = new Map(window.__atlasNM.sites().map(s => [s.id, s])); return ids.map(i => S.get(i) && S.get(i).reg); }, inReg);
  ok('with one region chosen in Filters, every draw is from that region', regs.every(r => r === reg[0]) && new Set(inReg).size === 6, reg[0] + ': ' + regs.join(' '));
  const bn = await p.evaluate(() => window.__atlasNM.randPool().length);
  await p.click('#lb-rand'); await p.waitForTimeout(350);
  const said = await banner();
  ok('and the map says how many places the filters leave to draw from', new RegExp('\\b' + bn.toLocaleString('en-US').replace(/,/g, ',?') + '\\b').test(said) && /filter/i.test(said), said + ' (' + bn + ')');
  await p.waitForTimeout(1000);
  await p.click('#mapback'); await p.waitForTimeout(400);
  // After typing in the search box the test lets go of it, as a reader puts the keyboard away: on a phone the list has the whole screen while the box has the keyboard (searchStart in app.js), and the map cannot be touched.
  // Before a word is typed the places' write-ups are fetched (window.__atlasNM.all()): they come in behind a search since January 2027, and the
  // list and the map grow as they do, so a count read while they were still coming did not match what was drawn a moment later.
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', 'zzqqxxzzqq'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(900);
  const before = await open(); await p.click('#lb-rand'); await p.waitForTimeout(700);
  const none = { said: await banner(), open: await open(), page: await p.evaluate(() => !document.querySelector('#mapback').hidden) };
  ok('where the filters leave no place, it says so and opens nothing', /no place/i.test(none.said) && none.open === before && !none.page, JSON.stringify(none));
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', ''); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(600);

  // ---- Settings: how far it leans
  await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(500);
  const S1 = await p.evaluate(() => { const n = document.querySelector('#set-randLean'); return n ? { v: n.value, opts: [...n.options].map(o => o.value + ':' + o.textContent), row: (n.closest('label,div') || n).textContent.slice(0, 200) } : null; });
  ok('Settings has one line for how far Random leans toward more stars, with "Not at all" among four choices', !!S1 && S1.v === '2' && S1.opts.length === 4 && /^1:Not at all/.test(S1.opts[0]) && /stars/i.test(S1.row), JSON.stringify(S1));
  ok('"Things to try" has it', await p.evaluate(() => !!document.querySelector('.tryrow[data-id="random-place"]')));
  if (S1) { await p.selectOption('#set-randLean', '1'); await p.waitForTimeout(400);
    const W1 = await p.evaluate(() => { const N = window.__atlasNM, S = N.sites().filter(s => !s.mine), by = n => S.find(s => +s.sr === n); return [1, 2, 3, 4].map(n => N.randWeight(by(n))); });
    ok('"Not at all": every place is as likely as any other', W1.every(x => x === W1[0]), JSON.stringify(W1)); }

  // ---- a narrow phone: the bar still shows its layers
  await p.setViewportSize({ width: 360, height: 740 }); await load();
  const L = await p.evaluate(() => { const sc = document.querySelector('#lscroll').getBoundingClientRect(), fx = document.querySelector('#lfix').getBoundingClientRect(), bar = document.querySelector('#lbar').getBoundingClientRect(), r = document.querySelector('#lb-rand').getBoundingClientRect();
    const seen = [...document.querySelectorAll('#lscroll .lb')].filter(x => { const q = x.getBoundingClientRect(), mx = q.left + q.width / 2, my = q.top + q.height / 2, at = document.elementFromPoint(mx, my); return q.left >= sc.left - 1 && mx < fx.left && !!at && (at === x || x.contains(at)); }).length;      /* a layer counts when a tap on its middle reaches it */
    return { seen, fixRight: Math.round(fx.right), barRight: Math.round(bar.right), barH: Math.round(bar.height), rand: [Math.round(r.left), Math.round(r.right), Math.round(r.width)], w: innerWidth }; });
  ok('on a phone 360 wide the bar keeps its height, Random is whole and on the screen, and three layers can still be tapped without a swipe', L.seen >= 3 && L.rand[1] <= L.w && L.rand[2] >= 44 && L.fixRight <= L.w + 1 && L.barH <= 44, JSON.stringify(L));
  /* With a fourth fixed button the arrow that scrolls the layers comes to stand at the middle of a phone's bar, where the grip that drags
     the bar is drawn: the grip goes over the arrow, not under it. */
  const G = await p.evaluate(() => { const bar = document.querySelector('#lbar'), g = getComputedStyle(bar, '::before'), m = document.querySelector('#lbar .lmore'); return { grip: g.content !== 'none' ? +g.zIndex : null, arrow: m ? +getComputedStyle(m).zIndex : null }; });
  ok('the grip that drags the bar is drawn over the arrow, not under it', G.grip != null && G.arrow != null && G.grip > G.arrow, JSON.stringify(G));
  ok('no errors on the page', errs.length === 0, errs.join(' | '));
  console.log('\n' + (fails.length ? fails.length + ' FAILED' : 'random test: all passed')); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
