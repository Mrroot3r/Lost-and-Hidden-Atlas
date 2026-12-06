// What fonts does this machine's test browser really draw with, and how wide do they run?
//   node tools/fonts_probe.js
// The layout tests (rows of buttons, heights of bars) were measured on the machine the tests were written on. The app asks for IBM Plex
// and falls back to whatever the system gives, so another machine can lay the same page out a row longer and fail a check that has
// nothing to do with the app (GitHub's, December 6, 2026). This prints what each of the app's three font lists resolves to and how wide
// a fixed sentence runs in it, so two machines can be compared line by line. Where the tests were written it prints:
//   body  14px  w=__BODY__   heads 13px  w=__HEAD__   mono 12px  w=__MONO__      (filled in below, WRITTEN)
// A machine whose numbers differ will lay pages out differently: fix its fonts (full.yml), not the test.
const { chromium } = require('playwright');
const { execSync } = require('child_process');
const WRITTEN = { body: 406.2, head: 354.6, mono: 433.5, semi: 385.7 };
const STACKS = { body: '"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif', head: '"IBM Plex Sans Condensed","Arial Narrow","Roboto Condensed",sans-serif', mono: '"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace' };
STACKS.semi = STACKS.body;      // the small buttons are semi-bold (weight 600). These are the machine's own fonts: the app's font comes from the web, and a page measured before it arrives (or with no signal) is drawn with these
const SIZE = { body: 14, head: 13, mono: 12, semi: 13 }, WEIGHT = { semi: 600 }, TEXT = 'Report a problem with this place 0123456789 Visited Favorite';
(async () => {
  for (const n of ['IBM Plex Sans', 'IBM Plex Sans Condensed', 'Arial Narrow', 'system-ui', 'sans-serif', 'monospace']) { let m = '?'; try { m = execSync('fc-match "' + n + '"').toString().trim(); } catch (e) {} console.log('fc-match %s -> %s', n.padEnd(24), m); }
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }), p = await c.newPage();
  await p.setContent('<body style="margin:0">' + Object.keys(STACKS).map(k => '<span id="' + k + '" style="font:' + (WEIGHT[k] || 400) + ' ' + SIZE[k] + 'px ' + STACKS[k].replace(/"/g, "'") + ';white-space:nowrap">' + TEXT + '</span><br>').join('') + '</body>');
  const cdp = await c.newCDPSession(p); await cdp.send('DOM.enable'); await cdp.send('CSS.enable'); const { root } = await cdp.send('DOM.getDocument', { depth: -1 });
  let same = true;
  for (const k of Object.keys(STACKS)) { const { nodeId } = await cdp.send('DOM.querySelector', { nodeId: root.nodeId, selector: '#' + k }); const f = await cdp.send('CSS.getPlatformFontsForNode', { nodeId });
    const w = await p.evaluate(id => Math.round(document.getElementById(id).getBoundingClientRect().width * 10) / 10, k); if (WRITTEN[k] && Math.abs(w - WRITTEN[k]) > 1) same = false;
    console.log('%s %dpx  w=%s  (where the tests were written: %s)  drawn with: %s', k.padEnd(5), SIZE[k], w, WRITTEN[k] || '?', f.fonts.map(x => x.familyName).join(', ')); }
  console.log(same ? 'FONTS: the same widths as where the tests were written' : 'FONTS: DIFFERENT widths from where the tests were written: a layout check that fails here is first a question about fonts');
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
