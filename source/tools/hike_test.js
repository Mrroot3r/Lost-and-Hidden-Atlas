// Effort seen at a glance, and nothing new to search with (the owner, December 20, 2026: hikes with ruins are what he likes best,
// "Overlook Mountain was one of my favorite explores", but "I just don't see myself ever really using that function to search for places
// ... I'm going to click on a place I see that's interesting and within the area and go there", and he asked for "a quick way to see
// the effort, but not like have it be like a way to search").
//   - a small peak on the pin of a place that is a hike (pinIcon(), and pinDraw() for the picture shown during a pinch); not when zoomed far out
//   - "Hike: ..." in the line under the place's name (hikeWords()): the trail's length and climb when the managing agency's page gave them
//     (the trail facts, tools/factrule.py, shipped as tr=[name, length, way, climb]); otherwise how far the pin is from the parking
//     point, and it says that is a straight line
//   - Getting there: the Effort row says the same with the trail's name, and "Also from this parking spot" lists the other places that
//     share the parking point (sameTh()), so several ruins on one trail are found from any one of them. No new field: th= is enough.
//   - a hike says so in its row of the list, and the Guide's legend shows the mark
//   node tools/hike_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing pinIcon(), pinDraw(), subBits(), hikeWords(), effortWords(), sameTh() or the Getting there block of renderDetail().
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+String(extra).slice(0,220)+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const errs=[];
  const c=await b.newContext({viewport:{width:412,height:915},hasTouch:true,isMobile:true}), p=await c.newPage(); p.on('pageerror',e=>errs.push(e.message));
  await p.goto(url); await p.waitForFunction(()=>window.__atlasMap&&window.__atlasGo&&window.__atlasNM); await p.waitForTimeout(900);
  const go=async id=>{ await p.evaluate(id=>{ location.hash='#'+id; },id); await p.waitForFunction(id=>{ const h=document.querySelector('#v-detail h2'); return h&&!document.querySelector('#v-detail').hidden&&location.hash==='#'+id; },id,{timeout:6000}).catch(()=>{}); await p.waitForTimeout(600); };

  // ---- 1. the words ----
  const W=await p.evaluate(()=>{ const G=window.__atlasGo, base={id:'t-hike',name:'T',name2:'',town:'Woodstock, NY',years:'1871',st:'ruins',cat:'industry',lat:42.0800,lon:-74.0900,tags:[]}, o=x=>Object.assign({},base,x), far=[42.0710,-74.1220], near=[42.0805,-74.0900];
    return {plain:G.hike(o({eff:'hike'})), th:G.hike(o({eff:'hike',th:far})), near:G.hike(o({eff:'hike',th:near})),
      tr:G.hike(o({eff:'hike',th:far,tr:['Overlook Spur Trail (red blazes)','2.5 mi','one way','1400 ft']})), len:G.hike(o({eff:'hike',th:far,tr:['','4 km','','']})),
      name:G.hike(o({eff:'hike',th:far,tr:['Red trail','','','']})), gain:G.hike(o({eff:'hike',tr:['','','','430 m']})),
      walk:G.hike(o({eff:'walk',th:far})), drive:G.hike(o({eff:'drive'})), sub:G.sub(o({eff:'hike',th:far})), subw:G.sub(o({eff:'walk',th:far})),
      eff:G.effort(o({eff:'hike',th:far,thn:'Meads Mountain Road lot',tr:['Overlook Spur Trail (red blazes)','2.5 mi','one way','1400 ft']})), eff0:G.effort(o({eff:'hike',th:far,thn:'Meads Mountain Road lot'})),
      effw:G.effort(o({eff:'walk',th:near})), effd:G.effort(o({eff:'drive'}))}; });
  ok('a hike with nothing more on record says only that',W.plain==='Hike',W.plain);
  ok('with a parking point it says how far the pin is from it, and that this is a straight line',/^Hike: about 1\.[6-9] mi from parking in a straight line$/.test(W.th),W.th);
  ok('a short one is given in feet',/^Hike: about \d+ ft from parking in a straight line$/.test(W.near),W.near);
  ok('with the trail on record: its length, which way, and the climb',W.tr==='Hike: 2.5 mi one way, 1,400 ft climb',W.tr);
  ok('a length alone is given as the page gave it',W.len==='Hike: 4 km',W.len);
  ok('a trail name alone does not take the place of the distance',/^Hike: about 1\.[6-9] mi from parking/.test(W.name),W.name);
  ok('a climb alone is said',W.gain==='Hike: 430 m climb',W.gain);
  ok('a short walk and a drive-up say nothing in that line',W.walk===''&&W.drive===''&&W.subw.indexOf('Hike')<0,[W.walk,W.drive,W.subw]);
  ok('it stands in the line under the name, after the years',W.sub.indexOf('1871 \u00b7 Hike: about ')>0,W.sub);
  ok('Getting there: the trailhead, the trail facts and the trail\'s name',W.eff==='Hike from Meads Mountain Road lot \u00b7 2.5 mi one way \u00b7 1,400 ft climb \u00b7 Overlook Spur Trail (red blazes)',W.eff);
  ok('Getting there, with no trail on record: the straight line from parking',/^Hike from Meads Mountain Road lot \u00b7 about 1\.[6-9] mi from parking in a straight line$/.test(W.eff0),W.eff0);
  ok('a short walk says how far too, and a drive-up stays as it was',/^Short walk from the trailhead \u00b7 about \d+ ft from parking in a straight line$/.test(W.effw)&&W.effd==='Drive-up',[W.effw,W.effd]);
  await p.evaluate(()=>window.__atlasSet('units','km'));
  const K=await p.evaluate(()=>{ const G=window.__atlasGo, o=x=>Object.assign({id:'t-hike',name:'T',town:'',years:'',st:'ruins',cat:'industry',lat:42.0800,lon:-74.0900,tags:[],eff:'hike'},x); return [G.hike(o({th:[42.0710,-74.1220]})),G.hike(o({th:[42.0805,-74.0900]}))]; });
  ok('a reader who chose kilometres gets kilometres and metres',/about 2\.[6-9] km from parking/.test(K[0])&&/about \d+ m from parking/.test(K[1]),K);
  await p.evaluate(()=>window.__atlasSet('units','mi'));

  // ---- 2. the pin ----
  const IDS=await p.evaluate(()=>{ const S=window.__atlasNM.sites().filter(s=>!s.mine&&s.cat!=='lead'&&s.cat!=='lidar'&&s.name), far=(a,b)=>Math.abs(a[0]-b[0])<0.0006&&Math.abs(a[1]-b[1])<0.0008;
    const hk=S.find(s=>s.eff==='hike'&&s.th&&!s.tr), no=S.find(s=>s.eff==='drive'&&s.st==='standing'), T=S.filter(s=>s.th); let pair=null;
    for(let i=0;i<T.length&&!pair;i++) for(let j=i+1;j<T.length;j++) if(far(T[i].th,T[j].th)){ pair=[T[i].id,T[j].id,T[j].name]; break; }
    return {hk:hk&&hk.id,hkName:hk&&hk.name,no:no&&no.id,pair:pair,hikes:S.filter(s=>s.eff==='hike').length}; });
  ok('the data has hikes, a drive-up place and two places that share a parking point to test with',!!IDS.hk&&!!IDS.no&&!!IDS.pair&&IDS.hikes>50,JSON.stringify(IDS).slice(0,200));
  await go(IDS.hk); await p.evaluate(()=>window.__atlasMap.setZoom(15,{animate:false})); await p.waitForTimeout(700);
  const pin=()=>p.evaluate(()=>{ const s=document.querySelector('.leaflet-marker-pane .pin.sel'); if(!s) return 'no chosen pin'; const w=s.closest('.pinwrap'), m=w&&w.querySelector('.hk'); if(!m) return 'none'; const r=m.getBoundingClientRect(), q=w.getBoundingClientRect(); return 'mark '+Math.round(r.width)+'x'+Math.round(r.height)+' at '+Math.round(r.left-q.left)+','+Math.round(r.top-q.top)+' '+getComputedStyle(m).display; });
  const m1=await pin(); ok('the pin of a hike carries a small peak at its upper right',/^mark (8|9|10|11|12)x(8|9|10|11) at 1[0-9],-?[0-6] (?!none)/.test(m1),m1);
  await p.evaluate(()=>window.__atlasMap.getContainer().classList.add('zfar')); const m2=await pin(); await p.evaluate(()=>window.__atlasMap.getContainer().classList.remove('zfar'));
  ok('zoomed far out the mark is not drawn: the pins are small there',/ none$/.test(m2),m2);
  const sub=await p.evaluate(()=>(document.querySelector('#v-detail .sub2 .subw')||{}).textContent||''); ok('its page says so in the line under the name',/Hike: about [\d.]+ (mi|ft) from parking in a straight line/.test(sub),sub);
  await go(IDS.no); await p.waitForTimeout(300); const m3=await pin(); ok('a drive-up place has no such mark, and no such words',m3==='none'&&!/Hike/.test(await p.evaluate(()=>(document.querySelector('#v-detail .sub2 .subw')||{}).textContent||'')),m3);
  // the picture that stands in for the pins during a pinch draws the mark too (pinDraw): count dark green pixels where the mark sits, with and without
  const px=await p.evaluate(id=>{ const G=window.__atlasGo, s=window.__atlasNM.sites().find(x=>x.id===id), cv=document.createElement('canvas'); cv.width=cv.height=48; const g=cv.getContext('2d');
    const count=o=>{ g.clearRect(0,0,48,48); G.pinDraw(g,o,24,24,false,'#fff','#2563eb'); const d=g.getImageData(28,10,14,12).data; let n=0; for(let i=0;i<d.length;i+=4) if(d[i+3]>200&&d[i+1]>d[i]+25&&d[i+1]>d[i+2]+15) n++; return n; };
    const far=o=>{ g.clearRect(0,0,48,48); G.pinDraw(g,o,24,24,true,'#fff','#2563eb'); const d=g.getImageData(28,10,14,12).data; let n=0; for(let i=0;i<d.length;i+=4) if(d[i+3]>200&&d[i+1]>d[i]+25&&d[i+1]>d[i+2]+15) n++; return n; };
    const a=Object.assign({},s,{cat:'worship',eff:'hike'}), bb=Object.assign({},s,{cat:'worship',eff:'drive'}); return [count(a),count(bb),far(a)]; },IDS.hk);
  ok('the pinch picture draws the peak on a hike, not on another place, and not when far out',px[0]>12&&px[1]<4&&px[2]<4,px);

  // ---- 3. Getting there: trail facts, and the other places from the same parking spot ----
  await p.evaluate(id=>{ const s=window.__atlasNM.sites().find(x=>x.id===id); s.tr=['Zzyzx Spur Trail (red blazes)','2.5 mi','one way','1400 ft']; },IDS.hk);
  await go(IDS.no); await go(IDS.hk);
  const sub2=await p.evaluate(()=>(document.querySelector('#v-detail .sub2 .subw')||{}).textContent||''); ok('with trail facts the line under the name gives the trail\'s length and climb',/Hike: 2\.5 mi one way, 1,400 ft climb/.test(sub2),sub2);
  const tab=async()=>{ await p.evaluate(()=>{ const t=[...document.querySelectorAll('#v-detail button')].find(x=>x.textContent.trim()==='Getting there'); if(t&&!document.getElementById('d-there')) t.click(); }); await p.waitForTimeout(400); };
  await tab(); const ef=await p.evaluate(()=>{ const d=document.getElementById('d-there'); if(!d) return 'no Getting there'; const dt=[...d.querySelectorAll('dt')].find(x=>x.textContent==='Effort'); return dt?dt.nextElementSibling.textContent:'no Effort row'; });
  ok('Getting there names the trail',/^Hike from .+ \u00b7 2\.5 mi one way \u00b7 1,400 ft climb \u00b7 Zzyzx Spur Trail \(red blazes\)$/.test(ef),ef);
  await go(IDS.pair[0]); await tab();
  const sm=await p.evaluate(()=>{ const n=document.getElementById('d-sameth'); return n?{text:n.textContent,btn:[...n.querySelectorAll('button')].map(x=>x.textContent)}:null; });
  ok('a place that shares its parking point with another lists it: "Also from this parking spot"',!!sm&&/^Also from this parking spot: /.test(sm.text)&&sm.btn.indexOf(IDS.pair[2])>=0,JSON.stringify(sm).slice(0,200));
  await p.evaluate(nm=>{ const n=document.getElementById('d-sameth'), x=n&&[...n.querySelectorAll('button')].find(y=>y.textContent===nm); if(x) x.click(); },IDS.pair[2]); await p.waitForTimeout(700);
  ok('a tap on the name opens that place',await p.evaluate(id=>location.hash==='#'+id,IDS.pair[1]),await p.evaluate(()=>location.hash));
  await go(IDS.no); await tab(); ok('a place that shares its parking with nothing has no such line',await p.evaluate(()=>!!document.getElementById('d-there')&&!document.getElementById('d-sameth')));
  ok('the page is still no wider than the phone',await p.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1));

  // ---- 4. the list and the legend ----
  const row=await p.evaluate(id=>{ const G=window.__atlasGo, s=window.__atlasNM.sites().find(x=>x.id===id); return [G.rowBits(s),G.rowBits(Object.assign({},s,{eff:'drive'})),G.rowBits(Object.assign({},s,{tr:null}))]; },IDS.hk);
  ok('a hike says so in its row of the list, with the trail\'s length when it is on record',/ \u00b7 Hike 2\.5 mi$/.test(row[0])&&!/Hike/.test(row[1])&&/ \u00b7 Hike$/.test(row[2]),row);
  await p.evaluate(()=>{ const t=[...document.querySelectorAll('nav button, .tabs button, [role=tab], button')].find(x=>x.textContent.trim()==='Guide'); if(t) t.click(); }); await p.waitForTimeout(700);
  const lg=await p.evaluate(()=>{ const l=document.querySelector('.guide-legend'); if(!l) return 'no legend'; const m=l.querySelector('.hk'); return m?m.parentElement.textContent:'no mark in the legend'; });
  ok('the legend explains the mark',/Peak: a hike/.test(lg),lg);
  ok('no script errors',errs.length===0,errs.slice(0,2).join(' | '));
  await b.close(); console.log(fails.length?fails.length+' FAILED':'hike test passed'); process.exit(fails.length?1:0);
})();
