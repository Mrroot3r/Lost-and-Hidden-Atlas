// Stars in the app: how exciting a place is to find, 1 to 5 (the owner, December 25, 2026: "here's a castle on an island that I've
// never heard of. That's awesome. That's a 5 out of 5. And here's a plaque or something ... I want to make it easier to find the more
// interesting stuff first. And this definitely, I'd want to be able to search this"). The build puts the rating on every place as sr
// (tools/starrule.py, tools/star_test.py); this is what the app does with it:
//   - the place page shows the stars before the line under the name, filled ones only (a rank, as in a guidebook, not a score out
//     of five with empty stars), and a tap says what that many stars mean
//   - a row of the list carries them after the name for a 4 or a 5, and no others: most places are a 2 or a 3 (drawn by the style
//     sheet from data-stars, so the name's own text stays the name)
//   - Sort has "Most stars": higher first, and inside one rating the nearest, or by name with nowhere to count from. It is how
//     the list opens: a reader whose list was "Nearest first" only because that was how it came is moved over once
//   - a search keeps its own order (a hit in the name before a hit in the text) and inside each puts the order chosen
//   - Filters has one row, "Stars", of three chips (three stars and up, four and up, five), one on at a time, which counts as one filter
//   - a place the reader added has no rating: it shows no stars, sorts last under "Most stars" and is left out by the filter
//   node tools/stars_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing starWords(), starSay(), sortSites(), the stars filter (F.stars, #fg-stars) or the stars on the place page.
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+String(extra).slice(0,260)+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const errs=[];
  const c=await b.newContext({viewport:{width:412,height:915},hasTouch:true,isMobile:true}), p=await c.newPage(); p.on('pageerror',e=>errs.push(e.message));
  await p.goto(url); await p.waitForFunction(()=>window.__atlasMap&&window.__atlasGo&&window.__atlasNM); await p.waitForTimeout(900);
  const go=async id=>{ await p.evaluate(id=>{ location.hash='#'+id; },id); await p.waitForFunction(id=>{ const h=document.querySelector('#v-detail h2'); return h&&!document.querySelector('#v-detail').hidden&&location.hash==='#'+id; },id,{timeout:6000}).catch(()=>{}); await p.waitForTimeout(600); };
  const setF=(sel,v,ev)=>p.evaluate(a=>{ const n=document.querySelector(a[0]); if(!n) return false; n.value=a[1]; n.dispatchEvent(new Event(a[2],{bubbles:true})); return n.value===a[1]; },[sel,v,ev]);
  const vis=()=>p.evaluate(()=>window.__atlasNM.visible().map(s=>({id:s.id,sr:s.sr||0,n:(s.name+' '+(s.name2||'')).toLowerCase(),name:s.name})));
  const count=()=>p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0]);

  // ---- 1. the data and the words ----
  const D=await p.evaluate(()=>{ const S=window.__atlasNM.sites(), n={}; S.forEach(s=>{ n[s.sr]=(n[s.sr]||0)+1; }); return {all:S.length,n:n,none:S.filter(s=>!(s.sr>=1&&s.sr<=5)).length}; });
  ok('every place of the Atlas comes with its stars, and the 5s are few',D.none===0&&D.n[5]>=1&&D.n[5]<D.all/200&&D.n[2]>D.n[4],JSON.stringify(D));
  const W=await p.evaluate(()=>{ const G=window.__atlasGo, o=x=>Object.assign({id:'t',name:'T',name2:'',town:'X',years:'1850',st:'standing',cat:'house',tags:[]},x); if(!G.stars||!G.starSay) return null;
    return {s:[1,2,3,4,5].map(k=>G.stars(o({sr:k}))),none:G.stars(o({})),say:[1,2,3,4,5].map(k=>G.starSay(o({sr:k}))),sayNone:G.starSay(o({}))}; });
  ok('the stars are filled ones only, as many as the rating',!!W&&W.s.join('|')==='\u2605|\u2605\u2605|\u2605\u2605\u2605|\u2605\u2605\u2605\u2605|\u2605\u2605\u2605\u2605\u2605',W&&W.s.join('|'));
  ok('a place with no rating (one the reader added) shows none',!!W&&W.none===''&&W.sayNone==='',W&&[W.none,W.sayNone]);
  ok('each rating says what it means, in words a stranger can use',!!W&&/^5 stars: .*two hours/i.test(W.say[4])&&/^4 stars: .*detour/i.test(W.say[3])&&/^3 stars: .*stop/i.test(W.say[2])&&/^2 stars: .*common kind/i.test(W.say[1])&&/^1 star: .*little to see/i.test(W.say[0]),W&&W.say.join(' / '));

  // ---- 2. the place page ----
  await go('bannerman');
  let P=await p.evaluate(()=>{ const e=document.querySelector('#v-detail #d-stars'); return e?{t:e.textContent,tag:e.tagName,label:e.getAttribute('aria-label')||'',inSub:!!e.closest('.subrow'),before:!!(e.compareDocumentPosition(document.querySelector('#v-detail .subw'))&4),h:Math.round(e.getBoundingClientRect().height)}:null; });
  ok('place page: a 5 shows five stars, in the line under the name and before its words',!!P&&P.t==='\u2605\u2605\u2605\u2605\u2605'&&P.inSub&&P.before,JSON.stringify(P));
  ok('place page: the stars are a button that says the rating to a screen reader',!!P&&P.tag==='BUTTON'&&/^5 stars/.test(P.label),JSON.stringify(P));
  if(P){ await p.click('#v-detail #d-stars'); await p.waitForTimeout(300); }
  const B=await p.evaluate(()=>{ const x=document.querySelector('#banner'); return x&&!x.hidden?x.textContent:''; });
  ok('place page: a tap on them says what five stars mean',/5 stars: .*two hours/i.test(B),B);
  await go('pig-rock-speculator');
  P=await p.evaluate(()=>{ const e=document.querySelector('#v-detail #d-stars'); return e?e.textContent:null; });
  ok('place page: a 2 shows two',P==='\u2605\u2605',P);
  const subH=await p.evaluate(()=>{ const r=document.querySelector('#v-detail .subrow'); return r?Math.round(r.getBoundingClientRect().height):0; });
  ok('place page: the line under the name stays one or two lines high at phone size',subH>0&&subH<=64,subH);

  // ---- 3. the list ----
  await p.evaluate(()=>{ location.hash=''; document.querySelector('[data-view="list"]')&&document.querySelector('[data-view="list"]').click(); }); await p.waitForTimeout(500);
  await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(300);
  const opts=await p.evaluate(()=>[...document.querySelectorAll('#sort option')].map(o=>o.value+':'+o.textContent));
  ok('Sort offers "Most stars"',opts.some(o=>/^stars:Most stars$/.test(o)),opts.join(', '));
  const all=await count();
  await setF('#sort','stars','change'); await p.waitForTimeout(700);
  let v=await vis();
  ok('Most stars: the list runs from the 5s down, and no place is lost',v.length===all&&v[0].sr===5&&v.every((x,i)=>i===0||x.sr<=v[i-1].sr),JSON.stringify(v.slice(0,6).map(x=>x.id+' '+x.sr)));
  ok('Most stars: with nowhere to count from, places of one rating are in order of name',v.slice(0,D.n[5]).every((x,i,a)=>i===0||a[i-1].name.localeCompare(x.name)<=0),v.slice(0,6).map(x=>x.name).join(' | '));
  const rows=await p.evaluate(()=>[...document.querySelectorAll('#list .item')].slice(0,120).map(r=>({id:r.dataset.id,st:(r.querySelector('b')||{dataset:{}}).dataset.stars||'',name:(r.querySelector('b')||{}).textContent||''})));
  const byId={}; v.forEach(x=>{ byId[x.id]=x; });
  ok('list: a row of a 5 or a 4 carries its stars after the name',rows.length>20&&rows.filter(r=>byId[r.id]&&byId[r.id].sr>=4).every(r=>r.st==='\u2605'.repeat(byId[r.id].sr))&&rows[0].st==='\u2605\u2605\u2605\u2605\u2605',JSON.stringify(rows.slice(0,3)));
  ok('list: the name in the row is still the name and nothing else',rows.every(r=>!byId[r.id]||r.name===byId[r.id].name),JSON.stringify(rows[0]));
  const drawn=await p.evaluate(()=>{ const b=document.querySelector('#list .item b[data-stars]'); return b?getComputedStyle(b,'::after').content:''; });
  ok('list: the stars are drawn after it',/\u2605{4}/.test(drawn),drawn);
  await setF('#sort','name','change'); await p.waitForTimeout(700);
  const rows2=await p.evaluate(()=>[...document.querySelectorAll('#list .item')].slice(0,120).map(r=>({id:r.dataset.id,st:(r.querySelector('b')||{dataset:{}}).dataset.stars||'',name:(r.querySelector('b')||{}).textContent||''})));
  ok('list: a row of a 3 or less carries none',rows2.length>20&&rows2.filter(r=>byId[r.id]&&byId[r.id].sr<=3).length>10&&rows2.filter(r=>byId[r.id]&&byId[r.id].sr<=3).every(r=>r.st===''),JSON.stringify(rows2.slice(0,3)));

  // ---- 4. a search keeps its own order, and inside it the order chosen ----
  // After typing in the search box the test lets go of it, as a reader puts the keyboard away: on a phone the list has the whole screen while the box has the keyboard (searchStart in app.js), and the map cannot be touched.
  // Before a word is typed the places' write-ups are fetched (window.__atlasNM.all()): they come in behind a search since January 2027, and the
  // list and the map grow as they do, so a count read while they were still coming did not match what was drawn a moment later.
  await setF('#sort','stars','change'); await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q','castle'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(900); v=await vis();
  const hit=v.filter(x=>x.n.indexOf('castle')>=0), firstMiss=v.findIndex(x=>x.n.indexOf('castle')<0);
  ok('search: places with the word in their name still come before the others',hit.length>20&&(firstMiss<0||v.slice(firstMiss).every(x=>x.n.indexOf('castle')<0)),hit.length+' of '+v.length+', first other at '+firstMiss);
  // names with the word as a word come ahead of names that only hold it inside a longer word (qTier, December 30, 2026); the stars order each group
  { const starts=x=>x.n.split(/[^a-z0-9]+/).some(t=>t.indexOf('castle')===0), w0=hit.filter(starts), w1=hit.filter(x=>!starts(x)), desc=a=>a.every((x,i)=>i===0||x.sr<=a[i-1].sr);
    ok('search: and among them the most stars come first, the word as a word ahead of the word inside another',hit[0].sr>=4&&w0.length>20&&desc(w0)&&desc(w1)&&hit.slice(0,w0.length).every(starts),w0.length+' and '+w1.length+': '+hit.slice(0,5).map(x=>x.id+' '+x.sr).join(', ')); }
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); await setF('#sort','time','change'); await p.waitForTimeout(700);
  await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(300);      // typing in the search box shut the panel (searchStart): open it again for the checks below

  // ---- 5. the filter ----
  const chips=()=>p.evaluate(()=>{ const g=document.querySelector('#fg-stars'); if(!g) return null; const r=g.getBoundingClientRect(); return {lbl:(g.querySelector('.lbl')||{}).textContent||'',c:[...g.querySelectorAll('.chip')].map(c=>({t:c.textContent,a:c.getAttribute('aria-label'),on:c.getAttribute('aria-pressed')==='true'})),h:Math.round(r.height),right:Math.round(Math.max(...[...g.querySelectorAll('.chip')].map(c=>c.getBoundingClientRect().right))),vw:innerWidth,above:!!(g.compareDocumentPosition(document.querySelector('#fg-st'))&4)}; });
  const tap=async n=>{ await p.evaluate(n=>{ const c=document.querySelector('#fg-stars .chip[data-n="'+n+'"]'); if(c) c.click(); },n); await p.waitForTimeout(700); };
  let fo=await chips();
  ok('Filters: a row "Stars" with three choices, said in stars and read out in words',!!fo&&/^stars$/i.test(fo.lbl)&&fo.c.map(c=>c.t).join(' | ')==='\u2605\u2605\u2605+ | \u2605\u2605\u2605\u2605+ | \u2605\u2605\u2605\u2605\u2605'&&fo.c.map(c=>c.a).join(' | ')==='3 stars and up | 4 stars and up | 5 stars'&&fo.c.every(c=>!c.on),JSON.stringify(fo));
  ok('Filters: the row is one line at phone size, inside the screen, above the other rows of chips',!!fo&&fo.h>0&&fo.h<=48&&fo.right<=fo.vw&&fo.above,JSON.stringify(fo&&[fo.h,fo.right,fo.vw,fo.above]));
  await tap(4); v=await vis(); fo=await chips();
  let btn=await p.evaluate(()=>document.querySelector('#filt-btn').textContent.trim());
  ok('4 stars and up: only 4s and 5s are listed, the count says how many, and it counts as one filter',v.length===D.n[4]+D.n[5]&&v.every(x=>x.sr>=4)&&(await count())===v.length&&/1$/.test(btn)&&!!fo&&fo.c.map(c=>c.on).join()==='false,true,false',v.length+' of '+(D.n[4]+D.n[5])+' | '+btn+' | '+(fo&&fo.c.map(c=>c.on)));
  await tap(5); v=await vis(); fo=await chips();
  ok('5 stars: only the 5s, and it takes the place of the other choice',v.length===D.n[5]&&v.every(x=>x.sr===5)&&!!fo&&fo.c.map(c=>c.on).join()==='false,false,true',v.length+' | '+(fo&&fo.c.map(c=>c.on)));
  await tap(5); v=await vis();
  ok('a tap on the choice that is on takes it off',v.length===all,v.length);
  await tap(3); v=await vis();
  ok('3 stars and up: the 1s and 2s are left out',v.length===D.n[3]+D.n[4]+D.n[5]&&v.every(x=>x.sr>=3),v.length);
  await p.evaluate(()=>{ const b=document.querySelector('#f-clear-top'); if(b) b.click(); }); await p.waitForTimeout(700);
  const after=await p.evaluate(()=>({n:window.__atlasNM.visible().length,on:[...document.querySelectorAll('#fg-stars .chip')].filter(c=>c.getAttribute('aria-pressed')==='true').length}));
  ok('Clear all filters brings every place back and leaves no choice on',after.n===all&&after.on===0,JSON.stringify(after));

  // ---- 6. a place the reader added has no rating ----
  await p.evaluate(()=>window.__atlasNM.addMine({id:'my-star-test',name:'Aaa my own spot',name2:'',town:'Nowhere',years:'',st:'standing',cat:'house',lat:42.6,lon:-73.8,prec:'site',acc:'view',eff:'drive',tags:[],mine:true,story:'',look:'',hook:'',accn:'',links:[]})); await p.waitForTimeout(600);
  await setF('#sort','stars','change'); await p.waitForTimeout(700); v=await vis();
  const mi=v.findIndex(x=>x.id==='my-star-test');
  ok('own place: under "Most stars" it comes after every rated place',mi>=0&&v.slice(mi).every(x=>x.sr===0)&&v.slice(0,mi).every(x=>x.sr>=1),mi+' of '+v.length);
  await tap(3); v=await vis();
  ok('own place: the stars filter leaves it out',v.length>100&&!v.some(x=>x.id==='my-star-test'));
  await tap(3); await setF('#sort','time','change'); await p.waitForTimeout(500);
  await go('my-star-test');
  const mine=await p.evaluate(()=>({h:(document.querySelector('#v-detail h2')||{}).textContent||'',st:!!document.querySelector('#v-detail #d-stars')}));
  ok('own place: its page shows no stars',/my own spot/.test(mine.h)&&!mine.st,JSON.stringify(mine));

  // ---- 7. the Guide's legend says what the stars are (their line in "Things to try" came out once the owner had marked it as working) ----
  await p.evaluate(()=>{ location.hash=''; document.querySelector('#tab-guide').click(); }); await p.waitForTimeout(600);
  const leg=await p.evaluate(()=>{ const g=document.querySelector('#v-guide .guide-legend'); const x=g&&[...g.querySelectorAll('span')].find(n=>/^\u2605+/.test(n.textContent)&&/exciting/.test(n.textContent)); return {line:x?x.textContent:'',words:document.querySelector('#v-guide').textContent.trim().split(/\s+/).length}; });
  ok('Guide: the legend has a line for the stars, and the Guide is still short',/\u2605.*exciting/.test(leg.line)&&leg.words<=700,JSON.stringify(leg));

  // ---- 8. the list opens best first (the owner, December 25, 2026: "Change it to most stars ... that'll show cool stuff") ----
  const fresh=async(seed,act)=>{ const c2=await b.newContext({viewport:{width:412,height:915},hasTouch:true,isMobile:true}), q=await c2.newPage();
    if(seed) await q.addInitScript(x=>{ try{ if(!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify(x)); }catch(e){} },seed);
    const look=async()=>{ await q.goto(url); await q.waitForFunction(()=>window.__atlasMap&&window.__atlasNM&&window.__atlasNM.visible().length>100); await q.waitForTimeout(700); return q.evaluate(()=>({sort:document.querySelector('#sort').value,sr:window.__atlasNM.visible().slice(0,4).map(s=>s.sr||0)})); };
    let r=await look(); if(act){ await act(q); await q.waitForTimeout(900); r=[r,await look()]; } await c2.close(); return r; };
  let n1=await fresh(null);
  ok('a new reader: the list opens with the most stars first',n1.sort==='stars'&&n1.sr[0]===5&&n1.sr.every((x,i,a)=>i===0||x<=a[i-1]),JSON.stringify(n1));
  n1=await fresh({v:1,status:{},ui:{sort:'time'}},q=>q.evaluate(()=>{ const n=document.querySelector('#sort'); n.value='time'; n.dispatchEvent(new Event('change',{bubbles:true})); }));
  ok('a reader from before, whose list was nearest first because that was how it came: moved to the most stars, once',n1[0].sort==='stars'&&n1[0].sr[0]===5,JSON.stringify(n1[0]));
  ok('and one who then picks "Nearest first" keeps it',n1[1].sort==='time',JSON.stringify(n1[1]));
  n1=await fresh({v:1,status:{},ui:{sort:'name'}});
  ok('a reader who had chosen another order keeps it',n1.sort==='name',JSON.stringify(n1));

  ok('no script errors',errs.length===0,errs.join(' | '));
  console.log(fails.length?fails.length+' FAILED':'stars test passed'); await b.close(); process.exit(fails.length?1:0);
})();
