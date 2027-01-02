// Searching on a phone (the owner, December 30, 2026: "when you go to use the search function, it doesn't actually show the results. You
// can't even see the top result when you're typing ... you have to scroll down ... I generally end up hitting enter and then scrolling
// down and seeing, oh, it went and did a web search too. I think you should be able to see the top result instead of filters while
// you're searching").
// On an upright phone the keyboard takes the lower half of the screen and the map the upper, so the matches were under the keyboard.
// While the search box has the keyboard the list has the whole screen: the map steps aside (it keeps its size, so nothing about it is
// redrawn), the Filters panel shuts, and the matches start right under the box. It ends when the keyboard goes: Done, Enter, a tap on a
// match or on Filters, or the phone's back button. Enter keeps the matches and asks nobody; it looks the words up as an address only when no place
// matches. A match whose name has the words as words comes before one that only has them inside a longer word ("ida" in "Sheridan").
// Run it after changing searchStart(), searchEnd(), searchVV(), qTier(), the handlers on #q, ".searching" in app.css or the search row
// in app.body.html:
//   node tools/search_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  const asked = []; await c.route(/nominatim\.openstreetmap\.org/, r => { asked.push(r.request().url()); r.fulfill({ contentType: 'application/json', body: '[]' }); });
  const ready = pg => pg.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 1000, null, { timeout: 90000 });
  await p.goto(url); await ready(p); await p.waitForTimeout(900);
  // what the screen holds: is the list searching, where the panel and the map are, what shows in the search row, and the first rows
  const look = () => p.evaluate(() => { const q = s => document.querySelector(s), box = s => { const n = q(s); if (!n) return null; const r = n.getBoundingClientRect(); return { top: Math.round(r.top), bottom: Math.round(r.bottom), h: Math.round(r.height), w: Math.round(r.width) }; };
    const seen = s => { const n = q(s); if (!n) return false; const r = n.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(n).visibility !== 'hidden'; };
    const rows = [...document.querySelectorAll('#list > li > button.item')].slice(0, 8).map(x => { const r = x.getBoundingClientRect(); return { id: x.dataset.id, top: Math.round(r.top), bottom: Math.round(r.bottom) }; });
    const m = window.__atlasMap.getSize();
    return { on: q('#app').classList.contains('searching'), side: box('#side'), stage: box('#stage'), stageSeen: seen('#stage'), map: m.x + 'x' + m.y, filters: q('#filters').open, exp: q('#filt-btn').getAttribute('aria-expanded'),
      filt: seen('#filt-btn'), add: seen('#add-place'), done: seen('#q-done'), years: seen('#yrs-btn'), tabs: seen('.tabs'), qbox: box('#q'), rows: rows, focus: document.activeElement && document.activeElement.id, val: q('#q').value, H: innerHeight,
      hash: decodeURIComponent(location.hash.slice(1)), view: ['list', 'detail', 'near'].filter(k => !q('#v-' + k).hidden).join(','), note: q('#goto').textContent }; });
  // Before a word is typed the places' write-ups are fetched (window.__atlasNM.all()): they come in behind a search since January 2027, and the
  // list and the map grow as they do, so a count read while they were still coming did not match what was drawn a moment later.
  const type = async words => { await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', words); await p.waitForTimeout(450); };
  const names = () => p.evaluate(() => window.__atlasNM.visible().map(s => s.name));

  // ---- before: the map above, the list below, and the first match far down the screen
  const A = await look();
  ok('to begin with nothing is searching, and the map has the top of the screen', !A.on && A.stageSeen && A.stage.h > 200 && A.side.top > 200 && !A.done && A.filt && A.add, JSON.stringify([A.on, A.stage, A.side, A.done]));

  // ---- the search box takes the keyboard: the list has the whole screen and the Filters panel shuts
  await p.click('#filt-btn'); await p.waitForTimeout(150);
  ok('(the Filters panel was open, as it was on the owner\'s phone)', (await look()).filters === true);
  await p.tap('#q'); await p.waitForTimeout(250);
  const B = await look();
  ok('tapping the search box starts it', B.on && B.focus === 'q', JSON.stringify([B.on, B.focus]));
  ok('the list has the whole screen', B.side && B.side.top <= 1 && B.side.bottom >= B.H - 1, JSON.stringify(B.side));
  ok('the map steps aside without changing size, so nothing of it is redrawn', !B.stageSeen && B.map === A.map && B.stage.h === A.stage.h, JSON.stringify([B.stageSeen, B.map, A.map, B.stage, A.stage]));
  ok('the Filters panel shuts, and its button says so', B.filters === false && B.exp === 'false', JSON.stringify([B.filters, B.exp]));
  ok('Add, the Years row and the tabs give their room to the matches; Done stands where Add was, and Filters stays', B.filt && !B.add && !B.years && !B.tabs && B.done, JSON.stringify([B.filt, B.add, B.years, B.tabs, B.done]));
  ok('the search box is at the top of the screen', B.qbox.top < 40, JSON.stringify(B.qbox));

  // ---- typing: the matches are right under the box, above where the keyboard is (it had the lower half of the owner's screen)
  await type('mount ida');
  const C = await look(), half = C.H * 0.5, above = C.rows.filter(r => r.bottom <= half).length;
  ok('the first match is right under the box', C.rows.length > 2 && C.rows[0].top < C.H * 0.2, JSON.stringify(C.rows.slice(0, 2)));
  ok('four matches show whole in the upper half of the screen', above >= 4, above + ' of ' + JSON.stringify(C.rows.map(r => r.bottom)) + ' above ' + half);
  await p.setViewportSize({ width: 390, height: 430 }); await p.waitForTimeout(300);      // the keyboard comes up in the app: the page gets shorter
  const C2 = await look(), in2 = C2.rows.filter(r => r.bottom <= C2.H).length;
  ok('with the keyboard up (a page half as tall) it is still searching, with four matches in view', C2.on && in2 >= 4, JSON.stringify([C2.on, in2, C2.H]));
  await p.evaluate(() => { document.querySelector('#v-list').scrollTop = 300; }); await p.waitForTimeout(100);
  ok('the box stays in view while the matches are scrolled', (await look()).qbox.top >= 0 && (await look()).qbox.top < 40, JSON.stringify((await look()).qbox));
  await type('mount id');
  ok('and typing on brings the list back to its top', (await p.evaluate(() => document.querySelector('#v-list').scrollTop)) === 0);
  await type('mount ida');

  // ---- the order: the words as words in the name come before the words inside a longer word
  { const N = await names(), fold = s => s.toLowerCase(), starts = n => ['mount', 'ida'].every(w => fold(n).split(/[^a-z0-9]+/).some(t => t.indexOf(w) === 0));
    const k = N.filter(starts).length, head = N.slice(0, k);
    ok('there are names with both words as words, and names that only hold them', k >= 3 && N.length > k, k + ' of ' + N.length);
    ok('every name with both words as words comes before the others', head.every(starts), JSON.stringify(head.filter(n => !starts(n)).slice(0, 3)) + ' in the first ' + k);
    ok('"Sheridan" is not taken for "ida" ahead of them', head.every(n => !/sheridan/i.test(n)), JSON.stringify(head.filter(n => /sheridan/i.test(n)))); }

  // ---- the phone's back button puts the keyboard away and leaves the box in focus: that ends it too
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(700);
  const D = await look();
  ok('the keyboard going away ends it, and the box lets go', !D.on && D.focus !== 'q', JSON.stringify([D.on, D.focus]));
  ok('the map is back as it was', D.stageSeen && D.map === A.map && D.stage.h === A.stage.h && D.side.top > 200, JSON.stringify([D.stageSeen, D.map, D.stage, D.side]));
  ok('the words and the matches stay', D.val === 'mount ida' && D.rows.length > 2 && D.rows[0].id === C.rows[0].id, JSON.stringify([D.val, D.rows[0], C.rows[0]]));
  ok('Add, the Years row and the tabs are back, and Done is gone', D.filt && D.add && D.years && D.tabs && !D.done, JSON.stringify([D.filt, D.add, D.years, D.tabs, D.done]));
  ok('the Filters panel stays shut, so the matches are not pushed down again', D.filters === false);

  // ---- Enter: with matches it only puts the keyboard away; with none it looks the words up
  await p.tap('#q'); await p.waitForTimeout(250);
  ok('tapping the box again starts it again', (await look()).on);
  const n0 = asked.length; await p.press('#q', 'Enter'); await p.waitForTimeout(500);
  const E = await look();
  ok('Enter with matches asks nobody', asked.length === n0, asked.slice(n0).join(' '));
  ok('Enter ends it and keeps the matches', !E.on && E.focus !== 'q' && E.val === 'mount ida' && E.rows.length > 2 && E.rows[0].id === C.rows[0].id, JSON.stringify([E.on, E.focus, E.val, E.rows[0]]));
  await p.tap('#q'); await p.waitForTimeout(250); await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', 'zzqx nowhere at all');      // Enter at once, before the list has caught up with the typing
  const n1 = asked.length; await p.press('#q', 'Enter'); await p.waitForTimeout(700);
  const E2 = await look();
  ok('Enter with no match looks the words up as an address, once', asked.length === n1 + 1 && /Nothing found/.test(E2.note), (asked.length - n1) + ' ' + E2.note);
  ok('and ends it', !E2.on, String(E2.on));

  // ---- a tap on a match opens that match, not the row that slides under the finger
  await p.tap('#q'); await p.waitForTimeout(250); await type('mount ida');
  const F1 = await look(); await p.tap('#list > li:nth-child(2) > button.item'); await p.waitForTimeout(900);
  const F2 = await look();
  ok('a tap on the second match opens the second match', F1.on && F2.hash === F1.rows[1].id && F2.view === 'detail', JSON.stringify([F1.on, F2.hash, F1.rows[1].id, F2.view]));
  ok('and ends it, with the map in view for the place', !F2.on && F2.stageSeen, JSON.stringify([F2.on, F2.stageSeen]));
  await p.click('#tab-list'); await p.waitForTimeout(300); if ((await look()).view !== 'list') { await p.click('#tab-list'); await p.waitForTimeout(300); }

  // ---- Done, Escape and another tab end it as well
  await p.tap('#q'); await p.waitForTimeout(250); const G0 = await look(); await p.tap('#q-done'); await p.waitForTimeout(120);
  const G = await look();
  ok('Done ends it at once and keeps the words', G0.on && !G.on && G.val === 'mount ida' && G.focus !== 'q', JSON.stringify([G0.on, G.on, G.val, G.focus]));
  await p.tap('#q'); await p.waitForTimeout(250); await p.keyboard.press('Escape'); await p.waitForTimeout(450);
  ok('Escape ends it', !(await look()).on);
  await p.tap('#q'); await p.waitForTimeout(250); const H0 = await look(); await p.evaluate(() => document.querySelector('#q').blur()); await p.waitForTimeout(120);
  const H1 = await look(); await p.waitForTimeout(500); const H2 = await look();
  ok('when the box loses the keyboard it waits a moment (a tap on a match must land first), then ends', H0.on && H1.on && !H2.on, JSON.stringify([H0.on, H1.on, H2.on]));

  // ---- the keyboard opening is not the keyboard closing. The owner's phone, December 30, 2026, in a screen recording: the list took the
  //      screen, the keyboard began to rise, and a tenth of a second later the search shut itself and took the keyboard with it. That
  //      phone changes the page's height more than once while the keyboard comes up, and a jump upward was taken for the keyboard going.
  await p.tap('#q'); await p.waitForTimeout(60);
  for (const h of [430, 760, 844, 430]) { await p.setViewportSize({ width: 390, height: h }); await p.waitForTimeout(50); }
  await p.waitForTimeout(400); const O1 = await look(); await p.waitForTimeout(1200); const O2 = await look();
  ok('a page that jumps shorter, taller and shorter again while the keyboard opens does not end the search', O1.on && O1.focus === 'q', JSON.stringify([O1.on, O1.focus]));
  ok('nor does it a second later, when the page has settled short', O2.on && O2.focus === 'q', JSON.stringify([O2.on, O2.focus]));
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(700);
  ok('and the keyboard going away after that still ends it', !(await look()).on);
  await p.tap('#q'); await p.waitForTimeout(60); await p.setViewportSize({ width: 390, height: 430 }); await p.waitForTimeout(120); await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(250);
  const Q1 = await look(); await p.waitForTimeout(1300); const Q2 = await look();
  ok('a keyboard put away again within the first second ends it when that second is up, not on the way', Q1.on && !Q2.on, JSON.stringify([Q1.on, Q2.on]));
  // a keyboard already up when the box is tapped (it came from another box): the page growing past where it started is the sign
  await p.setViewportSize({ width: 390, height: 430 }); await p.waitForTimeout(200); await p.tap('#q'); await p.waitForTimeout(1300); const R1 = await look();
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(700); const R2 = await look();
  ok('a keyboard that was already up when the box was tapped ends it when it goes', R1.on && !R2.on, JSON.stringify([R1.on, R2.on]));
  // the page caught at its very shortest when the box is tapped, then a little taller with the keyboard still up: taller than it began is not "gone"
  await p.setViewportSize({ width: 390, height: 300 }); await p.waitForTimeout(150); await p.tap('#q'); await p.waitForTimeout(80); await p.setViewportSize({ width: 390, height: 430 }); await p.waitForTimeout(1500);
  const S1 = await look(); await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(700); const S2 = await look();
  ok('a page that grows a little after the box is tapped, the keyboard still up, does not end it; the full height does', S1.on && !S2.on, JSON.stringify([S1.on, S2.on]));
  // turning the phone ends it: the heights no longer mean anything
  await p.tap('#q'); await p.waitForTimeout(200); const U1 = await look(); await p.setViewportSize({ width: 700, height: 390 }); await p.waitForTimeout(400); const U2 = await look();
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(500);
  ok('turning the phone ends it', U1.on && !U2.on, JSON.stringify([U1.on, U2.on]));

  // ---- Filters, tapped while searching, ends the search and opens its panel (searching had shut it)
  await p.tap('#q'); await p.waitForTimeout(250); const K0 = await look(); await p.tap('#filt-btn'); await p.waitForTimeout(150);
  const K = await look();
  ok('Filters ends the search and opens the panel, with the words kept', K0.on && !K.on && K.filters === true && K.exp === 'true' && K.val === 'mount ida', JSON.stringify([K0.on, K.on, K.filters, K.exp, K.val]));
  await p.tap('#filt-btn'); await p.waitForTimeout(150);

  // ---- the x in the box. The owner, December 31, 2026: "when you type, and you want to clear the type box with one press, the X button
  //      doesn't seem to work anymore. It would either do nothing or open the keyboard again. And if you like open a place and then close
  //      it, then the X disappears ... I would like to clear the type box without having to open the keyboard." That x was the browser's
  //      own, which shows and works as the browser pleases. The Atlas draws its own: there whenever the box holds words, one tap empties
  //      the box, and it neither opens the keyboard nor takes it away.
  const xs = () => p.evaluate(() => { const b = document.querySelector('#q-clear'), q = document.querySelector('#q'); if (!b) return { seen: false, none: true }; const r = b.getBoundingClientRect(), qr = q.getBoundingClientRect();
    return { seen: r.width > 0 && r.height > 0, w: Math.round(r.width), h: Math.round(r.height), inside: r.left >= qr.left && r.right <= qr.right + 1 && r.top >= qr.top - 1 && r.bottom <= qr.bottom + 1, name: b.getAttribute('aria-label') || '',
      own: [...document.styleSheets].some(sh => { try { return [...sh.cssRules].some(r => /#q::-webkit-search-cancel-button/.test(r.selectorText || '') && r.style.display === 'none'); } catch (e) { return false; } }), n: window.__atlasNM.visible().length }; });
  const letgo = async () => { await p.evaluate(() => document.querySelector('#q').blur()); await p.waitForTimeout(450); };
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', ''); await letgo(); const X0 = await xs(), all = X0.n;
  ok('an empty box shows no x', !X0.seen, JSON.stringify(X0));
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', 'mount ida'); await letgo(); const X1 = await xs(), L1 = await look();
  ok('a box with words shows the x, inside the box, big enough for a thumb, with a name', X1.seen && X1.inside && X1.w >= 36 && X1.h >= 36 && /clear/i.test(X1.name), JSON.stringify(X1));
  ok('the page tells the browser not to draw its own x as well', X1.own === true, String(X1.own));
  ok('(the words narrow the list, and the keyboard is away)', X1.n < all && !L1.on && L1.focus !== 'q', JSON.stringify([X1.n, all, L1.on, L1.focus]));
  await p.tap('#q-clear'); await p.waitForTimeout(300); const X2 = await xs(), L2 = await look();
  ok('one tap on the x empties the box and brings every place back', L2.val === '' && X2.n === all && !/Find/.test(L2.note), JSON.stringify([L2.val, X2.n, all, L2.note]));
  ok('without opening the keyboard: the box is not in focus and nothing is searching', !L2.on && L2.focus !== 'q', JSON.stringify([L2.on, L2.focus]));
  ok('and the x goes with the words', !X2.seen, JSON.stringify(X2));
  await p.tap('#q'); await p.waitForTimeout(250); await type('mount ida'); const X3 = await xs();
  await p.tap('#q-clear'); await p.waitForTimeout(450); const X4 = await xs(), L4 = await look();
  ok('with the keyboard up, the x empties the box and leaves the keyboard where it is', X3.seen && L4.val === '' && L4.on && L4.focus === 'q' && X4.n === all, JSON.stringify([X3.seen, L4.val, L4.on, L4.focus, X4.n, all]));
  await type('mount ida'); await p.tap('#q-done'); await p.waitForTimeout(200); await p.tap('#list > li:nth-child(1) > button.item'); await p.waitForTimeout(900);
  await p.click('#tab-list'); await p.waitForTimeout(300); if ((await look()).view !== 'list') { await p.click('#tab-list'); await p.waitForTimeout(300); }
  const X5 = await xs(), L5 = await look();
  ok('after a place is opened and closed the words are still in the box, and so is the x', L5.view === 'list' && L5.val === 'mount ida' && X5.seen, JSON.stringify([L5.view, L5.val, X5.seen]));
  await p.tap('#q-clear'); await p.waitForTimeout(300); const L6 = await look();
  ok('and it still empties the box in one tap, the keyboard staying away', L6.val === '' && !L6.on && L6.focus !== 'q', JSON.stringify([L6.val, L6.on, L6.focus]));
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', 'mount ida'); await letgo(); await p.click('#fclear'); await p.waitForTimeout(300);
  ok('"Clear" beside the count empties the box too, and the x goes', (await look()).val === '' && !(await xs()).seen, JSON.stringify([(await look()).val, (await xs()).seen]));
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q', 'mount ida'); await letgo();

  // ---- a wide screen has the list beside the map and no keyboard over it: nothing changes there
  const c2 = await b.newContext({ viewport: { width: 1280, height: 800 } }), p2 = await c2.newPage(); p2.on('pageerror', e => errs.push('wide: ' + String(e.message)));
  await p2.goto(url); await ready(p2); await p2.waitForTimeout(700); await p2.click('#q'); await p2.waitForTimeout(300); await p2.evaluate(()=>window.__atlasNM.all()); await p2.fill('#q', 'mount ida'); await p2.waitForTimeout(450);
  const W = await p2.evaluate(() => { const q = s => document.querySelector(s), seen = s => { const r = q(s).getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(q(s)).visibility !== 'hidden'; };
    return { on: q('#app').classList.contains('searching'), stage: seen('#stage'), filt: seen('#filt-btn'), done: seen('#q-done'), tabs: seen('.tabs') }; });
  ok('on a wide screen the search box changes nothing', !W.on && W.stage && W.filt && !W.done && W.tabs, JSON.stringify(W));
  await c2.close();

  ok('no errors on the page', errs.length === 0, errs.join(' | '));
  console.log('\n' + (fails.length ? fails.length + ' FAILED' : 'search test: all passed')); await b.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
