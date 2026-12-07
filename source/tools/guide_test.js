// The Guide tab is short and starts with the legend; the long reading is a second page; nothing in it is about one state
// (the owner, December 5, 2026: "the guide ... really needs the fat trimmed ... the legend needs to be like right at the top ... Less is more.
// A field handbook is fine ... second page. New York part, go away. No one wants that. Sources under settings").
// It was 10,270 words, 7,550 of them a list of every research batch.
// Run it after changing renderGuide(), the handbook or the "Sources and credits" section:  node tools/guide_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url=process.argv[2]||'http://localhost:8766/index.html';
const fails=[]; const ok=(what,cond,got)=>{ console.log((cond?'ok   ':'FAIL ')+what+(cond||got===undefined?'':'  ['+got+']')); if(!cond) fails.push(what); };
const ONE_STATE=/Penal Law|NYCRR|\bECL\b|\bDEC\b|\bDCR\b|\bDEM\b|M\.G\.L|R\.I\. Gen|New York|\bNYS\b|Albany|Schenectady|Troy\b|Saratoga|Catskill|Adirondack|Capital District|Massachusetts|Rhode Island|Forest Preserve/;
(async()=>{ const b=await chromium.launch(), c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true}), p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(String(e.message)));
  await p.goto(url); await p.waitForFunction(()=>window.__atlasNM&&window.__atlasNM.sites().length>100,null,{timeout:60000}); await p.waitForTimeout(700);
  await p.click('#tab-guide'); await p.waitForTimeout(500);
  const page=()=>p.evaluate(()=>{ const v=document.querySelector('#v-guide'), first=v.firstElementChild; return {words:v.textContent.trim().split(/\s+/).length,text:v.textContent,firstCls:first?first.className:'',firstTag:first?first.tagName:'',
    legendShown:!!first&&first.getBoundingClientRect().height>60&&!first.closest('details'),heads:[...v.querySelectorAll('details > summary')].map(s=>s.textContent.trim()),btns:[...v.querySelectorAll('button')].map(x=>x.textContent.trim()),h:v.scrollHeight}; });
  let G=await page();
  ok('the Guide opens on the legend: it is the first thing, in view, not folded away',/guide-legend/.test(G.firstCls)&&G.legendShown&&/still standing/.test(G.text)&&/railroad/i.test(G.text),JSON.stringify([G.firstCls,G.legendShown]));
  ok('the legend says what the rings and the flame mean',/approximate/.test(G.text)&&/walk passed/.test(G.text)&&/burned/.test(G.text));
  ok('and what the small dot beside a pin is: an odd find at that place',/odd find at a place/i.test(G.text));
  ok('the whole Guide is at most 700 words: it was 10,270',G.words<=700,G.words+' words');
  ok('it is about what the app does: finding places, a place\'s page, the map, Near me, the field log, adding a place, settings',['Find places','A place’s page','The map','Near me','Field log and photo pins','Add a place','Settings and backups'].every(h=>G.heads.includes(h)),G.heads.join(' | '));
  ok('nothing in it is about one state',!ONE_STATE.test(G.text),(G.text.match(ONE_STATE)||[''])[0]);
  ok('the list of every research batch is gone from it, and so is "About this data"',!G.heads.includes('About this data')&&!/Later batches added/.test(G.text));
  ok('a place can still be sent without a pin from the Guide',await p.evaluate(()=>{ const a=document.querySelector('#v-guide #share-blank a.share-gh'); return !!a&&/template=lead\.yml/.test(a.href); }));
  ok('it has a button to Settings and one to the field handbook',G.btns.includes('Open Settings')&&G.btns.includes('Field handbook'),G.btns.join(' | '));
  await p.evaluate(()=>{ [...document.querySelectorAll('#v-guide button')].find(x=>x.textContent.trim()==='Field handbook').click(); }); await p.waitForTimeout(400);
  const H=await page();
  ok('the field handbook is a second page with its own way back',H.btns.some(x=>/Back to the guide/.test(x))&&!H.heads.includes('Find places'),H.btns.join(' | '));
  ok('it holds the long reading: finding a ruin, reading LiDAR, old maps, research tools, access, safety',['Finding a ruin','Reading LiDAR','Old air photos and maps','Research tools','Access and the law','Safety'].every(h=>H.heads.includes(h)),H.heads.join(' | '));
  ok('the handbook is at most 900 words',H.words<=900,H.words+' words');
  ok('nothing in the handbook is about one state either',!ONE_STATE.test(H.text),(H.text.match(ONE_STATE)||[''])[0]);
  ok('it still says the plain rules: no buildings without permission, take nothing, leave when asked',/No buildings without permission/.test(H.text)&&/Never take anything/.test(H.text)&&/Leave as soon as you are asked/.test(H.text));
  ok('and that trespass law differs from state to state',/differs/.test(H.text)&&/not legal advice/.test(H.text));
  ok('the research tools are links',await p.evaluate(()=>document.querySelectorAll('#v-guide a[href^="https://"]').length>=8));
  await p.evaluate(()=>{ [...document.querySelectorAll('#v-guide button')].find(x=>/Back to the guide/.test(x.textContent)).click(); }); await p.waitForTimeout(400);
  G=await page(); ok('Back returns to the short Guide, legend first',/guide-legend/.test(G.firstCls)&&G.heads.includes('Find places'),G.firstCls);
  await p.evaluate(()=>{ [...document.querySelectorAll('#v-guide button')].find(x=>x.textContent.trim()==='Open Settings').click(); }); await p.waitForTimeout(600);
  const S=await p.evaluate(()=>{ const s=[...document.querySelectorAll('#sheet-b details summary')].find(x=>/^Sources and credits/.test(x.textContent)); if(!s) return null; s.parentNode.open=true; const t=s.parentNode.textContent; return {words:t.trim().split(/\s+/).length,text:t}; });
  ok('Settings has "Sources and credits": who the imagery, the lines and the routing come from',!!S&&/OpenStreetMap/.test(S.text)&&/USGS/.test(S.text)&&/Natural Earth/.test(S.text),S?S.words+' words':'missing');
  ok('it counts the research batches and does not list them: under 600 words',!!S&&S.words<600&&/batches/.test(S.text),S?S.words+' words':'missing');
  ok('no script errors',errs.length===0,errs.join(' | '));
  await b.close();
  if(fails.length){ console.log('\n'+fails.length+' FAILED'); process.exit(1); } console.log('\nguide test passed');
})();
