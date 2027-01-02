// The mark before a place's name is the icon of its kind, as its pin is on the map (the owner, December 25, 2026: the list "still
// uses the stars and stuff for locations ... I think it would be good if it showed like the icon it actually used").
//   - in the list of places, on the place page's badges and in "Close by": the kind's icon in the kind's colour, solid for a place
//     still standing, half filled for ruins and traces, in outline when nothing is left: what pinIcon() draws on the map
//   - a place of the reader's own stays a diamond, as its pin does
//   - with the old look chosen in Settings ("Stars and dots"), or "Pins as one picture" off, it is the star, circle or ring it was
//   node tools/listmark_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing dot(), glyphEl(), pinIcon() or the rows of renderList().
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+String(extra).slice(0,280)+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const errs=[];
  const c=await b.newContext({viewport:{width:412,height:915},hasTouch:true,isMobile:true}), p=await c.newPage(); p.on('pageerror',e=>errs.push(e.message));
  await p.goto(url); await p.waitForFunction(()=>window.__atlasMap&&window.__atlasGo&&window.__atlasNM); await p.waitForTimeout(900);
  const setSort=v=>p.evaluate(v=>{ const n=document.querySelector('#sort'); n.value=v; n.dispatchEvent(new Event('change',{bubbles:true})); },v);
  // what each of the first rows shows, beside what the map's own pin for that place is made of
  const rows=()=>p.evaluate(()=>{ const B={}; window.__atlasNM.sites().forEach(s=>{ B[s.id]=s; }); const G=window.__atlasGo;
    return [...document.querySelectorAll('#list li button[data-id]')].slice(0,120).map(r=>{ const s=B[r.dataset.id]; if(!s) return null; const g=r.querySelector('.gdot'), old=r.querySelector('.dot'), sv=g&&g.querySelector('svg');
      const pin=G.pinIcon(s).options.html, d=(/ d="([^"]+)"/.exec(pin)||[])[1]||'', paths=sv?[...sv.querySelectorAll('path')]:[], box=sv?sv.getBoundingClientRect():{width:0,height:0}, row=r.getBoundingClientRect();
      return {id:s.id,st:s.st,mine:!!s.mine,icon:!!sv,old:old?old.className:'',same:paths.length>0&&paths.every(q=>q.getAttribute('d')===d),half:!!(sv&&sv.querySelector('svg')),white:paths.some(q=>q.getAttribute('fill')==='#fff'),dash:paths.some(q=>!!q.getAttribute('stroke-dasharray')),faint:paths.some(q=>q.getAttribute('opacity')==='.4'),w:Math.round(box.width),h:Math.round(box.height),inRow:!!sv&&box.left>=row.left&&box.right<=row.left+48,ink:(paths[paths.length-1]||{getAttribute(){return '';}}).getAttribute('fill')||(paths[0]&&paths[0].getAttribute('stroke'))||''}; }).filter(Boolean); });
  await p.evaluate(()=>window.__atlasMap.setView([42.65,-73.75],12,{animate:false})); await p.waitForTimeout(600);      /* close in, where the map's pins are icons: pinIcon() is asked what it draws there */
  await setSort('name'); await p.waitForTimeout(700); let R=await rows();
  const st=R.filter(x=>x.st==='standing'), ru=R.filter(x=>x.st==='ruins'||x.st==='traces'), go=R.filter(x=>x.st==='gone'||x.st==='marker');
  ok('list: every row has the icon of its kind in front, and no star, circle or ring',R.length>=100&&R.every(x=>x.icon&&!x.old),JSON.stringify(R.find(x=>!x.icon||x.old)||R.length));
  ok('list: it is the very shape the map draws for that place',R.every(x=>x.same),JSON.stringify(R.find(x=>!x.same)||''));
  ok('list: a place still standing is solid',st.length>20&&st.every(x=>!x.half&&!x.white&&!x.dash&&!x.faint),st.length+' standing');
  ok('list: ruins and traces are half filled (a kind drawn in line: faint above, whole below)',ru.length>=2&&ru.every(x=>x.half&&(x.white||x.faint)),ru.length+' ruins or traces');
  ok('list: a place with nothing left is in outline (a kind drawn in line: in dashes)',go.length>=1&&go.every(x=>!x.half&&(x.white||x.dash)),go.length+' gone');
  ok('list: the icon is 16 pixels and sits at the left of its row',R.every(x=>x.w===16&&x.h===16&&x.inRow),JSON.stringify(R.find(x=>x.w!==16||!x.inRow)||''));
  // ---- the place page, and Close by ----
  await p.evaluate(()=>{ location.hash='#bannerman'; }); await p.waitForFunction(()=>{ const h=document.querySelector('#v-detail h2'); return h&&/Bannerman/.test(h.textContent); },null,{timeout:6000}).catch(()=>{}); await p.waitForTimeout(700);
  const pg=await p.evaluate(()=>{ const m=document.querySelector('#v-detail .dmeta'), chip=m&&m.querySelector('.chip'), tag=m&&m.querySelector('.stag'); const near=[...document.querySelectorAll('#d-near li')].filter(x=>x.offsetParent!==null);
    return {chip:!!(chip&&chip.querySelector('.gdot svg'))&&!chip.querySelector('.dot'),chipSolid:!!chip&&!chip.querySelector('.gdot svg svg'),tag:!!(tag&&tag.querySelector('.gdot svg')),tagHalf:!!(tag&&tag.querySelector('.gdot svg svg')),near:near.length,nearIcons:near.filter(li=>li.querySelector('.gdot svg')).length}; });
  ok('place page: the badge of its kind carries the icon, solid; the badge of what is left carries it as the pin is (a ruin: half filled)',pg.chip&&pg.chipSolid&&pg.tag&&pg.tagHalf,JSON.stringify(pg));
  ok('place page: each place under "Close by" has its icon in front',pg.near>=1&&pg.nearIcons===pg.near,pg.nearIcons+' of '+pg.near);
  // ---- a place of the reader's own ----
  await p.evaluate(()=>{ location.hash=''; }); await p.evaluate(()=>window.__atlasNM.addMine({id:'my-mark-test',name:'Aaaa my own spot',name2:'',town:'Nowhere',years:'',reg:'',st:'standing',cat:'house',lat:42.6,lon:-73.8,prec:'exact',acc:'view',eff:'drive',conf:'lead',tags:[],mine:true,story:'',look:'',hook:'',accn:'',links:[]})); await p.waitForTimeout(600);
  // Before a word is typed the places' write-ups are fetched (window.__atlasNM.all()): they come in behind a search since January 2027, and the
  // list and the map grow as they do, so a count read while they were still coming did not match what was drawn a moment later.
  await p.evaluate(()=>document.querySelector('#tab-list').click()); await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q','Aaaa my own'); await p.waitForTimeout(700);
  const own=await p.evaluate(()=>{ const r=document.querySelector('#list li button[data-id="my-mark-test"]'); return r?{dia:!!r.querySelector('.dot.mine'),icon:!!r.querySelector('.gdot')}:null; });
  ok('a place of your own stays a diamond',!!own&&own.dia&&!own.icon,JSON.stringify(own));
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q',''); await p.waitForTimeout(500);
  // ---- the old look ----
  await p.evaluate(()=>window.__atlasNM.setPref('pinLook','star')); await p.waitForTimeout(700); R=await rows();
  ok('with "Stars and dots" chosen in Settings, the list has its star, circle and ring back',R.length>=100&&R.every(x=>!x.icon&&/\bdot\b/.test(x.old))&&R.filter(x=>x.st==='standing'&&!x.mine).every(x=>/star/.test(x.old)),JSON.stringify(R.find(x=>x.icon)||R[0]));
  await p.evaluate(()=>window.__atlasNM.setPref('pinLook','icon')); await p.waitForTimeout(700); R=await rows();
  ok('and the icons come back with the icons',R.filter(x=>!x.mine).every(x=>x.icon)&&R.length>=100,JSON.stringify(R.find(x=>!x.mine&&!x.icon)||''));
  ok('no script errors',errs.length===0,errs.join(' | '));
  console.log(fails.length?fails.length+' FAILED':'list mark test passed'); await b.close(); process.exit(fails.length?1:0);
})();
