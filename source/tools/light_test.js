// The LiDAR light is one tap away (the owner, December 5, 2026: "there should be a toggle for light direction that also pops up ... I haven't
// actually tested that at all yet because it's buried in the settings"). While LiDAR shows, as the map or as the compared layer, a small bar
// floats over the map; its button names the light and each tap takes the next of the four.
// Run it after changing lightFloat(), lightSet(), setBase() or setCmp():  node tools/light_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url=process.argv[2]||'http://localhost:8766/index.html';
const fails=[]; const ok=(what,cond,got)=>{ console.log((cond?'ok   ':'FAIL ')+what+(cond||got===undefined?'':'  ['+got+']')); if(!cond) fails.push(what); };
(async()=>{ const b=await chromium.launch(), c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true}), p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(String(e.message)));
  await p.goto(url); await p.waitForFunction(()=>window.__atlasNM&&window.__atlasMap&&window.__atlasNM.sites().length>100,null,{timeout:60000}); await p.waitForTimeout(700);
  const see=()=>p.evaluate(()=>{ const f=document.querySelector('#lightf'), bt=document.querySelector('#lightf-b'), r=f&&!f.hidden?f.getBoundingClientRect():null, bar=document.querySelector('#lbar').getBoundingClientRect(), fd=document.querySelector('#fade'), fr=fd&&!fd.hidden?fd.getBoundingClientRect():null;
    return {there:!!f,shown:!!f&&!f.hidden,label:bt?bt.textContent.trim():'',light:JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')||'{}').ui&&JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).ui.light,inView:!!r&&r.left>=0&&r.right<=innerWidth&&r.bottom<=bar.top+1&&r.height>=30,
      clearOfFade:!r||!fr||r.bottom<=fr.top+1||r.top>=fr.bottom-1,tiles:[...document.querySelectorAll('.leaflet-tile-pane img')].map(i=>i.src).filter(s=>/hillshade|lidar|3DEP|elevation|ImageServer|exportImage/i.test(s)).length}; });
  let S=await see();
  ok('with Streets showing there is no light button',S.there&&!S.shown,JSON.stringify(S));
  await p.click('#lb-lidar'); await p.waitForTimeout(700); S=await see();
  ok('switching LiDAR on brings the light button up, over the map and above the layer bar',S.shown&&S.inView,JSON.stringify(S));
  ok('it names the light in use: the one from the northwest to begin with',/NW/.test(S.label),S.label);
  const seen=[S.label]; for(let i=0;i<4;i++){ await p.click('#lightf-b'); await p.waitForTimeout(350); seen.push((await see()).label); }
  ok('each tap takes the next light, four in all, and the fifth is the first again',new Set(seen.slice(0,4)).size===4&&seen[4]===seen[0],seen.join(' | '));
  await p.click('#lightf-b'); await p.waitForTimeout(500); S=await see();
  ok('the choice is kept, and is the one Map options shows',S.light==='ne'&&/NE/.test(S.label),JSON.stringify([S.light,S.label]));
  await p.click('#lb-opt'); await p.waitForTimeout(500);
  ok('on the web page Map options does not offer "Make a place from a photo": only the Android app can read the phone\'s photos',await p.evaluate(()=>!document.querySelector('#photo-place')));
  ok('Map options has the same light chosen',await p.evaluate(()=>{ const s=document.querySelector('#lidar-light'); return !!s&&s.value==='ne'; }));
  await p.evaluate(()=>{ const s=document.querySelector('#lidar-light'); s.value='s'; s.dispatchEvent(new Event('change',{bubbles:true})); }); await p.waitForTimeout(400);
  await p.evaluate(()=>{ const x=document.querySelector('#sheet-x'); if(x) x.click(); }); await p.waitForTimeout(400); S=await see();
  ok('and a light chosen in Map options shows on the button',/\bS\b/.test(S.label)&&S.light==='s',JSON.stringify([S.light,S.label]));
  await p.click('#lb-streets'); await p.waitForTimeout(500); S=await see();
  ok('back on Streets the button goes away',!S.shown,JSON.stringify(S));
  await p.click('#lb-cmp'); await p.waitForTimeout(700); S=await see();
  ok('comparing against LiDAR brings it back: the light matters there too',S.shown&&S.inView,JSON.stringify(S));
  await p.click('#lb-cmp'); await p.waitForTimeout(700); S=await see();
  ok('laid over the map with its strength slider, the two bars do not sit on each other',S.shown&&S.clearOfFade,JSON.stringify(S));
  ok('the diary has the changes of light',(await p.evaluate(()=>window.__atlasDbg.log().filter(x=>x[1]==='set'&&/^light=/.test(x[2])).length))>=5);
  ok('no script errors',errs.length===0,errs.join(' | '));
  await b.close();
  if(fails.length){ console.log('\n'+fails.length+' FAILED'); process.exit(1); } console.log('\nlight test passed');
})();
