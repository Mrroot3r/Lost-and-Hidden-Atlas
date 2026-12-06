// The Log tab stays short (the owner, December 5, 2026: "the clutter is crazy ... making a really long scroll list ... Less is more").
// With his four walks loaded the tab held 99 buttons: every walk showed eight, all the time, and he had 27 walks.
// Now: one line a walk, the newest open; only the open walk has buttons, and most of those sit behind "More"; eight walks listed until asked for all.
// Run it after changing renderLog0() or the walk card:  node tools/logtab_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url=process.argv[2]||'http://localhost:8766/index.html';
const LAT=40, LON=-75, T0=1795000000, LS='lost-hidden-atlas-v1';
const walk=i=>({id:'w'+i,name:'Made-up walk '+i,site:null,t0:T0-i*86400,t1:T0-i*86400+600,pts:[[LAT,LON,T0-i*86400],[LAT+0.001,LON,T0-i*86400+300],[LAT+0.002,LON,T0-i*86400+600]],
  notes:i===1?[{t:T0-86400+100,x:'A note',la:LAT+0.0005,lo:LON}]:[],media:i===1?[{k:'i',id:'p1',n:'p1.jpg',t:T0-86400+200,la:LAT+0.001,lo:LON},{k:'i',id:'p2',n:'p2.jpg',t:T0-86400+210,la:LAT+0.001,lo:LON}]:[]});
const fails=[]; const ok=(what,cond,got)=>{ console.log((cond?'ok   ':'FAIL ')+what+(cond||got===undefined?'':'  ['+got+']')); if(!cond) fails.push(what); };
(async()=>{ const b=await chromium.launch(), c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true}), p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(String(e.message)));
  await p.addInitScript(a=>{ if(!localStorage.getItem(a[0])) localStorage.setItem(a[0],JSON.stringify({logs:a[1],set:{photoPins:false}})); },[LS,[1,2,3,4,5,6,7,8,9,10].map(walk)]);
  await p.goto(url); await p.waitForFunction(()=>window.__atlasNM&&window.__atlasNM.sites().length>100,null,{timeout:60000}); await p.waitForTimeout(700);
  await p.click('#tab-log'); await p.waitForTimeout(500);
  const see=()=>p.evaluate(()=>{ const v=document.querySelector('#v-log'), vis=e=>!!(e.offsetWidth||e.offsetHeight||e.getClientRects().length), B=[...v.querySelectorAll('button')].filter(vis);
    return {open:[...v.querySelectorAll('.logitem')].map(e=>e.getAttribute('data-id')),rows:[...v.querySelectorAll('.logrow')].map(e=>e.getAttribute('data-id')),btn:B.length,names:B.map(e=>e.textContent.trim()),
      top:(v.querySelector('.logtop')||{textContent:''}).textContent.trim().split(/\s+/).length,h:v.scrollHeight,all:(B.find(e=>/^Show all/.test(e.textContent.trim()))||{textContent:''}).textContent.trim()}; });
  let S=await see();
  ok('the newest walk is open and the others are one line each',S.open.join()==='w1'&&S.rows.join()==='w2,w3,w4,w5,w6,w7,w8',JSON.stringify([S.open,S.rows]));
  ok('eight walks are listed, and one button offers the rest',S.all==='Show all 10 walks',S.all);
  ok('ten walks, about twenty buttons: it was eight a walk',S.btn<=22,S.btn+': '+S.names.join(' | '));
  ok('the open walk shows what is used most, and a More',['Show on map','Photos and videos','More'].every(n=>S.names.includes(n)),S.names.join(' | '));
  ok('sharing, renaming and deleting are not on show until More is tapped',!['Share this walk','GPX track','Copy notes','Rename','Delete','Episode kit'].some(n=>S.names.includes(n)),S.names.join(' | '));
  ok('the words at the top are few',S.top<=45,S.top+' words');
  ok('the whole tab is short: under three screens of the panel',S.h<1300,S.h+' px');
  await p.click('#v-log .logmore'); await p.waitForTimeout(300); S=await see();
  ok('More shows the rest for that walk',['Share this walk','GPX track','Copy notes','Episode kit','Rename','Delete'].every(n=>S.names.includes(n)),S.names.join(' | '));
  await p.evaluate(()=>{ [...document.querySelectorAll('#v-log .logitem button')].find(x=>x.textContent.trim()==='Rename').click(); }); await p.waitForTimeout(200);
  ok('Rename still turns the name into a box to type in',await p.evaluate(()=>!!document.querySelector('#v-log .logitem input[aria-label="Log name"]')));
  await p.evaluate(()=>{ const i=document.querySelector('#v-log .logitem input[aria-label="Log name"]'); i.value='Renamed walk'; i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter'})); }); await p.waitForTimeout(300);
  ok('and the new name is kept',await p.evaluate(()=>/Renamed walk/.test(document.querySelector('#v-log .logitem').textContent)));
  await p.click('#v-log .logrow[data-id="w3"]'); await p.waitForTimeout(400); S=await see();
  ok('tapping another walk\'s line opens it and shuts the one that was open',S.open.join()==='w3'&&S.rows.includes('w1')&&!S.rows.includes('w3'),JSON.stringify([S.open,S.rows]));
  ok('More is shut again on the newly opened walk',!S.names.includes('Delete'),S.names.join(' | '));
  await p.click('#v-log .logitem .loghead'); await p.waitForTimeout(400); S=await see();
  ok('tapping the open walk\'s own heading shuts it: every walk is a line',S.open.length===0&&S.rows.length===8,JSON.stringify([S.open,S.rows]));
  await p.click('#tab-log'); await p.waitForTimeout(400); S=await see();
  ok('and it stays shut when the tab is drawn again',S.open.length===0,JSON.stringify(S.open));
  await p.evaluate(()=>{ [...document.querySelectorAll('#v-log button')].find(x=>/^Show all/.test(x.textContent.trim())).click(); }); await p.waitForTimeout(400); S=await see();
  ok('"Show all" lists every walk',S.rows.length===10&&!S.all,JSON.stringify(S.rows));
  await p.click('#v-log .logrow[data-id="w1"]'); await p.waitForTimeout(400); await p.click('#v-log .logmore'); await p.waitForTimeout(300);
  await p.evaluate(()=>{ [...document.querySelectorAll('#v-log .logitem button')].find(x=>x.textContent.trim()==='Delete').click(); }); await p.waitForTimeout(200);
  ok('Delete still asks once more',await p.evaluate(()=>[...document.querySelectorAll('#v-log .logitem button')].some(x=>/^Really delete\?/.test(x.textContent.trim()))));
  ok('a shared walk or a GPX file can still be opened from the tab',await p.evaluate(()=>!!document.querySelector('#v-log #walk-file')&&[...document.querySelectorAll('#v-log button')].some(x=>/shared walk or GPX/.test(x.textContent))));
  ok('the open walk says what it holds in its heading: when, how far, how long, how many pictures',await p.evaluate(()=>{ const t=document.querySelector('#v-log .logitem .loghead').textContent; return /mi|km/.test(t)&&/2 photos/.test(t)&&/1 note/.test(t); }));
  ok('no script errors',errs.length===0,errs.join(' | '));
  await b.close();
  if(fails.length){ console.log('\n'+fails.length+' FAILED'); process.exit(1); } console.log('\nlog tab test passed');
})();
