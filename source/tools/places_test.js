// The Places tab's header: one row (search, Filters, Add), the filter panel, and the single drive time on a place.
//   node tools/places_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing the Places header in app.body.html, buildFilters(), the chips' styles, or the drive time and the Hours line in renderDetail().
// What it holds the app to: the list starts high on a phone; a filter that is switched on looks different from one that is
// off, in dark and light; the Filters button shows how many are on; the start place is chosen under the gear only.
// And the first visit: the map opens on the whole country, nothing is measured from a city the reader never chose, and a card
// asks where they start from (their location, a place they choose, or not now).
const { chromium } = require('playwright');
(async()=>{
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+extra+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch(); const url=process.argv[2]||'http://localhost:8766/index.html';
  /* Pins as one picture is how the app comes since December 22, 2026, and tools/dots_test.js is the test of that picture (what is painted, the icons, taps,
     and the bubbles' reckoning with the starting values the app comes with). This test looks at pins and numbered discs as elements: the old way, still
     there behind the switch in Settings. So every page here is put the old way as it opens. */
  { const nc=b.newContext.bind(b); b.newContext=async o=>{ const c=await nc(o), np=c.newPage.bind(c); c.newPage=async()=>{ const p=await np();
      for(const k of ['goto','reload']){ const f=p[k].bind(p); p[k]=async(...a)=>{ const r=await f(...a); try{ await p.waitForFunction(()=>window.__atlasNM&&window.__atlasNM.setPref&&window.__atlasMap,null,{timeout:30000}); await p.evaluate(()=>window.__atlasNM.setPref('dots',false)); }catch(e){} return r; }; }
      return p; }; return c; }; }
  for(const [name,vp,dpr,mobile,scheme] of [['phone, dark',{width:390,height:844},2,true,'dark'],['desktop, dark',{width:1400,height:900},1,false,'dark'],['desktop, light',{width:1400,height:900},1,false,'light']]){
    const c=await b.newContext({viewport:vp,deviceScaleFactor:dpr,isMobile:mobile,hasTouch:mobile,colorScheme:scheme}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await c.route(u=>!/^http:\/\/localhost/.test(u.href),r=>r.fulfill({status:204,body:''}));
    await p.addInitScript(()=>{ try{ if(!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1}})); }catch(e){} });      // a reader with a start place; the first visit is tested further down
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(700);
    const vis=sel=>p.evaluate(sel=>{ const n=document.querySelector(sel); return !!n&&n.offsetParent!==null; },sel);
    const total=await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0]);
    if(mobile){ const g=await p.evaluate(()=>{ const t=document.querySelector('.tabs').getBoundingClientRect(), l=document.querySelector('#list li').getBoundingClientRect(); return Math.round(l.top-t.bottom); });
      ok(name+': the first place starts within 130 points of the tabs',g>0&&g<=130,g); }
    ok(name+': search, Filters and Add share one row',await p.evaluate(()=>{ const r=['#q','#filt-btn','#add-place'].map(s=>document.querySelector(s).getBoundingClientRect()); return Math.abs(r[0].top-r[1].top)<8&&Math.abs(r[1].top-r[2].top)<4&&r[0].right<=r[1].left+1&&r[1].right<=r[2].left+1&&r[2].right<=innerWidth; }));
    { const h=await p.evaluate(()=>{ const cs=q=>getComputedStyle(document.querySelector(q)), acc=getComputedStyle(document.documentElement).getPropertyValue('--accent').trim(), probe=document.createElement('i'); probe.style.color=acc; document.body.append(probe); const A=getComputedStyle(probe).color; probe.remove();
        const y=document.querySelector('#yrs-btn'), yr=y.getBoundingClientRect(), row=y.closest('.count').getBoundingClientRect(), c=document.querySelector('#count'), so=document.querySelector('#sort');
        return {filt:cs('#filt-btn').backgroundColor===A,addB:cs('#add-place').borderTopColor===A,addC:cs('#add-place').color===A,addBg:cs('#add-place').backgroundColor!==A,
          yTag:y.tagName,yBtn:y.classList.contains('btn'),yDeco:cs('#yrs-btn').textDecorationLine,yH:Math.round(yr.height),yShare:+(yr.width/row.width).toFixed(2),yText:y.textContent.replace(/\s+/g,' ').trim(),yIcon:!!y.querySelector('svg'),
          count:!!c&&c.offsetParent!==null,sort:!!so&&so.offsetParent!==null,rowH:Math.round(row.height)}; });
      ok(name+': Filters is a filled button in the scheme\'s accent colour, and + Add is outlined in it',h.filt&&h.addB&&h.addC&&h.addBg,JSON.stringify([h.filt,h.addB,h.addC,h.addBg]));
      ok(name+': Years is a real button, not a link: a bar-chart mark, the word and the span of years, across the row',h.yTag==='BUTTON'&&h.yBtn&&h.yDeco==='none'&&h.yIcon&&h.yH>=32&&h.yShare>=0.9&&/^Years ?\d{3,4} to \d{4}$/.test(h.yText),JSON.stringify([h.yText,h.yH,h.yShare,h.yDeco]));
      ok(name+': with no filter on there is no count and no Sort box above the list',!h.count&&!h.sort&&h.rowH<=48,JSON.stringify([h.count,h.sort,h.rowH])); }
    ok(name+': no start-city box and no shortcut chips above the list',!(await vis('#home'))&&!(await vis('#presets')));
    ok(name+': the filter panel is shut to begin with',!(await vis('#fbody')));
    await p.click('#filt-btn'); ok(name+': Filters opens the panel',await vis('#fbody')&&await p.evaluate(()=>document.querySelector('#filt-btn').getAttribute('aria-expanded')==='true'));
    ok(name+': the shortcuts are inside it',await vis('#presets')&&await p.evaluate(()=>document.querySelectorAll('#presets .chip').length>=4));
    ok(name+': Sort is the first thing in the panel',await p.evaluate(()=>{ const so=document.querySelector('#sort'), fb=document.querySelector('#fbody'); return so.offsetParent!==null&&fb.contains(so)&&so.getBoundingClientRect().top-fb.getBoundingClientRect().top<50&&[...so.options].map(o=>o.value).join()==='time,stars,name,reg,left,bt'&&so.options[1].textContent==='Most stars'&&so.options[4].textContent==='Most to see'&&so.options[5].textContent==='Build time, shortest'; }));      /* 'Most stars' came on December 25, 2026 (tools/stars_test.js) */
    if(mobile){ const fh=await p.evaluate(()=>document.querySelector('#fbody').scrollHeight); ok(name+': the whole panel is about two screens of the list, not four (it was 1,489 points)',fh<=850,fh); }
    if(mobile){ const kr=await p.evaluate(()=>new Set([...document.querySelectorAll('#fg-cat .chip')].map(b=>Math.round(b.getBoundingClientRect().top))).size); ok(name+': the eighteen kinds take six rows at most (seven with "Mills & industry" and "Estates & institutions")',kr<=6,kr+' rows'); }
    const look=sel=>p.evaluate(sel=>{ const n=document.querySelector(sel), s=getComputedStyle(n); return s.backgroundColor+'|'+s.color+'|'+s.fontWeight; },sel);
    const chip='#fbody #fg-cat .chip', off=await look(chip); await p.click(chip); await p.waitForTimeout(250); const on=await look(chip);
    const lum=c=>{ const m=c.match(/\d+(\.\d+)?/g).map(Number).slice(0,3).map(v=>{ v/=255; return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4); }); return 0.2126*m[0]+0.7152*m[1]+0.0722*m[2]; };
    const cr=(a,b)=>{ const x=lum(a),y=lum(b); return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05); };
    ok(name+': a switched-on filter is plainly different from one that is off',cr(on.split('|')[0],off.split('|')[0])>=3,'fill contrast '+cr(on.split('|')[0],off.split('|')[0]).toFixed(1));
    ok(name+': its label still reads on the new fill',cr(on.split('|')[0],on.split('|')[1])>=4.5,'text contrast '+cr(on.split('|')[0],on.split('|')[1]).toFixed(1));
    ok(name+': it carries a tick as well as the colour',await p.evaluate(sel=>getComputedStyle(document.querySelector(sel),'::before').content.length>2,chip));
    const n1=await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0]);
    ok(name+': the list is filtered and the button counts the filter',n1>0&&n1<total&&await p.evaluate(()=>document.querySelector('#fcount').textContent==='1'&&document.querySelector('#filt-btn').classList.contains('on')),n1+' of '+total);
    ok(name+': with a filter on, the row says how many match, with Clear beside it and Years still a button',await p.evaluate(n=>{ const c=document.querySelector('#count'); return c.textContent===n+' match'&&!c.hidden; },n1));
    ok(name+': "Show N of M places" names the same number, and the number of places there are',await p.evaluate(a=>{ const m=/^Show ([\d,.\s]+) of ([\d,.\s]+) places$/.exec(document.querySelector('#f-done').textContent); return !!m&&+m[1].replace(/\D/g,'')===a[0]&&+m[2].replace(/\D/g,'')===a[1]; },[n1,total]),await p.evaluate(()=>document.querySelector('#f-done').textContent));
    await p.click('#f-done'); await p.waitForTimeout(200);
    ok(name+': it shuts the panel; the filter stays on and the button still says so',!(await vis('#fbody'))&&await p.evaluate(()=>document.querySelector('#filt-btn').classList.contains('on')));
    // After typing in the search box the test lets go of it, as a reader puts the keyboard away: on a phone the list has the whole screen while the box has the keyboard (searchStart in app.js), and the map cannot be touched.
    await p.fill('#q','mill'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(400); ok(name+': typing in the search box narrows the list and is not counted as a filter',await p.evaluate(n=>+document.querySelector('#count').textContent.split(' ')[0]<n&&document.querySelector('#fcount').textContent==='1',n1));
    await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(400); await p.click('#filt-btn'); await p.click('#fbody .fdone .btn.sm'); await p.waitForTimeout(250);
    ok(name+': "Clear all filters" brings every place back',await p.evaluate(n=>+document.querySelector('#count').textContent.split(' ')[0]===n&&document.querySelector('#fcount').textContent===''&&!document.querySelector('#filt-btn').classList.contains('on'),total));
    await p.click('#filt-btn'); await p.click('#list li button'); await p.waitForTimeout(400);
    ok(name+': a place shows one drive time, from the start place, on the line under its name',await p.evaluate(()=>document.querySelectorAll('#v-detail .sub2 #d-time').length===1&&/from /.test(document.querySelector('#v-detail #d-time').textContent)&&!document.querySelector('#v-detail .times')));
    await p.click('#d-more'); await p.waitForTimeout(200); await p.evaluate(()=>{ [...document.querySelectorAll('#d-menu button')].find(x=>x.textContent.trim()==='Change start place').click(); }); await p.waitForTimeout(350);
    ok(name+': "Change start place", under the page\'s "..." button, opens Settings at the start place',await vis('#set-home'));
    await p.selectOption('#set-home','bost'); await p.waitForTimeout(400);
    ok(name+': choosing a start city there changes the drive time',await p.evaluate(()=>/from Boston/.test(document.querySelector('#v-detail #d-time').textContent)));
    // standing places are stars on the map and in the list; the layer bar ends in an arrow, not a cut-off button
    { const r=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent).sites, by={}; D.forEach(x=>{ by[x.id]=x; });
        const pins=[...document.querySelectorAll('.leaflet-marker-pane .pin')], st=pins.filter(n=>n.classList.contains('sq')), bad=st.filter(n=>n.tagName.toLowerCase()!=='svg').length;
        const rows=[...document.querySelectorAll('#list li button[data-id]')].slice(0,40), wrong=rows.filter(b=>(by[b.dataset.id]||{}).st==='standing'&&!b.querySelector('.dot.star')).length;
        const mo=document.querySelector('#lbar .lmore'), sc=document.querySelector('#lscroll');
        return {stars:st.length,bad,wrong,arrow:!!mo&&!mo.hidden,more:sc.scrollWidth>sc.clientWidth+4}; });
      ok(name+': standing places are stars on the map and in the list',r.bad===0&&r.wrong===0,r.stars+' stars on the map');
      if(r.more) ok(name+': the layer bar shows an arrow where more layers are off the edge',r.arrow);
      if(r.more){ await p.evaluate(()=>{ const sc=document.querySelector('#lscroll'); sc.scrollLeft=sc.scrollWidth; }); await p.waitForTimeout(250);
        ok(name+': and the arrow goes once the bar is scrolled to its end',await p.evaluate(()=>document.querySelector('#lbar .lmore').hidden));
        await p.evaluate(()=>{ document.querySelector('#lscroll').scrollLeft=0; }); } }
    // the arrow is worked out again when the window changes size (a phone turned on its side, a desktop window dragged wider)
    { const vp=p.viewportSize(); await p.evaluate(()=>{ document.querySelector('#lscroll').scrollLeft=0; }); await p.setViewportSize({width:1500,height:800}); await p.waitForTimeout(500);
      const w=await p.evaluate(()=>{ const mo=document.querySelector('#lbar .lmore'), sc=document.querySelector('#lscroll'); return {hidden:mo.hidden,more:sc.scrollWidth>sc.clientWidth+4}; });
      ok(name+': widened until every layer fits, the arrow goes',w.more||w.hidden,JSON.stringify(w));
      await p.setViewportSize(vp); await p.waitForTimeout(500);
      const n=await p.evaluate(()=>{ const mo=document.querySelector('#lbar .lmore'), sc=document.querySelector('#lscroll'); return {hidden:mo.hidden,more:sc.scrollWidth>sc.clientWidth+4}; });
      ok(name+': narrowed again, it is back',!n.more||!n.hidden,JSON.stringify(n)); }
    // the year range (the owner, November 24, 2026: "search a specific date year-wise or date range"): from and to, or a quick pick
    { await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
      const setF=(sel,v,ev)=>p.evaluate(a=>{ const n=document.querySelector(a[0]); n.value=a[1]; n.dispatchEvent(new Event(a[2],{bubbles:true})); },[sel,v,ev]);      /* as the earlier checks here do: the panel may be scrolled out of sight */
      const yrs=()=>p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent), by={}; D.sites.forEach(x=>{ by[x.id]=x; });
        const yr=x=>{ const t=String(x.years), c=/(\d\d)(st|nd|rd|th) century/i.exec(t); return Math.min(...(t.match(/(1[5-9]\d\d|20[0-2]\d)(?!\d)/g)||['9999']).map(Number),c?(+c[1]-1)*100:9999)-(/^\s*before\b/i.test(t)?1:0); };      /* "18th century" is 1700, and "before 1800" is 1799 at the latest, as yearOf() reads them */
        const v=window.__atlasNM.visible().filter(x=>by[x.id]).map(x=>yr(by[x.id])); return {n:v.length,lo:Math.min(...v),hi:Math.max(...v),count:+document.querySelector('#count').textContent.split(' ')[0],btn:document.querySelector('#filt-btn').textContent.trim()}; });
      await setF('#f-y0','1900','input'); await setF('#f-y1','1915','input'); await p.waitForTimeout(500); let r=await yrs();
      ok(name+': year range 1900 to 1915 lists places that date from those years and no others, and counts as one filter',r.n>20&&r.lo>=1900&&r.hi<=1915&&r.count===r.n&&/1$/.test(r.btn),JSON.stringify(r));
      await setF('#f-y0','1904','input'); await setF('#f-y1','1904','input'); await p.waitForTimeout(500); r=await yrs();
      ok(name+': the same year twice is that one year',r.n>0&&r.lo===1904&&r.hi===1904,JSON.stringify(r));
      await setF('#f-y0','','input'); await p.waitForTimeout(400); r=await yrs();
      ok(name+': "to" alone is everything up to that year',r.n>100&&r.hi<=1904&&r.lo<1800,JSON.stringify(r));
      await setF('#f-age','0-1799','change'); await p.waitForTimeout(400); r=await yrs(); const boxes=await p.evaluate(()=>[document.querySelector('#f-y0').value,document.querySelector('#f-y1').value].join('|'));
      ok(name+': a quick pick fills the two boxes ("Before 1800")',r.n>20&&r.hi<1800&&boxes==='|1799',boxes+' '+JSON.stringify(r));
      await setF('#f-age','','change'); await p.waitForTimeout(300); }
    // the Red brick shortcut: only places marked yes or some, and the place page says so
    { const want=await p.evaluate(()=>JSON.parse(document.getElementById('d-sites').textContent).sites.filter(x=>x.bk==='y'||x.bk==='s').length);
      await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
      await p.evaluate(()=>{ [...document.querySelectorAll('#presets .chip')].find(b=>b.textContent==='Red brick').click(); }); await p.waitForTimeout(300);
      const got=await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0]);
      ok(name+': the Red brick shortcut lists the places marked as having it, and only those',want>20&&got===want,got+' listed, '+want+' marked');
      await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&f.open) document.querySelector('#filt-btn').click(); document.querySelector('#list li button').click(); }); await p.waitForTimeout(500);
      const sub=await p.evaluate(()=>(document.querySelector('#v-detail .sub2')||{}).textContent||'');
      ok(name+': a place page says Red brick or Some red brick',/red brick/i.test(sub),sub.slice(0,80)); }
    ok(name+': no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- places that began as a reader's tip: a filter, a badge with the day, a word in the list, and no name anywhere
  { const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.addInitScript(()=>{ localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1}})); });
    await p.goto(url); await p.waitForFunction(()=>window.__atlasNM); await p.waitForTimeout(400);
    const tips=await p.evaluate(()=>JSON.parse(document.getElementById('d-sites').textContent).sites.filter(x=>x.tip).map(x=>[x.id,x.tip]));
    ok('some places carry the day a reader sent them in',tips.length>=2&&tips.every(t=>/^20\d\d-\d\d-\d\d$/.test(t[1])),tips.length+' places');
    await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
    await p.evaluate(()=>{ [...document.querySelectorAll('#filters .chip')].find(x=>x.textContent.trim()==='From readers').click(); }); await p.waitForTimeout(350);
    const r=await p.evaluate(()=>({n:+document.querySelector('#count').textContent.split(' ')[0],vis:window.__atlasNM.visible().map(s=>s.id).sort().join(),fc:(document.querySelector('#fcount')||{}).textContent||''}));
    ok('"From readers" in Filters lists those places and no others, and counts as one filter',r.n===tips.length&&r.vis===tips.map(t=>t[0]).sort().join()&&/1/.test(r.fc),r.n+' listed; filters on: '+r.fc);
    await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
    ok('the list says "from a reader" on each',await p.evaluate(()=>[...document.querySelectorAll('#list li button[data-id]')].every(x=>/from a reader/.test(x.textContent))));
    await p.evaluate(id=>{ location.hash='#'+id; },tips[0][0]); await p.waitForTimeout(600);
    const bd=await p.evaluate(()=>{ const t=document.querySelector('#v-detail .tag.tipd'); return t?{text:t.textContent,title:t.getAttribute('title')}:null; });
    ok('its page carries the badge "Sent in by a reader", with the day in words',!!bd&&bd.text==='Sent in by a reader'&&/ on [A-Z][a-z]+ \d{1,2}, 20\d\d\./.test(bd.title),bd&&bd.title.slice(0,70));
    const other=await p.evaluate(()=>{ const s=window.__atlasNM.sites().find(x=>!x.tip&&!x.mine); location.hash='#'+s.id; return s.id; }); await p.waitForTimeout(600);
    ok('a place a session found has no such badge',await p.evaluate(()=>!document.querySelector('#v-detail .tag.tipd')),other);
    ok('reader tips: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- Favourites: the reader's own short list. A favourite is marked on its page, wears a ring on the map, is listed by one
  //      filter, is kept when the page is opened again, and is never folded into a grey group disc however far out the map is.
  { const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await c.route(u=>!/^http:\/\/localhost/.test(u.href),r=>r.fulfill({status:204,body:''}));
    await p.addInitScript(()=>{ try{ if(!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1},set:{heat:false}})); }catch(e){} });      // heat off: these checks are of a favourite beside the numbered discs
    await p.goto(url); await p.waitForFunction(()=>window.__atlasNM); await p.waitForTimeout(500);
    // two places in the thick of Albany, where pins are grouped when the map is zoomed out
    const two=await p.evaluate(()=>window.__atlasNM.sites().filter(s=>!s.mine&&s.st==='standing'&&Math.abs(s.lat-42.652)<0.012&&Math.abs(s.lon+73.755)<0.012).slice(0,2).map(s=>({id:s.id,lat:s.lat,lon:s.lon})));
    ok('two places in downtown Albany to try',two.length===2,two.map(x=>x.id).join());
    const seen=async()=>{ await p.waitForTimeout(700); return p.evaluate(ids=>{ const NM=window.__atlasNM, m=window.__atlasMap, on=[]; m.eachLayer(l=>{ if(l.getLatLng&&l.options&&l.options.icon&&l._icon){ const n=l._icon.querySelector('.pin'); if(n) on.push({fav:n.classList.contains('fav'),la:l.getLatLng().lat,lo:l.getLatLng().lng}); } });
        const hit=x=>on.find(o=>Math.abs(o.la-x.lat)<1e-5&&Math.abs(o.lo-x.lon)<1e-5); return {a:hit(ids[0])||null,b:hit(ids[1])||null,discs:document.querySelectorAll('.clus').length,favs:on.filter(o=>o.fav).length,zoom:m.getZoom()}; },two); };
    await p.evaluate(x=>window.__atlasMap.setView([x.lat,x.lon],9,{animate:false}),two[0]); let v=await seen();
    ok('zoomed out, neither has a pin of its own: both are inside a group disc',!v.a&&!v.b&&v.discs>0,JSON.stringify(v));
    await p.evaluate(id=>{ location.hash='#'+id; },two[0].id); await p.waitForTimeout(600);
    const btn=()=>p.evaluate(()=>{ const n=document.querySelector('#d-fav'); return n?{t:n.textContent,p:n.getAttribute('aria-pressed'),l:n.getAttribute('aria-label'),row:(()=>{ const h=document.querySelector('#v-detail .dhead h2').getBoundingClientRect(), r=n.getBoundingClientRect(); return Math.abs(r.top-h.top)<8&&r.left>=h.right-1; })(),fits:n.getBoundingClientRect().right<=innerWidth&&!document.querySelector('#v-detail .dtop')}:null; });
    let bt=await btn(); ok('a place page has a favourite button at the right of its name, empty heart, with no row of buttons above',!!bt&&bt.t==='♡'&&bt.p==='false'&&bt.l==='Add to my favourites'&&bt.row&&bt.fits,JSON.stringify(bt));
    await p.click('#d-fav'); await p.waitForTimeout(500); bt=await btn();
    ok('tapped, it is a full heart and says how to undo it',!!bt&&bt.t==='♥'&&bt.p==='true'&&bt.l==='Remove from my favourites',JSON.stringify(bt));
    await p.click('#mapback'); await p.waitForTimeout(400);     // Back, which floats on the map
    // Back goes back to where the place was opened from: the Near tab or the Trip tab, not always the Places list (November 28, 2026:
    // the button used to say "All places"; now that it says "Back" it has to mean it)
    { const from=async tab=>{ await p.evaluate(tab=>document.querySelector('#tab-'+tab).click(),tab); await p.waitForTimeout(300); await p.evaluate(id=>{ location.hash='#'+id; },two[1].id); await p.waitForTimeout(700); const open=await p.evaluate(()=>!document.querySelector('#v-detail').hidden); await p.click('#mapback'); await p.waitForTimeout(400);
        return {open,views:await p.evaluate(()=>[...document.querySelectorAll('.view')].filter(v=>!v.hidden).map(v=>v.id).join()),tab:await p.evaluate(()=>document.querySelector('.tabs [aria-selected=true]').id),hash:await p.evaluate(()=>location.hash)}; };
      const n=await from('near'), t=await from('trip'), l=await from('list');
      ok('Back from a place opened on the Near tab goes back to Near, and from the Trip tab to Trip',n.open&&n.views==='v-near'&&n.tab==='tab-near'&&t.open&&t.views==='v-trip'&&t.tab==='tab-trip',JSON.stringify([n,t]));
      ok('Back from a place opened on the Places tab is the list, as before, and the place is closed',l.open&&l.views==='v-list'&&l.tab==='tab-list'&&l.hash.length<=1&&n.hash.length<=1,JSON.stringify(l)); }
    // The search box, typed on a phone: the curly apostrophe a phone keyboard puts in, a straight one, or none, and "St" with or without
    // its full stop, all find the same places (November 28, 2026: "Chancellor’s Hall" found nothing, with the hall in the write-up)
    { const find=async q=>{ await p.fill('#q',q); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(450); return p.evaluate(()=>[...document.querySelectorAll('#list li')].slice(0,40).map(l=>l.innerText.split('\n')[0])); };
      await p.evaluate(()=>window.__atlasNM.all());      // the write-ups come in when a search begins (January 2027), and the list grows as they do: have them all before comparing lists
      const a=await find("St. Peter's Church"), b=await find('St. Peter\u2019s Church'), c=await find('St Peters Church'), d=await find('Chancellor\u2019s Hall'), e=await find('U.S. Post Office'), f=await find('US Post Office'); await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(450);
      ok('search: the same places whichever apostrophe is typed, or none, and with or without the full stop',a.length>3&&JSON.stringify(a)===JSON.stringify(b)&&JSON.stringify(a)===JSON.stringify(c)&&e.length>3&&JSON.stringify(e)===JSON.stringify(f),JSON.stringify([a.length,b.length,c.length,e.length,f.length]));
      ok('search: words from a write-up are found though the reader adds an apostrophe the write-up does not have',d.indexOf('New York State Education Building')>=0,JSON.stringify(d.slice(0,3))); }
    await p.evaluate(x=>window.__atlasMap.setView([x.lat,x.lon],9,{animate:false}),two[0]); v=await seen();
    ok('zoomed out again, the favourite has its own pin, ringed; its neighbour is still in the disc',!!v.a&&v.a.fav&&!v.b&&v.discs>0&&v.favs===1,JSON.stringify(v));
    // while the numbered discs are showing, a favourite is a small mark beside a disc, never on top of its number (the owner, November 21, 2026)
    const clear=()=>p.evaluate(()=>{ const f=document.querySelector('.leaflet-marker-pane .pin.fav'); if(!f) return null; const b=f.getBoundingClientRect(), fx=b.left+b.width/2, fy=b.top+b.height/2; let gap=1e9;
      document.querySelectorAll('.clus').forEach(c=>{ const r=c.getBoundingClientRect(); gap=Math.min(gap,Math.hypot(fx-(r.left+r.width/2),fy-(r.top+r.height/2))-r.width/2); }); const top=document.elementFromPoint(fx,fy); return {far:f.classList.contains('far'),w:Math.round(b.width),gap:Math.round(gap),above:!!top&&!top.closest('.clus')}; });
    let fc=await clear(); ok('with discs on the map the favourite is a smaller mark sitting on the rim of a disc, above it, clear of the number',!!fc&&fc.far&&fc.w<=21&&fc.gap>=0&&fc.gap<=6&&fc.above,JSON.stringify(fc));
    const cov=await p.evaluate(()=>{ const D=[...document.querySelectorAll('.clus')].map(c=>c.getBoundingClientRect()); let n=0, on=0; document.querySelectorAll('.leaflet-marker-pane .pin').forEach(f=>{ const b=f.getBoundingClientRect(), x=b.left+b.width/2, y=b.top+b.height/2; n++; if(D.some(r=>Math.hypot(x-(r.left+r.width/2),y-(r.top+r.height/2))-b.width/2<7)) on++;      /* no pin's edge comes within 7 px of a disc's middle, where the number is */ }); return {pins:n,on:on}; });
    ok('no pin that stands alone covers the middle of a disc, favourite or not',cov.pins>0&&cov.on===0,JSON.stringify(cov));
    await p.evaluate(x=>window.__atlasMap.setView([x.lat,x.lon],14,{animate:false}),two[0]); await p.waitForTimeout(700); fc=await clear();
    ok('zoomed in past the discs it is full size again',!!fc&&!fc.far&&fc.w>=20,JSON.stringify(fc));
    await p.evaluate(x=>window.__atlasMap.setView([x.lat,x.lon],5,{animate:false}),two[0]); v=await seen();
    ok('and at the scale of half a continent it is still there',!!v.a&&v.a.fav,'zoom '+v.zoom);
    await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(250);
    ok('Filters has "Favourites" once, among the quick picks (it was there twice)',await p.evaluate(()=>[...document.querySelectorAll('#presets .chip')].filter(x=>x.textContent.trim()==='Favourites').length===1&&[...document.querySelectorAll('#fbody .chip')].filter(x=>/favourites/i.test(x.textContent)).length===1));
    await p.evaluate(()=>{ [...document.querySelectorAll('#fbody .fgrp .chip')].find(x=>x.textContent.trim()==='Favourites').click(); }); await p.waitForTimeout(400);
    let r=await p.evaluate(()=>({ids:window.__atlasNM.visible().map(s=>s.id).join(),fc:(document.querySelector('#fcount')||{}).textContent||'',row:(document.querySelector('#list li')||{}).textContent||''}));
    ok('it lists the favourite and nothing else, counts as one filter, and the row says so',r.ids===two[0].id&&r.fc==='1'&&/favourite/.test(r.row),r.ids+' | '+r.fc);
    await p.evaluate(()=>{ [...document.querySelectorAll('#fbody .fgrp .chip')].find(x=>x.textContent.trim()==='Favourites').click(); const f=document.querySelector('#filters'); if(f&&f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(300);
    await p.reload(); await p.waitForFunction(()=>window.__atlasNM); await p.waitForTimeout(600);
    await p.evaluate(x=>window.__atlasMap.setView([x.lat,x.lon],9,{animate:false}),two[0]); v=await seen();
    ok('the page opened again: it is still a favourite, still on the map zoomed out',!!v.a&&v.a.fav&&await p.evaluate(id=>JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).fav.join()===id,two[0].id));
    await p.evaluate(id=>{ location.hash='#'+id; },two[0].id); await p.waitForTimeout(600); await p.click('#d-fav'); await p.waitForTimeout(500); await p.click('#mapback'); await p.waitForTimeout(300);
    await p.evaluate(x=>window.__atlasMap.setView([x.lat,x.lon],9,{animate:false}),two[0]); v=await seen();
    ok('taken off the list, it goes back into the disc',(!v.a||!v.a.fav)&&v.favs===0&&await p.evaluate(()=>JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).fav.length===0),JSON.stringify(v));
    ok('favourites: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- Access "Open to visitors", and the Hours row under it (November 2026): a museum, an inn or a church that opens is not
  //      "Public land or street"; the page says the hours research read and how old they are, and links to today's.
  { const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await c.route(u=>!/^http:\/\/localhost/.test(u.href),r=>r.fulfill({status:204,body:''}));
    await p.addInitScript(()=>{ localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1}})); });
    await p.goto(url); await p.waitForFunction(()=>window.__atlasNM); await p.waitForTimeout(400);
    const S=await p.evaluate(()=>JSON.parse(document.getElementById('d-sites').textContent).sites.map(x=>({id:x.id,name:x.name,acc:x.acc,cat:x.cat,st:x.st,hrs:x.hrs||'',nw:x.new||''})));
    const open=S.filter(x=>x.acc==='open');
    ok('several hundred places are "Open to visitors"',open.length>=300,open.length);
    ok('the old landmark pins that are museums or theatres are among them',['lm-schuyler-mansion','lm-proctors','lm-olana'].every(i=>!S.find(x=>x.id===i)||S.find(x=>x.id===i).acc==='open'));
    await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
    const chips=await p.evaluate(()=>{ const g=document.querySelector('#fbody #fg-acc'); return g?[...g.querySelectorAll('.chip')].map(x=>x.textContent.trim()+'='+x.title):[]; });
    ok('Filters, Access: short words on the buttons, the full ones in their hints; visitors second, after public land',chips.map(x=>x.split('=')[0]).join('|')==='Public|Visitors|From street|Ask first|Permit|Water'&&chips[0].split('=')[1]==='Public land or street'&&chips[1].split('=')[1]==='Open to visitors, check hours',chips.join(' | '));
    await p.evaluate(()=>{ [...document.querySelectorAll('#fbody #fg-acc .chip')].find(x=>x.textContent.trim()==='Visitors').click(); }); await p.waitForTimeout(350);
    const v=await p.evaluate(()=>window.__atlasNM.visible().map(s=>s.acc));
    ok('that filter lists the open-to-visitors places and no others',v.length>=open.length-8&&v.length<=open.length&&v.every(a=>a==='open'),v.length+' of '+open.length);
    await p.evaluate(()=>{ [...document.querySelectorAll('#fbody #fg-acc .chip')].find(x=>x.textContent.trim()==='Visitors').click(); const f=document.querySelector('#filters'); if(f&&f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(250);
    const row=async id=>{ await p.evaluate(id=>{ location.hash='#'+id; },id); await p.waitForTimeout(550);
      return p.evaluate(()=>{ const kv=document.querySelector('#v-detail dl.kv'), dts=[...kv.querySelectorAll('dt')], g=t=>{ const d=dts.find(x=>x.textContent===t); return d?d.nextElementSibling:null; }, h=document.querySelector('#v-detail #d-hours'), a=h&&h.querySelector('a');
        return {acc:(g('Access')||{}).textContent,order:dts.map(x=>x.textContent).join(),badge:(document.querySelector('#v-detail .dmeta .tag.acc')||{}).textContent||'',after:!!h&&h.previousElementSibling.classList.contains('dmeta')&&h.nextElementSibling.id==='d-go',has:!!h,txt:h?((h.querySelector('span')||{}).textContent||''):'',when:h?((h.querySelector('small')||{}).textContent||''):'',link:a?a.textContent:'',href:a?a.href:'',target:a?a.target:'',fits:h?h.getBoundingClientRect().right<=innerWidth:true}; }); };
    const noh=open.find(x=>!x.hrs&&x.st==='standing'); let r=await row(noh.id);
    ok('an open-to-visitors place says so with a badge, and in full beside Access in the getting-there details',r.acc==='Open to visitors, check hours'&&r.badge==='Open to visitors',noh.id+': '+r.badge+' | '+r.acc);
    ok('Hours is its own line, straight after the badges and above Directions',r.after&&/^Access,Effort/.test(r.order),r.order);
    ok('with no hours on record it offers a look-up of today’s by the place’s name, in a new tab',r.has&&r.txt===''&&r.link==='Today’s hours in Google Maps'&&r.href.indexOf('https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(noh.name))===0&&r.target==='_blank',r.link+' | '+r.href.slice(0,110));
    const wh=S.find(x=>x.hrs&&x.nw);
    if(!wh) ok('some place has its hours on record',false);
    else { r=await row(wh.id);
      ok('a place with hours on record shows them, word for word',r.has&&r.txt===wh.hrs,wh.id+': '+r.txt.slice(0,80));
      ok('and says which month they were read, since hours change',/^As read [A-Z][a-z]+ 20\d\d\.$/.test(r.when),r.when);
      ok('and still links to today’s',r.link==='Today’s hours in Google Maps'&&r.fits,r.link); }
    { const lk=await p.evaluate(()=>{ const s=JSON.parse(document.getElementById('d-sites').textContent).sites.find(x=>x.hrs&&x.hrd&&x.hru); return s?{id:s.id,hrd:s.hrd,hru:s.hru}:null; });
      if(lk){ await p.evaluate(id=>{ location.hash='#'+id; },lk.id); await p.waitForTimeout(550);
        const g=await p.evaluate(()=>{ const h=document.querySelector('#v-detail #d-hours'), a=h.querySelector('a.hsrc'); return {when:h.querySelector('small').textContent,src:a?a.href:'',txt:a?a.textContent:''}; });
        const mon=new Date(+lk.hrd.slice(0,4),+lk.hrd.slice(5,7)-1,1).toLocaleDateString('en-US',{month:'long',year:'numeric'});
        ok('hours looked up later carry their own month and a link to the page they were read on',g.when==='As read '+mon+', '&&g.src.replace(/\/$/,'')===lk.hru.replace(/\/$/,'')&&g.txt==='on this page',lk.id+': '+g.when+g.txt); } }
    ok('recorded hours are short enough to be a row, not a paragraph',S.every(x=>x.hrs.length<=180),S.filter(x=>x.hrs.length>180).map(x=>x.id).join());
    const pv=S.find(x=>x.acc==='view'&&x.cat==='landmark'&&x.st==='standing'&&!x.hrs); r=await row(pv.id);
    ok('a private house seen from the street has no Hours row',!r.has&&/^Access,Effort/.test(r.order),pv.id+': '+r.order);
    const ch=S.find(x=>x.acc==='view'&&x.cat==='worship'&&x.st==='standing'&&!x.hrs); r=await row(ch.id);
    ok('a standing church seen from the street still gets the look-up: services are when it is open',r.has&&r.txt===''&&r.link==='Today’s hours in Google Maps',ch.id);
    const ru=S.find(x=>x.acc==='public'&&x.st==='ruins'&&!x.hrs); r=await row(ru.id);
    ok('a ruin on public land has no Hours row',!r.has,ru.id);
    ok('open to visitors and hours: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- the kinds of place: one list in the app, every place's kind is on it, and "Places of worship" has its own chip, shortcut and colour
  { const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.addInitScript(()=>{ localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1}})); });
    await p.goto(url); await p.waitForFunction(()=>window.__atlasNM); await p.waitForTimeout(400);
    await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
    const k=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent).sites, grp=document.querySelector('#filters #fg-cat'), chips=[...grp.querySelectorAll('.chip')];
      const names=chips.map(x=>x.title), short=chips.map(x=>x.textContent.trim()), cols=chips.map(x=>x.querySelector('.dot').style.getPropertyValue('--c'));
      return {names,short,dupCol:cols.length-new Set(cols).size,kinds:[...new Set(D.map(x=>x.cat))].length,worship:D.filter(x=>x.cat==='worship'||x.cat==='synagogue').length,churchElsewhere:D.filter(x=>x.cat==='civic'&&/\b(church|meeting ?house|synagogue)\b/i.test(x.name)).map(x=>x.name)}; });
    ok('the kinds have short names on their buttons (the owner, November 28, 2026), the full ones in their hints',k.short.join('|')==='Amusement parks|Hotels|Canals|Railroads|Industry|Churches|Cemeteries|Towns|Civic|Forts|Water works|Institutions|Parks|Lighthouses|Houses & bridges|Rocks & caves|Curiosities|LiDAR finds',k.short.join('|'));
    ok('Filters shows eighteen kind chips, each in a colour of its own: the two families fold what was split out of them, and rocks, caves and waterfalls, and parks, have one each of their own (December 22, 2026)',k.names.length===18&&k.names.indexOf('Rocks, caves & waterfalls')>=0&&k.names.indexOf('Parks & gardens')>=0&&k.names.indexOf('Hospitals & institutions')>=0&&k.dupCol===0&&k.names.some(x=>/^Places of worship/.test(x))&&k.names.indexOf('Downtown losses')<0,k.names.join(' | '));
    /* ---- the kinds split out of Civic and of Houses & bridges (the owner, December 21, 2026): one chip for the family, a row to narrow it ---- */
    { const fam=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent).sites, top=[...document.querySelectorAll('#fg-cat>.chips:not(.subk) .chip')].map(x=>x.dataset.k), G=window.__atlasGo.kinds();
        const reach=new Set(); top.forEach(k=>{ reach.add(k); (G.family[k]||[]).forEach(x=>reach.add(x)); }); return {missing:[...new Set(D.map(x=>x.cat))].filter(c=>!reach.has(c)),all:G.all.length,cols:new Set(G.cols).size,sub:document.querySelectorAll('#fg-cat .subk').length}; });
      ok('every kind a place has is a chip or part of a family, forty-one kinds each in its own colour (post offices and shops, then fire towers, barns, iron furnaces, taverns and jails, since December 23, 2026; farms, covered bridges, mills, mines, breweries, fire stations and synagogues since December 26), and no second row until a family is chosen',fam.missing.length===0&&fam.all===41&&fam.cols===41&&fam.sub===0,JSON.stringify(fam));
      const st=()=>p.evaluate(()=>({civic:document.querySelector('#fg-cat .chip[data-k="civic"]').getAttribute('aria-pressed'),sub:[...document.querySelectorAll('#fg-sub-civic .chip')].map(x=>x.textContent.trim()+':'+x.getAttribute('aria-pressed')),n:window.__atlasNM.visible().length,cats:[...new Set(window.__atlasNM.visible().map(s=>s.cat))].sort(),badge:(document.getElementById('fcount')||{}).textContent||''}));
      const all0=(await st()).n;
      await p.click('#fg-cat .chip[data-k="civic"]'); await p.waitForTimeout(300); const a=await st();
      ok('one tap on Civic chooses the whole family and opens the row that narrows it',a.civic==='true'&&a.sub.join('|')==='Other:true|Libraries:true|Government:true|Fire stations:true|Jails:true|Post offices:true|Schools:true|Theatres:true|Lodges:true|Banks:true|Shops:true'&&a.n>0&&a.n<all0&&a.cats.every(c=>['civic','library','gov','fire','jail','post','school','theatre','lodge','bank','shop'].includes(c)),JSON.stringify(a).slice(0,400));
      ok('a whole family counts as one filter',/\b1\b/.test(a.badge)&&!/\b(7|9|10)\b/.test(a.badge),a.badge);
      await p.evaluate(()=>{ [...document.querySelectorAll('#fg-sub-civic .chip')].find(x=>x.textContent.trim()==='Libraries').click(); }); await p.waitForTimeout(300); const b=await st();
      ok('a tap on one part, with the whole family chosen, keeps only that part',b.civic==='mixed'&&b.cats.join()==='library'&&b.sub.filter(x=>/:true$/.test(x)).join()==='Libraries:true'&&b.n>0&&b.n<a.n,JSON.stringify(b).slice(0,300));
      await p.evaluate(()=>{ [...document.querySelectorAll('#fg-sub-civic .chip')].find(x=>x.textContent.trim()==='Theatres').click(); }); await p.waitForTimeout(300); const c=await st();
      ok('after that the parts add up one by one',c.cats.join()==='library,theatre'&&c.civic==='mixed',JSON.stringify(c).slice(0,300));
      await p.click('#fg-cat .chip[data-k="civic"]'); await p.waitForTimeout(300); const d=await st();
      ok('a tap on the family with some of it chosen clears it, and the row goes',d.civic==='false'&&d.sub.length===0&&d.n===all0,JSON.stringify(d).slice(0,300));
      const rows=await p.evaluate(async()=>{ document.querySelector('#fg-cat .chip[data-k="landmark"]').click(); await new Promise(r=>setTimeout(r,250)); const s=[...document.querySelectorAll('#fg-sub-landmark .chip')].map(x=>x.textContent.trim()).join('|'); document.querySelector('#fg-cat .chip[data-k="landmark"]').click(); await new Promise(r=>setTimeout(r,250)); return s; });
      ok('Houses & bridges narrows to houses, mansions, bridges, covered bridges, barns, farms, fire towers and the rest',rows==='Other|Houses|Mansions|Bridges|Covered bridges|Barns|Farms|Fire towers',rows);
      /* two families of two (December 23, 2026): a kind that is no catch-all, and the one thing split out of it */
      const two=await p.evaluate(async()=>{ const out={}; for(const f of ['hotel','industry','worship']){ const chip=document.querySelector('#fg-cat .chip[data-k="'+f+'"]'); chip.click(); await new Promise(r=>setTimeout(r,250)); out[f]=[...document.querySelectorAll('#fg-sub-'+f+' .chip')].map(x=>x.textContent.trim()).join('|'); out[f+'Cats']=[...new Set(window.__atlasNM.visible().map(s=>s.cat))].sort().join(); out[f+'Title']=chip.title; document.querySelector('#fg-cat .chip[data-k="'+f+'"]').click(); await new Promise(r=>setTimeout(r,250)); out[f+'Gone']=!document.querySelector('#fg-sub-'+f); } return out; });
      ok('Hotels narrows to taverns and the rest, Industry to iron furnaces, mills, mines, breweries and the rest, and Churches to synagogues and the rest',two.hotel==='Other|Taverns'&&two.industry==='Other|Iron furnaces|Mills|Mines|Breweries'&&two.worship==='Other|Synagogues'&&two.hotelCats==='hotel,tavern'&&two.industryCats==='brewery,furnace,industry,mill,mine'&&two.worshipCats==='synagogue,worship'&&/tavern/i.test(two.hotelTitle)&&/furnace/i.test(two.industryTitle)&&/mill/i.test(two.industryTitle)&&/synagogue/i.test(two.worshipTitle)&&two.hotelGone&&two.industryGone&&two.worshipGone,JSON.stringify(two));
      const ins=await p.evaluate(async()=>{ const b=document.getElementById('f-inside'); b.click(); await new Promise(r=>setTimeout(r,250)); const on=document.getElementById('f-inside').getAttribute('aria-pressed'), acc=[...document.querySelectorAll('#fg-acc .chip')].filter(x=>x.getAttribute('aria-pressed')==='true').map(x=>x.title), only=window.__atlasNM.visible().every(s=>s.acc==='open'), n=window.__atlasNM.visible().length; document.getElementById('f-inside').click(); await new Promise(r=>setTimeout(r,250)); return {on,acc,only,n,off:document.getElementById('f-inside').getAttribute('aria-pressed')}; });
      ok('"Go inside" shows the places you can walk into, and is the same switch as Access: open to visitors',ins.on==='true'&&ins.acc.join()==='Open to visitors, check hours'&&ins.only&&ins.n>0&&ins.off==='false',JSON.stringify(ins)); }
    ok('churches and meeting houses are filed under Places of worship, not under civic buildings',k.worship>150&&k.churchElsewhere.length<=Math.max(8,k.worship*0.05),k.worship+' places of worship; '+k.churchElsewhere.length+' with church in the name are civic (a church park, a civic centre in an old church): '+k.churchElsewhere.slice(0,3).join('; '));      /* a few are right to stay; many would mean sessions are not using the kind */
    ok('the quick picks are ten switches that add up, each there once: newest, favourites, go inside, red brick, Legos, built fast, seems impossible, changing now, pins to confirm, old map',await p.evaluate(()=>{ const t=[...document.querySelectorAll('#presets .chip')].map(x=>x.textContent.trim()); return t.length===10&&/^Newest: /.test(t[0])&&t.slice(1).join('|')==='Favourites|Go inside|Red brick|Legos|Built fast|Seems impossible|Changing now|Pins to confirm|Old map'&&!document.querySelector('#fbody').textContent.includes('Only show'); }),await p.evaluate(()=>[...document.querySelectorAll('#presets .chip')].map(x=>x.textContent.trim()).join('|')));
    ok('the newest batch is one line however long its name',await p.evaluate(()=>{ const c=document.querySelector('#presets .chip'), r=c.getBoundingClientRect(), f=document.querySelector('#fbody').getBoundingClientRect(); return r.height<=40&&r.right<=f.right; }));
    { const m=await p.evaluate(()=>{ const d=document.querySelector('#fbody #f-more'); return d?{open:d.open,sum:d.querySelector('summary').textContent,has:['#f-my','#f-batch'].every(q=>!!d.querySelector(q)),chips:[...d.querySelectorAll('.chip')].map(x=>x.textContent.trim()).join('|')}:null; });
      ok('what is seldom used is folded under "More filters": my progress, added in and five switches',!!m&&!m.open&&/More filters/.test(m.sum)&&m.has&&m.chips==='Words on the building|From readers|Pins to move|Public land|Hide filmed & skipped',JSON.stringify(m)); }
    { await p.selectOption('#sort','left'); await p.waitForTimeout(500);
      const o=await p.evaluate(()=>{ const R={standing:0,ruins:1,traces:2,marker:3,gone:4,water:5}, v=window.__atlasNM.visible().map(s=>R[s.st]); let sorted=true; for(let i=1;i<v.length;i++) if(v[i]<v[i-1]){ sorted=false; break; } return {first:v[0],sorted,kinds:new Set(v).size}; });
      ok('"Most to see" puts what is still standing first, then ruins, traces, markers, nothing visible, under water',o.first===0&&o.sorted&&o.kinds>=4,JSON.stringify(o));
      await p.selectOption('#sort','time'); await p.waitForTimeout(400);
      await p.evaluate(()=>{ [...document.querySelectorAll('#f-more .chip')].find(x=>x.textContent.trim()==='Public land').click(); }); await p.waitForTimeout(350);
      ok('"More filters" opens by itself while one of its filters is on',await p.evaluate(()=>{ const d=document.querySelector('#fbody #f-more'); return d.open&&[...d.querySelectorAll('.chip')].find(x=>x.textContent.trim()==='Public land').getAttribute('aria-pressed')==='true'; }));
      await p.evaluate(()=>{ [...document.querySelectorAll('#f-more .chip')].find(x=>x.textContent.trim()==='Public land').click(); }); await p.waitForTimeout(300); }
    { const want=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent).sites; return {fast:D.filter(x=>x.bd&&x.bd.q).map(x=>x.id).sort().join(),imp:D.filter(x=>x.bd&&x.bd.i).map(x=>x.id).sort().join(),all:D.filter(x=>x.bd).length}; });
      const tap=async t=>{ await p.evaluate(t=>{ [...document.querySelectorAll('#presets .chip')].find(x=>x.textContent.trim()===t).click(); },t); await p.waitForTimeout(400); return p.evaluate(()=>window.__atlasNM.visible().map(s=>s.id).sort().join()); };
      let got=await tap('Built fast');
      ok('"Built fast" lists the places built in a year or less by their recorded dates, and no others',want.fast.split(',').length>=4&&got===want.fast&&want.all>want.fast.split(',').length,got.split(',').length+' of '+want.all+' with dates');
      await tap('Built fast'); got=await tap('Seems impossible');
      ok('"Seems impossible" lists the fast ones built through cold months, and no others',want.imp.split(',').length>=2&&got===want.imp&&want.imp!==want.fast,got);
      await tap('Seems impossible');
      // ---- build time you can search, not only "Built fast" (the owner, December 1, 2026: "a year and a half, 2 years can still be" quick for a big building)
      { const D=await p.evaluate(()=>JSON.parse(document.getElementById('d-sites').textContent).sites.filter(x=>x.bd&&x.bd.hi!=null).map(x=>({id:x.id,hi:x.bd.hi,lo:x.bd.lo})));
        const ids=f=>D.filter(f).map(x=>x.id).sort().join(), n=f=>D.filter(f).length;
        const pick=async v=>{ await p.evaluate(v=>{ const d=document.querySelector('#fbody #f-more'); d.open=true; const e=document.querySelector('#fbody #f-bt'); e.value=v; e.dispatchEvent(new Event('change')); },v); await p.waitForTimeout(400); return p.evaluate(()=>window.__atlasNM.visible().map(s=>s.id).sort().join()); };
        ok('"More filters" has a build time to pick: any, a year or less, up to two years, up to three, any on record',await p.evaluate(()=>{ const e=document.querySelector('#fbody #f-bt'); return !!e&&[...e.options].map(o=>o.value).join()===',12,24,36,any'; }),await p.evaluate(()=>{ const e=document.querySelector('#fbody #f-bt'); return e?[...e.options].map(o=>o.value+':'+o.textContent).join(' | '):'none'; }));
        let g=await pick('24');
        ok('"Up to 2 years" lists the places whose build time on record is within two years, and no others',g===ids(x=>x.hi<=24)&&n(x=>x.hi<=24)>n(x=>x.hi<=12),n(x=>x.hi<=24)+' within two years, '+n(x=>x.hi<=12)+' within one');
        g=await pick('36'); ok('"Up to 3 years" takes in more',g===ids(x=>x.hi<=36)&&n(x=>x.hi<=36)>n(x=>x.hi<=24),String(n(x=>x.hi<=36)));
        g=await pick('any'); ok('"Any build time on record" lists every place with a start and a finish',g===ids(()=>true)&&D.length>n(x=>x.hi<=36),String(D.length));
        ok('"More filters" stays open while a build time is picked, and the count of filters on says so',await p.evaluate(()=>document.querySelector('#fbody #f-more').open));
        const so=await p.evaluate(()=>{ const e=document.querySelector('#sort'); return [...e.options].map(o=>o.value).join(); });
        await p.evaluate(()=>{ const e=document.querySelector('#sort'); e.value='bt'; e.dispatchEvent(new Event('change')); }); await p.waitForTimeout(500);
        const order=await p.evaluate(()=>[...document.querySelectorAll('#list .item')].slice(0,12).map(x=>x.dataset.id)), H=Object.fromEntries(D.map(x=>[x.id,x.hi])), his=order.map(i=>H[i]);
        ok('the list can be sorted by build time, shortest first',/(^|,)bt($|,)/.test(so)&&his.length>=5&&his.every((v,i)=>i===0||v>=his[i-1])&&his[0]===Math.min(...D.map(x=>x.hi)),so+' '+his.join());
        await p.evaluate(()=>{ const e=document.querySelector('#sort'); e.value='time'; e.dispatchEvent(new Event('change')); }); await pick('');
        ok('picking "any" again takes the filter off',(await p.evaluate(()=>window.__atlasNM.visible().length))>D.length); }
      }
    await p.evaluate(()=>{ document.querySelectorAll('#fbody #fg-cat .chip').forEach(x=>{ if(x.textContent.trim()==='Churches') x.click(); }); }); await p.waitForTimeout(350);
    const w=await p.evaluate(()=>{ const v=window.__atlasNM.visible(); return {n:v.length,other:v.filter(s=>s.cat!=='worship'&&s.cat!=='synagogue').length}; });
    ok('the "Churches" button among the kinds lists the places of worship, the synagogues among them, and nothing else',w.n===k.worship&&w.other===0,w.n+' listed');
    ok('kinds of place: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- an older thin pin that a full entry replaced (was=): the pin is gone, a reader's notes moved, and an old link opens the new entry
  { const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.goto(url); await p.waitForFunction(()=>window.__atlasNM);
    const al=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent); const o=Object.keys(D.alias||{})[0]; return o?{o,n:D.alias[o],oldThere:D.sites.some(x=>x.id===o),newThere:D.sites.some(x=>x.id===D.alias[o])}:null; });
    if(!al) ok('(no entry has replaced another yet: nothing to test)',true);
    else { ok('a replaced pin is no longer on the map and its replacement is',!al.oldThere&&al.newThere,al.o+' -> '+al.n);
      /* a reader who saved things against the old id, in a context of their own: the page writes its own state when it is left, so it cannot be planted from inside */
      const c2=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}); const p2=await c2.newPage(); p2.on('pageerror',e=>errs.push(e.message));
      await p2.addInitScript(a=>{ if(!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1},status:{[a.o]:'visited'},notes:{[a.o]:'my note on the old pin'},trip:[a.o],visits:{[a.o]:[{t:'2026-11-01',v:'found',x:'x'}]}})); },al);
      await p2.goto(url+'#'+al.o); await p2.waitForFunction(()=>window.__atlasNM); await p2.waitForTimeout(1200);
      const r=await p2.evaluate(a=>{ const U=JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')); return {status:U.status[a.n],note:U.notes[a.n],trip:U.trip.join(),visits:(U.visits[a.n]||[]).length,old:(a.o in U.status)||(a.o in U.notes)||(a.o in U.visits),open:(document.querySelector('#v-detail h2')||{}).textContent||'',hash:location.hash}; },al);
      ok('what the reader saved against the old pin moved to the new entry',r.status==='visited'&&r.note==='my note on the old pin'&&r.trip===al.n&&r.visits===1&&!r.old,JSON.stringify(r).slice(0,160));
      ok('a link to the old pin opens the entry that replaced it',r.open.length>0&&r.hash==='#'+al.n,r.hash+' | '+r.open.slice(0,40)); await c2.close(); }
    ok('replaced pins: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- a place of the reader's own is a diamond even when it is standing; a standing place that is changing now still pulses
  { const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.addInitScript(()=>{ localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1},custom:[{id:'my-test-1',mine:true,name:'Zz my own standing place',lat:42.6526,lon:-73.7562,cat:'landmark',st:'standing',prec:'exact',acc:'public',eff:'drive',town:'Albany',story:'x',links:[]}]})); });
    await p.goto(url); await p.waitForFunction(()=>window.__atlasNM); await p.waitForTimeout(400);
    const r=await p.evaluate(()=>{ const N=window.__atlasNM, m=window.__atlasMap, at=(la,lo)=>{ m.setView([la,lo],17,{animate:false}); N.syncMarkers(); let e=null; m.eachLayer(l=>{ if(l.getLatLng&&l.options.riseOnHover&&l.getLatLng().distanceTo([la,lo])<2) e=l.getElement().firstElementChild; }); return e; };
      const mine=at(42.6526,-73.7562), o={mine:mine?mine.tagName.toLowerCase()+'.'+mine.getAttribute('class').split(' ').join('.'):null};
      const now=N.sites().find(s=>s.now&&s.st==='standing'&&!s.mine); if(now){ const e=at(now.lat,now.lon); o.now=now.id; o.pulse=!!(e&&e.querySelector('path.p'))&&getComputedStyle(e.querySelector('path.p')).animationName; }
      const calm=N.sites().find(s=>!s.now&&s.st==='standing'&&!s.mine), e2=at(calm.lat,calm.lon); o.calm=e2?e2.querySelectorAll('path').length:null; return o; });
    ok('a place of your own that is standing is a diamond on the map, not a tilted star',r.mine==='span.pin.mine',r.mine);
    await p.fill('#q','Zz my own'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(450);
    ok('and a diamond in the list',await p.evaluate(()=>{ const d=document.querySelector('#list li button[data-id="my-test-1"] .dot'); return !!d&&d.classList.contains('mine')&&!d.classList.contains('star'); }));
    if(r.now) ok('a standing place that is changing now is a star that pulses',r.pulse==='starpulse',r.now+': '+r.pulse);
    ok('a standing place that is not changing has no pulse',r.calm===2,r.calm+' paths');
    ok('own place and pulse: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- the first visit: nothing saved, no start place
  { const mk=async(geo,seed)=>{ const c=await b.newContext(Object.assign({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true},geo?{geolocation:geo,permissions:['geolocation']}:{})); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
      await c.route(u=>!/^http:\/\/localhost/.test(u.href),r=>r.fulfill({status:204,body:''}));
      if(seed) await p.addInitScript(x=>{ try{ if(!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify(x)); }catch(e){} },seed);
      await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(800); return {c,p,errs}; };
    const state=p=>p.evaluate(()=>{ const m=window.__atlasMap, b=m.getBounds(), card=document.querySelector('#startcard'), li=document.querySelector('#list li');
      return {card:!!card&&card.offsetParent!==null,btns:card?[...card.querySelectorAll('button')].map(x=>x.textContent):[],mins:document.querySelectorAll('#list .mins').length,rows:document.querySelectorAll('#list .item').length,
        label:document.querySelector('#sort').options[0].textContent,zoom:m.getZoom(),coast:b.contains([47.6,-122.3])&&b.contains([25.8,-80.2])&&b.contains([44.6,-68.0]),home:document.querySelectorAll('.homepin').length,
        gap:Math.round(li.getBoundingClientRect().top-document.querySelector('.tabs').getBoundingClientRect().bottom),U:JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')||'{}')}; });
    let A=await mk(), s=await state(A.p);
    ok('first visit: the map opens on the whole country, Seattle to Miami to Maine',s.coast&&s.zoom<=5,'zoom '+s.zoom);
    ok('first visit: a card asks where you start from, with three answers',s.card&&s.btns.join('|')==='Use my location|Choose a place|Not now',s.btns.join('|'));
    ok('first visit: no drive time is shown from a city nobody chose, and no start pin',s.rows>0&&s.mins===0&&s.home===0&&s.label==='Nearest first',s.mins+' times on '+s.rows+' rows; "'+s.label+'"');
    ok('first visit: with the card, the first place still starts within 250 points of the tabs',s.gap>0&&s.gap<=250,s.gap);
    await A.p.click('#list .item'); await A.p.waitForTimeout(400);
    ok('first visit: a place page shows no time from anywhere, and its "..." menu offers to set a start place',await A.p.evaluate(()=>!document.querySelector('#v-detail #d-time')&&!document.querySelector('#v-detail .times')&&[...document.querySelectorAll('#d-menu button')].some(x=>/^Set a start place/.test(x.textContent))));
    ok('first visit: directions do not start from a city nobody chose',await A.p.evaluate(()=>{ const a=[...document.querySelectorAll('#v-detail a')].find(x=>/Directions/.test(x.textContent)); return !!a&&!/origin=/.test(a.href); }));
    await A.p.click('#tab-list'); await A.p.waitForTimeout(250); await A.p.click('#sc-pick'); await A.p.waitForTimeout(400);
    ok('"Choose a place" opens Settings at the start place, which reads "Not chosen yet"',await A.p.evaluate(()=>{ const n=document.querySelector('#set-home'); return !!n&&n.offsetParent!==null&&n.options[n.selectedIndex].textContent==='Not chosen yet'; }));
    await A.p.selectOption('#set-home','bost'); await A.p.waitForTimeout(500); await A.p.click('#sheet-x').catch(()=>{}); await A.p.waitForTimeout(250); s=await state(A.p);
    ok('choosing Boston: the card goes, times count from Boston, and the map goes there',!s.card&&s.mins>0&&s.label==='Nearest to Boston'&&s.home===1&&s.zoom>=9&&s.U.home.id==='bost'&&s.U.home.by===1,'"'+s.label+'", zoom '+s.zoom+', '+s.mins+' times');
    ok('first visit, a place chosen: no script errors',A.errs.length===0,A.errs.join(' | ').slice(0,200)); await A.c.close();
    A=await mk(); await A.p.click('#sc-no'); await A.p.waitForTimeout(300); s=await state(A.p);
    ok('"Not now": the card goes and still nothing is measured from anywhere',!s.card&&s.mins===0&&s.label==='Nearest first'&&s.gap<=130,'gap '+s.gap);
    await A.p.reload(); await A.p.waitForFunction(()=>window.__atlasMap); await A.p.waitForTimeout(600); s=await state(A.p);
    ok('"Not now" is remembered on the next visit',!s.card&&s.mins===0);
    ok('"Not now": no script errors',A.errs.length===0,A.errs.join(' | ').slice(0,200)); await A.c.close();
    A=await mk(null,{v:1,trip:['joliet-iron-works'],ui:{noStart:1}}); await A.p.click('#tab-trip'); await A.p.waitForTimeout(300);
    ok('a trip with no start place still plans, from nowhere: it names no city nobody chose and its Google Maps link has no start',await A.p.evaluate(()=>{ const v=document.querySelector('#v-trip'), l=v.querySelector('a[href*="google.com/maps/dir"]'); return !!v.querySelector('#trip-day')&&!/Albany/.test(v.textContent)&&!!l&&!/origin=/.test(l.href); }));
    ok('a trip with no start place: no script errors',A.errs.length===0,A.errs.join(' | ').slice(0,200)); await A.c.close();
    A=await mk({latitude:39.0997,longitude:-94.5786,accuracy:15}); await A.p.click('#sc-me'); await A.p.waitForFunction(()=>document.querySelector('#sort').options[0].textContent==='Nearest to you',null,{timeout:9000}).catch(()=>{}); await A.p.waitForTimeout(400); s=await state(A.p);
    ok('"Use my location" (in Kansas City): the card goes and the list counts from where you are',!s.card&&s.mins>0&&s.label==='Nearest to you','"'+s.label+'", '+s.mins+' times');
    ok('and the nearest start city becomes the start place, with the map at town scale, not street scale',s.U.home.id==='kc'&&s.U.home.by===2&&s.zoom===10,(s.U.home.id||'')+' by '+s.U.home.by+', zoom '+s.zoom);
    await A.p.click('#lb-loc'); await A.p.waitForTimeout(500); s=await state(A.p);
    ok('location off again: the list counts from Kansas City, and no card',!s.card&&s.label==='Nearest to Kansas City'&&s.mins>0,'"'+s.label+'"');
    ok('"Use my location": no script errors',A.errs.length===0,A.errs.join(' | ').slice(0,200)); await A.c.close();
    /* somebody who was near Albany all along: the device says so, and Albany then counts as chosen */
    A=await mk({latitude:42.66,longitude:-73.78,accuracy:15}); await A.p.click('#sc-me'); await A.p.waitForFunction(()=>document.querySelector('#sort').options[0].textContent==='Nearest to you',null,{timeout:9000}).catch(()=>{}); await A.p.waitForTimeout(400); await A.p.click('#lb-loc'); await A.p.waitForTimeout(500); s=await state(A.p);
    ok('a reader whose device is near Albany: Albany becomes the start place by position, not by default',!s.card&&s.label==='Nearest to Albany'&&s.U.home.id==='alb'&&s.U.home.by===2&&s.home===1,'"'+s.label+'" by '+s.U.home.by);
    await A.c.close(); }
  // ---- "Nearest first" counts from where the reader is while location is on, otherwise from the start place
  { const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,geolocation:{latitude:42.8864,longitude:-78.8784,accuracy:12},permissions:['geolocation']}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await c.route(u=>!/^http:\/\/localhost/.test(u.href),r=>r.fulfill({status:204,body:''}));
    await p.addInitScript(()=>{ try{ localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'bost',by:1},ui:{sort:'time',sortStars:1}})); }catch(e){} });      /* a reader who chose "Nearest first": the list opens with the most stars first since December 25, 2026 (tools/stars_test.js) */
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(700);
    const top=()=>p.evaluate(()=>{ const li=document.querySelector('#list li'); return {label:document.querySelector('#sort').options[0].textContent,town:li.querySelector('small').textContent,mins:li.querySelector('.mins').textContent}; });
    let t=await top(); ok('location off: the list counts from the start place and says so',t.label==='Nearest to Boston'&&/Boston|Cambridge|Charlestown|Roxbury/.test(t.town),t.label+' | '+t.town);
    await p.click('#lb-loc'); await p.waitForFunction(()=>document.querySelector('#sort').options[0].textContent==='Nearest to you',null,{timeout:8000}).catch(()=>{});
    t=await top(); ok('location on (in Buffalo): the list counts from where you are',t.label==='Nearest to you'&&/Buffalo/.test(t.town)&&/^~/.test(t.mins),t.label+' | '+t.town+' | '+t.mins);
    await p.click('#list li button'); await p.waitForTimeout(400);
    ok('location on: a place shows one time, from where you are',await p.evaluate(()=>{ const n=[...document.querySelectorAll('#v-detail #d-time')].map(x=>x.textContent); return n.length===1&&/^~.* from you$/.test(n[0])&&!/Boston/.test(document.querySelector('#v-detail .sub2').textContent); }));
    ok('location on: directions start from the phone, not the start place',await p.evaluate(()=>{ const a=[...document.querySelectorAll('#v-detail a')].find(x=>/Directions/.test(x.textContent)); return !!a&&!/origin=/.test(a.href); }));
    await p.click('#lb-loc'); await p.waitForTimeout(500); await p.click('#tab-list'); await p.waitForTimeout(300);
    t=await top(); ok('location switched off again: back to the start place',t.label==='Nearest to Boston'&&!/Buffalo/.test(t.town),t.label+' | '+t.town);
    ok('location: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- the numbered bubbles do not sit on top of one another (the opening view is the first thing on camera: the owner's reveal, November 2026)
  { const c=await b.newContext({viewport:{width:412,height:915},deviceScaleFactor:2,hasTouch:true,isMobile:true}); await c.addInitScript(()=>{ try{ if(!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({set:{heat:false}})); }catch(e){} }); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(2500);
    const over=()=>p.evaluate(()=>{ const D=[...document.querySelectorAll('.clus')].map(n=>{ const r=n.getBoundingClientRect(); return {x:r.left+r.width/2,y:r.top+r.height/2,r:r.width/2,n:+n.textContent}; }); const bad=[];
      for(let i=0;i<D.length;i++) for(let j=i+1;j<D.length;j++){ const d=Math.hypot(D[i].x-D[j].x,D[i].y-D[j].y); if(d<(D[i].r+D[j].r)*0.8) bad.push(D[i].n+'/'+D[j].n+' '+Math.round(d)+'px'); }
      return {n:D.length,sum:D.reduce((a,x)=>a+x.n,0),bad:bad}; });
    const total=async()=>p.evaluate(()=>{ let n=0; document.querySelectorAll('.clus').forEach(x=>n+=+x.textContent); return n+document.querySelectorAll('.leaflet-marker-pane .pin').length; });
    let o=await over(); ok('opening view: there are bubbles, and no two overlap by more than a sliver',o.n>=8&&o.bad.length===0,o.n+' bubbles; overlapping: '+o.bad.join(', '));
    for(const [la,lo,z] of [[42.7,-73.8,6],[41.5,-72.5,7],[40.7,-74.0,8],[44,-71.5,5]]){
      await p.evaluate(a=>window.__atlasMap.setView([a[0],a[1]],a[2],{animate:false}),[la,lo,z]); await p.waitForTimeout(700); o=await over();
      ok('zoom '+z+' near '+la+','+lo+': no two bubbles overlap by more than a sliver',o.n>=2&&o.bad.length===0,o.n+' bubbles; overlapping: '+o.bad.join(', ')); }
    await p.evaluate(()=>window.__atlasMap.setView([39,-96],3,{animate:false})); await p.waitForTimeout(700); o=await over();
    const all=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent); return (D.sites||D).length; });
    ok('joining bubbles loses no place: with the whole map in view the numbers and the lone pins add up to every place',Math.abs((await total())-all)<=2,(await total())+' of '+all);
    for(const z of [4,6]){ await p.evaluate(z=>window.__atlasMap.setView([42.5,-74.5],z,{animate:false}),z); await p.waitForTimeout(700);
      await p.evaluate(()=>{ [...document.querySelectorAll('.leaflet-marker-pane .clus')].sort((a,b)=>(+b.textContent)-(+a.textContent))[0].click(); }); await p.waitForTimeout(900);
      const z1=await p.evaluate(()=>window.__atlasMap.getZoom()); ok('a tap on the biggest bubble at zoom '+z+' goes closer, though it took in its neighbours',z1>z,z+' -> '+z1); }
    ok('bubbles: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- "Within 30 min" with no start place: there is nothing to count from, so it says so instead of switching on and changing nothing
  { const c=await b.newContext({viewport:{width:412,height:915},deviceScaleFactor:2,hasTouch:true,isMobile:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(1500);
    await p.click('#filt-btn'); await p.waitForTimeout(300); await p.selectOption('#f-max','30'); await p.waitForTimeout(500);
    const st=await p.evaluate(()=>({ban:(document.querySelector('#banner')||{}).hidden===false?document.querySelector('#banner').textContent:'', btn:document.querySelector('#filt-btn').textContent.trim()}));
    ok('no start place: choosing a drive time asks for one and switches no filter on',/where you start/i.test(st.ban)&&!/\d/.test(st.btn),st.btn+' | '+st.ban.slice(0,60));
    ok('30 minutes: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- the heat map (the owner, November 22, 2026: "switch the heat map to the main setting. You can leave the bubbles as a backup").
  //      Zoomed out, colour instead of numbered discs; pins come in one zoom step earlier than they do after the discs.
  //      Since November 24, 2026 the numbered discs are what a first visit shows again ("the bubbles work a little bit better for actually
  //      finding buildings"), and the heat map is the choice under the gear.
  { const c0=await b.newContext({viewport:{width:412,height:915},deviceScaleFactor:2,hasTouch:true,isMobile:true}); const p0=await c0.newPage(); await p0.goto(url); await p0.waitForFunction(()=>window.__atlasMap); await p0.waitForTimeout(2000);
    const f=await p0.evaluate(()=>({clus:document.querySelectorAll('.leaflet-marker-pane .clus').length,img:document.querySelectorAll('img.heatimg').length}));
    ok('a first visit shows numbered discs zoomed out, not the heat map',f.clus>3&&f.img===0,JSON.stringify(f)); await c0.close(); }
  { const c=await b.newContext({viewport:{width:412,height:915},deviceScaleFactor:2,hasTouch:true,isMobile:true}); await c.addInitScript(()=>{ try{ if(!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({set:{heat:true}})); }catch(e){} }); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(2000);
    const st=()=>p.evaluate(()=>({clus:document.querySelectorAll('.leaflet-marker-pane .clus').length,pins:document.querySelectorAll('.leaflet-marker-pane .pin').length,img:document.querySelectorAll('img.heatimg').length,h:window.__atlasHeat?window.__atlasHeat():null,z:window.__atlasMap.getZoom()}));
    let a=await st(); const all=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent); return (D.sites||D).length; });
    ok('heat: switched on, zoomed out shows no discs, one picture of the heat, and no crowd of pins',a.clus===0&&a.img===1&&a.pins<=5,JSON.stringify({clus:a.clus,img:a.img,pins:a.pins}));
    ok('heat: every place is counted in it',a.h&&Math.abs(a.h.total+a.pins-all)<=2,a.h&&(a.h.total+' + '+a.pins+' of '+all));
    const painted=await p.evaluate(async()=>{ const im=document.querySelector('img.heatimg'); if(!im) return -1; if(!im.complete) await new Promise(r=>{ im.onload=r; }); const cv=document.createElement('canvas'); cv.width=im.naturalWidth; cv.height=im.naturalHeight; const g=cv.getContext('2d'); g.drawImage(im,0,0); const d=g.getImageData(0,0,cv.width,cv.height).data; let n=0,red=0; for(let i=0;i<d.length;i+=4){ if(d[i+3]>20){ n++; if(d[i]>150&&d[i+2]<90) red++; } } return [n/(d.length/4),red]; });
    ok('heat: the picture has colour on part of the map, not all of it, and red where places are thickest',painted[0]>0.02&&painted[0]<0.8&&painted[1]>0,JSON.stringify(painted));
    await p.evaluate(h=>window.__atlasMap.fire('click',{latlng:L.latLng(h[0],h[1])}),a.h.hot); await p.waitForTimeout(400);
    let ban=await p.evaluate(()=>{ const x=document.querySelector('#banner'); return x&&!x.hidden?x.textContent:''; });
    ok('heat: a tap where it is hot says about how many places are there, and how to go closer',/\d/.test(ban)&&/places/.test(ban)&&/double/i.test(ban),ban.slice(0,90));
    await p.evaluate(()=>{ document.querySelector('#banner').hidden=true; window.__atlasMap.fire('click',{latlng:L.latLng(30,-45)}); }); await p.waitForTimeout(300);
    ban=await p.evaluate(()=>{ const x=document.querySelector('#banner'); return x&&!x.hidden?x.textContent:''; }); ok('heat: a tap on empty sea says nothing',ban==='',ban.slice(0,60));
    await p.evaluate(()=>window.__atlasMap.setView([42.5,-74.5],9,{animate:false})); await p.waitForTimeout(800); const b8=await st();
    ok('heat: at zoom 9 it is still the heat, drawn again for the new view',b8.img===1&&b8.clus===0&&b8.h.cells>0&&b8.pins<=5,JSON.stringify({img:b8.img,pins:b8.pins,cells:b8.h&&b8.h.cells}));
    await p.evaluate(()=>window.__atlasMap.setView([42.5,-74.5],10,{animate:false})); await p.waitForTimeout(1800); const b9=await st();
    ok('heat: at zoom 10 the pins are there and the heat is gone, the same step as after the discs',b9.img===0&&b9.clus===0&&b9.pins>20,JSON.stringify({img:b9.img,clus:b9.clus,pins:b9.pins}));
    // a favourite keeps a pin at every zoom, and with no number to hide it is full size
    await p.evaluate(()=>{ location.hash='#harmony-mills-cohoes'; }); await p.waitForTimeout(900); await p.evaluate(()=>{ const x=[...document.querySelectorAll('#v-detail button')].find(e=>/favourite/i.test(e.getAttribute('aria-label')||e.title||'')||e.textContent.trim()==='♡'); if(x) x.click(); }); await p.waitForTimeout(300);
    await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.waitForTimeout(300);
    await p.evaluate(()=>window.__atlasMap.setView([41,-78],5,{animate:false})); await p.waitForTimeout(900);
    const fv=await p.evaluate(()=>{ const P=[...document.querySelectorAll('.leaflet-marker-pane .pin')]; return {n:P.length,far:P.filter(x=>x.classList.contains('far')).length,fav:P.filter(x=>x.classList.contains('fav')).length}; });
    ok('heat: zoomed far out a favourite still has its pin, at full size',fv.fav>=1&&fv.far===0,JSON.stringify(fv));
    // the discs are the backup
    await p.evaluate(()=>window.__atlasMap.setView([39,-96],4,{animate:false})); await p.waitForTimeout(700);
    await p.click('#lb-opt'); await p.click('#sheet-set'); await p.waitForTimeout(250); ok('heat: Settings has the switch, ticked',await p.evaluate(()=>{ const x=document.querySelector('#set-heat'); return !!x&&x.checked; }));
    await p.evaluate(()=>document.querySelector('#set-heat').click()); await p.waitForTimeout(400); await p.click('#sheet-x'); await p.waitForTimeout(700);
    a=await st(); ok('heat switched off: the numbered discs are there instead',a.clus>=8&&a.img===0,JSON.stringify({clus:a.clus,img:a.img}));
    await p.evaluate(()=>window.__atlasMap.setView([42.5,-74.5],9,{animate:false})); await p.waitForTimeout(900); a=await st();
    ok('and with discs the pins come at zoom 10 as before: zoom 9 still has discs',a.clus>=2,JSON.stringify({clus:a.clus,pins:a.pins}));
    ok('heat: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- the step from heat or discs to pins (the lag the owner felt): a first lot of pins at once, from the middle outwards, then a lot a frame
  { const c=await b.newContext({viewport:{width:412,height:915},deviceScaleFactor:2,hasTouch:true,isMobile:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(1500); await p.evaluate(()=>window.__atlasSet('heat',true)); await p.waitForTimeout(600);
    await p.evaluate(()=>window.__atlasMap.setView([42.7,-73.8],8,{animate:false})); await p.waitForTimeout(800);
    const r=await p.evaluate(async()=>{ const m=window.__atlasMap, D=JSON.parse(document.getElementById('d-sites').textContent), S=D.sites||D, n=()=>document.querySelectorAll('.leaflet-marker-pane .pin').length;
      m.setView([42.7,-73.8],10,{animate:false}); const vb=m.getBounds(), big=vb.pad(1), c=m.getCenter();
      const inView=S.filter(s=>vb.contains([s.lat,s.lon])).length, inRing=S.filter(s=>big.contains([s.lat,s.lon])).length, at0=n();
      const first=[]; m.eachLayer(l=>{ if(l.getLatLng&&l._icon&&l._icon.querySelector&&l._icon.querySelector('.pin')) first.push(m.distance(c,l.getLatLng())); });
      const far=S.filter(s=>big.contains([s.lat,s.lon])).map(s=>m.distance(c,[s.lat,s.lon])).sort((a,b)=>a-b);
      await new Promise(r=>setTimeout(r,2500)); return {inView:inView,inRing:inRing,at0:at0,later:n(),firstFarthest:Math.round(Math.max.apply(null,first)),ringFarthest:Math.round(far[far.length-1])}; });
    ok('to pins: straight away a first lot of pins is on the map, not all of them at once',r.at0>=60&&r.at0<=140&&r.at0<r.inRing,JSON.stringify(r));
    ok('to pins: the first lot is the pins nearest the middle of the view',r.firstFarthest<r.ringFarthest*0.5,r.firstFarthest+' m of '+r.ringFarthest+' m');
    ok('to pins: a moment later every pin in view and in the ring round it is there, so a drag shows pins',r.later>=r.inRing*0.97,JSON.stringify(r));
    await p.evaluate(()=>{ const m=window.__atlasMap; m.setView([42.7,-73.8],10,{animate:false}); m.setView([44.5,-70],10,{animate:false}); }); await p.waitForTimeout(2500);
    const left=await p.evaluate(()=>{ const m=window.__atlasMap, big=m.getBounds().pad(1.05); let out=0; m.eachLayer(l=>{ if(l.getLatLng&&l._icon&&l._icon.classList.contains('pinwrap')===false&&l._icon.querySelector&&l._icon.querySelector('.pin')&&!big.contains(l.getLatLng())) out++; }); return out; });
    ok('to pins: a move made before the ring was filled leaves no pin behind on ground now far away',left===0,left);
    ok('to pins: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- drive times travel apart from the page (November 22, 2026): they were a fifth of the first download, and are wanted only once a start place is chosen
  { const seen=[]; const mk=async seed=>{ const c=await b.newContext({viewport:{width:412,height:915},deviceScaleFactor:2,hasTouch:true,isMobile:true}); const p=await c.newPage(); p.on('request',r=>{ const m=/\/data\/dt\/([a-z0-9]+)-[0-9a-f]{8}\.json/.exec(r.url()); if(m) seen.push(m[1]); });
      if(seed) await p.addInitScript(x=>{ try{ localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify(x)); }catch(e){} },seed); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
      await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(1800); return {c:c,p:p,errs:errs}; };
    let x=await mk(null);
    const pg=await x.p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent), S=D.sites||D; return {withDt:S.filter(s=>s.dt).length,hubs:Object.keys(D.dtx||{}).length,bytes:document.getElementById('d-sites').textContent.length}; });
    ok('drive times: no place in the page carries its table, and the page lists a file for each start city',pg.withDt===0&&pg.hubs>=60,JSON.stringify(pg));
    ok('drive times: a visitor with no start place downloads none of them',seen.length===0,seen.join());
    await x.c.close(); seen.length=0;
    x=await mk({v:1,home:{id:'bost',by:1}}); await x.p.waitForTimeout(800);
    const row=await x.p.evaluate(()=>{ const li=document.querySelector('#v-list li'); const m=li&&li.querySelector('.mins'); return {mins:m?m.textContent:'',n:window.__atlasDT?window.__atlasDT('bost'):-1}; });
    ok('drive times: with Boston chosen, Boston\'s file is fetched and no other',seen.join()==='bost',seen.join());
    ok('drive times: and the list then shows a routed time, not an estimate marked ~',row.n>50&&/\d/.test(row.mins)&&!/~/.test(row.mins),JSON.stringify(row));
    ok('drive times: no script errors',x.errs.length===0,x.errs.join(' | ').slice(0,200)); await x.c.close(); }
  // ---- clearing filters without scrolling, and every pin shown when a search or filter leaves few (the owner, November 24, 2026)
  { const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
    await c.route(u=>!/^http:\/\/localhost/.test(u.href),r=>r.fulfill({status:204,body:''}));
    await p.addInitScript(()=>{ try{ localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1}})); }catch(e){} });
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(900);
    const all=await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0]);
    ok('clear: with no filter on there is nothing to clear by the count',!(await p.evaluate(()=>{ const n=document.querySelector('#fclear'); return !!n&&!n.hidden; })));
    await p.click('#filt-btn'); await p.waitForTimeout(250);
    await p.evaluate(()=>{ document.querySelector('#fbody #fg-cat .chip').click(); }); await p.waitForTimeout(350);
    const top=await p.evaluate(()=>{ const n=document.querySelector('#f-clear-top'), f=document.querySelector('#fbody'); if(!n||n.hidden) return null; return Math.round(n.getBoundingClientRect().top-f.getBoundingClientRect().top); });
    ok('clear: with a filter on, "Clear all filters" is at the very top of the panel',top!==null&&top<60,top);
    await p.click('#filt-btn'); await p.waitForTimeout(250);
    ok('clear: and with the panel shut it is beside the count of places',await p.evaluate(()=>{ const n=document.querySelector('#fclear'), k=document.querySelector('#count'); return !!n&&!n.hidden&&Math.abs(n.getBoundingClientRect().top-k.getBoundingClientRect().top)<30; }));      /* on a narrow phone it wraps to the line under the count */
    await p.click('#fclear'); await p.waitForTimeout(350);
    ok('clear: one tap there brings every place back and takes the button away',await p.evaluate(n=>+document.querySelector('#count').textContent.split(' ')[0]===n&&document.querySelector('#fclear').hidden,all));
    const st=()=>p.evaluate(()=>({clus:document.querySelectorAll('.leaflet-marker-pane .clus').length,pins:document.querySelectorAll('.leaflet-marker-pane .pin').length,n:window.__atlasNM.visible().length}));
    await p.evaluate(()=>window.__atlasMap.setView([40,-95],4,{animate:false})); await p.waitForTimeout(900); const a0=await st();
    ok('few: with everything showing, the whole country is numbered discs',a0.clus>5&&a0.n>1000,JSON.stringify(a0));
    let a1=null; for(const w of ['lighthouse','lime kiln','covered bridge','trolley park','ice house']){ await p.fill('#q',w); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(900); a1=await st(); if(a1.n>5&&a1.n<=400) break; }      /* a word that leaves few enough: the Atlas grows, and 'covered bridge' alone passed 400 in December 2026 */
    ok('few: a search that leaves a few hundred places or fewer shows every one as its own pin, zoomed right out',a1.n>5&&a1.n<=400&&a1.clus===0&&a1.pins>=Math.min(a1.n,5),JSON.stringify(a1));
    await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(900); const a2=await st();
    ok('few: clearing it brings the discs back',a2.clus>5,JSON.stringify(a2));
    // ---- a date that begins "before" or "by" gives no year, only a latest one (the owner, November 24, 2026: LiDAR finds dated
    // "before 1900–after 1946" were turning up in 1900 to 1915). Such a place answers "up to a year" and no range with a first year.
    const setF=(sel,v,ev)=>p.evaluate(a=>{ const n=document.querySelector(a[0]); n.value=a[1]; n.dispatchEvent(new Event(a[2],{bubbles:true})); },[sel,v,ev]);
    const bef=()=>p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent), by={}; D.sites.forEach(x=>{ by[x.id]=x; }); const v=window.__atlasNM.visible().filter(x=>by[x.id]).map(x=>String(by[x.id].years||'')); return {n:v.length,before:v.filter(t=>/^\s*(before|by)\b/i.test(t)).length,b1900:v.filter(t=>/^\s*before 1900/i.test(t)).length}; });
    await setF('#f-y0','1900','input'); await setF('#f-y1','1915','input'); await p.waitForTimeout(600); let bf=await bef();
    ok('before: 1900 to 1915 lists no place dated "before ..." or "by ..."',bf.n>100&&bf.before===0,JSON.stringify(bf));
    /* A month, "about" or a decade between the word and the year is the same kind of date ("before May 1906", "by about 1877",
       "before the 1920s", "by March 1935"), and one with no year after the word at all ("before the Revolution; restored after
       1928") gives no first year either: the full test run of December 25, 2026 found a store dated "before May 1906" listed
       under 1900 to 1915. So no range with a first year, whichever it is, lists a place whose date opens that way. */
    { const got=[]; for(const [a,z] of [[1850,1860],[1870,1880],[1900,1910],[1920,1929],[1930,1940]]){ await setF('#f-y0',String(a),'input'); await setF('#f-y1',String(z),'input'); await p.waitForTimeout(500); const r=await bef(); got.push(a+'-'+z+': '+r.before+' of '+r.n); }
      ok('before: no range with a first year lists a place whose date opens "before" or "by", whatever comes between the word and the year',got.every(t=>/: 0 of [1-9]\d\d/.test(t)),got.join('; '));
      await setF('#f-y0','','input'); await setF('#f-y1','1906','input'); await p.waitForTimeout(500);
      const m=await p.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent), by={}; D.sites.forEach(x=>{ by[x.id]=x; }); const want=D.sites.filter(x=>/^\s*(before|by)\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(1[5-9]\d\d)/i.test(String(x.years||''))&&+/(1[5-9]\d\d)/.exec(x.years)[1]<=1906).map(x=>x.id); const vis=new Set(window.__atlasNM.visible().map(x=>x.id)); return {want:want.length,shown:want.filter(i=>vis.has(i)).length}; });
      ok('before: "up to 1906" does list a place dated "before May 1906"',m.want>0&&m.shown===m.want,JSON.stringify(m)); }
    await setF('#f-y0','','input'); await setF('#f-y1','1900','input'); await p.waitForTimeout(600); bf=await bef();
    ok('before: "up to 1900" does list the places dated "before 1900"',bf.b1900>0,JSON.stringify(bf));
    await setF('#f-y1','1850','input'); await p.waitForTimeout(600); bf=await bef();
    ok('before: "up to 1850" does not',bf.n>100&&bf.b1900===0&&bf.before>0,JSON.stringify(bf));
    await p.click('#fclear'); await p.waitForTimeout(400);
    // ---- the bar of years: shut until asked for, one bar a span of years for whatever is listed, a tap narrows to that bar
    const yb=()=>p.evaluate(()=>{ const s=document.querySelector('#yrs'), b=document.querySelector('#yrs-btn'); const bars=s&&!s.hidden?[...s.querySelectorAll('.ybar')].map(x=>({n:+x.dataset.n,a:+x.dataset.a,z:+x.dataset.z,l:x.querySelector('.ylab').textContent,h:Math.round(x.querySelector('.yfill').getBoundingClientRect().height),on:x.getAttribute('aria-pressed')==='true'})):null;
      return {btn:!!b&&b.offsetParent!==null,pressed:b&&b.getAttribute('aria-expanded'),bars:bars,none:s&&!s.hidden?+(s.dataset.none||0):0,vis:window.__atlasNM.visible().length,cap:s&&!s.hidden?(s.querySelector('.ycap')||{}).textContent||'':'',w:s&&!s.hidden?Math.round(s.getBoundingClientRect().width):0,y:[document.querySelector('#f-y0').value,document.querySelector('#f-y1').value].join('-')}; });
    let y=await yb();
    ok('years: a small "Years" button by the count, and no chart until it is tapped',y.btn&&y.pressed==='false'&&y.bars===null,JSON.stringify(y).slice(0,120));
    await p.click('#yrs-btn'); await p.waitForTimeout(400); y=await yb();
    ok('years: tapped, the chart opens: with every place listed, a bar every 50 years, at most 14 of them, inside the screen',y.bars&&y.bars.length>=5&&y.bars.length<=14&&y.bars.every(b=>b.z-b.a===49)&&y.w<=390,JSON.stringify((y.bars||[]).map(b=>b.l)));
    ok('years: every listed place is in a bar or counted as having no year',y.bars.reduce((a,b)=>a+b.n,0)+y.none===y.vis&&y.none>0&&/no year/.test(y.cap),[y.bars.reduce((a,b)=>a+b.n,0),y.none,y.vis].join(' '));
    ok('years: the tallest bar is the fullest, and an empty span has no height',(()=>{ const m=y.bars.reduce((a,b)=>b.n>a.n?b:a); return m.h>=40&&y.bars.every(b=>b.h<=m.h)&&y.bars.filter(b=>b.n===0).every(b=>b.h===0); })());
    await p.fill('#q','carnegie'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(900); y=await yb();
    const step0=y.bars?y.bars[0].z-y.bars[0].a+1:0;
    ok('years: a search spanning a century or two is shown in finer bars, 25 years or a decade',y.bars&&y.bars.length>=3&&y.bars.length<=14&&(step0===25||step0===10),JSON.stringify((y.bars||[]).map(b=>b.l+':'+b.n)));
    const tall=y.bars.reduce((a,b)=>b.n>a.n?b:a), before=y.vis;
    await p.evaluate(a=>document.querySelector('#yrs .ybar[data-a="'+a+'"]').click(),tall.a); await p.waitForTimeout(700); y=await yb();
    ok('years: a tap on a bar narrows the list to its years, the same as typing them in Filters',y.vis===tall.n&&y.vis<before&&y.y===tall.a+'-'+tall.z,[y.vis,tall.n,y.y].join(' '));
    ok('years: and the bars then show that span more finely',y.bars&&y.bars.length>=2&&(y.bars[0].z-y.bars[0].a+1)<step0,JSON.stringify((y.bars||[]).map(b=>b.l+':'+b.n)));
    for(let k=0;k<2&&y.bars[0].z!==y.bars[0].a;k++){ const t2=y.bars.reduce((a,b)=>b.n>a.n?b:a); await p.evaluate(a=>document.querySelector('#yrs .ybar[data-a="'+a+'"]').click(),t2.a); await p.waitForTimeout(700); y=await yb(); }
    ok('years: tapping on down reaches single years, each with its count',y.bars&&y.bars.length<=12&&y.bars.every(b=>b.z===b.a)&&/^\d{4}$/.test(y.bars[0].l)&&y.bars.reduce((a,b)=>a+b.n,0)===y.vis,JSON.stringify((y.bars||[]).map(b=>b.l+':'+b.n)));
    await p.click('#yrs .yall'); await p.waitForTimeout(600); y=await yb();
    ok('years: "All years" takes the range off again and leaves the search',y.vis===before&&y.y==='-',[y.vis,before,y.y].join(' '));
    await p.waitForTimeout(400);
    ok('years: left open, that is kept for the next visit',await p.evaluate(()=>JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).ui.yrs===true));
    await p.click('#yrs-btn'); await p.waitForTimeout(500); y=await yb();
    ok('years: and tapped again it shuts',y.pressed==='false'&&y.bars===null&&await p.evaluate(()=>JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).ui.yrs===false));
    await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(400);
    ok('clear and few: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  // ---- the search box also goes to a spot: pasted coordinates, a Google Maps link, or a street, town or address looked up when asked
  // (the owner, November 23, 2026: find a street in Google Maps, copy the coordinates, paste them here and be taken there)
  { const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message)); const asked=[];
    await c.route(u=>!/^http:\/\/localhost/.test(u.href),r=>{ const u=r.request().url();
      if(/nominatim\.openstreetmap\.org\/search/.test(u)){ asked.push(u); const q=decodeURIComponent((u.match(/[?&]q=([^&]*)/)||[])[1]||'');
        return r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:JSON.stringify(/nowhere/.test(q)?[]:[{lat:'39.6321',lon:'-94.9441',display_name:'Lewis School Road, Wayne Township, Buchanan County, Missouri, 64484, United States',boundingbox:['39.6290','39.6350','-94.9460','-94.9420']},{lat:'38.9',lon:'-92.3',display_name:'Lewis Road, Boone County, Missouri, United States',boundingbox:['38.89','38.91','-92.31','-92.29']}])}); }
      return r.fulfill({status:204,body:''}); });
    await p.addInitScript(()=>{ try{ localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,home:{id:'alb',by:1}})); }catch(e){} });
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(700);
    const R=t=>p.evaluate(t=>{ const r=window.__atlasGo.read(t); return r?[+r.lat.toFixed(5),+r.lon.toFixed(5)].join(','):null; },t);
    ok('go to: plain coordinates are read',(await R('42.65508, -73.75792'))==='42.65508,-73.75792'&&(await R(' 42.65508 -73.75792 '))==='42.65508,-73.75792');
    ok('go to: with degree signs and letters, and a west longitude given without its minus',(await R('42.65508° N, 73.75792° W'))==='42.65508,-73.75792'&&(await R('42.65508, 73.75792'))==='42.65508,-73.75792');
    ok('go to: a Google Maps link, the place\'s own point before the camera\'s',(await R('https://www.google.com/maps/place/Some+Place/@42.6500,-73.7500,17z/data=!3m1!4b1!4m6!3m5!1s0x0:0x0!8m2!3d42.65508!4d-73.75792'))==='42.65508,-73.75792'&&(await R('https://www.google.com/maps/@42.65508,-73.75792,17z'))==='42.65508,-73.75792'&&(await R('https://maps.google.com/?q=42.65508,-73.75792'))==='42.65508,-73.75792');
    ok('go to: words, a year or a house number are not coordinates',(await R('mill'))===null&&(await R('1836'))===null&&(await R('12 Main Street'))===null&&(await R('fort 1812, 1814'))===null);
    const cen=()=>p.evaluate(()=>{ const m=window.__atlasMap, c=m.getCenter(); return {lat:c.lat,lon:c.lng,z:m.getZoom(),mark:document.querySelectorAll('.gomark').length,rows:[...document.querySelectorAll('#goto button')].map(b=>b.textContent.trim()),note:(document.querySelector('#goto .gonote')||{}).textContent||'',count:document.querySelector('#count').textContent,goto:!document.querySelector('#goto').hidden}; });
    const before=await cen();
    await p.fill('#q','42.65508, -73.75792'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(900); let g=await cen();
    ok('go to: pasting coordinates takes the map there, close in, with a mark on the spot',Math.abs(g.lat-42.65508)<0.002&&Math.abs(g.lon+73.75792)<0.002&&g.z>=15&&g.mark===1,JSON.stringify([g.lat.toFixed(4),g.lon.toFixed(4),g.z,g.mark]));
    ok('go to: coordinates do not empty the list of places',g.count===before.count,g.count);
    await p.click('.gomark',{force:true}).catch(()=>{}); await p.waitForTimeout(400);
    ok('go to: a tap on the mark opens the small box for that spot',await p.evaluate(()=>{ const n=document.querySelector('.leaflet-popup .ctx-ll, .ctxflat .ctx-ll'); return !!n&&n.textContent.trim()==='42.65508, -73.75792'; }));
    await p.evaluate(()=>window.__atlasMap.closePopup()); await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(400); g=await cen();
    ok('go to: clearing the box takes the mark away',g.mark===0&&!g.goto);
    await p.fill('#q','lewis school road'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(500); g=await cen();
    ok('go to: typing words offers to look them up on the map, and asks nobody until told to',g.goto&&g.rows.length===1&&/lewis school road/i.test(g.rows[0])&&asked.length===0,JSON.stringify([g.rows,asked.length]));
    await p.click('#goto button'); await p.waitForTimeout(700); g=await cen();
    ok('go to: one question is asked, and the answers are listed, shortened, with their source named',asked.length===1&&/countrycodes=us,ca/.test(asked[0])&&g.rows.length===2&&g.rows[0]==='Lewis School Road, Wayne Township, Buchanan County, Missouri'&&/OpenStreetMap/.test(g.note),JSON.stringify([asked.length,g.rows,g.note]));
    await p.click('#goto button'); await p.waitForTimeout(900); g=await cen();
    ok('go to: choosing an answer takes the map there with a mark',Math.abs(g.lat-39.6321)<0.003&&Math.abs(g.lon+94.9441)<0.003&&g.z>=14&&g.mark===1,JSON.stringify([g.lat.toFixed(4),g.lon.toFixed(4),g.z,g.mark]));
    await p.fill('#q','zzqx nowhere at all'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(400); await p.press('#q','Enter'); await p.waitForTimeout(700); g=await cen();
    ok('go to: Enter looks it up too when no place matches the words, and nothing found is said plainly',asked.length===2&&/Nothing found/.test(g.note),g.note);      // Enter with matches only puts the keyboard away (December 30, 2026; tools/search_test.js): "nowhere at all" alone is found in a write-up
    // ---- what a place page says of its brick (November 26, 2026): the colour beside the red-brick answer, and fire brick when a source says so
    { const W=o=>p.evaluate(o=>window.__atlasGo.brick(o),o);
      ok('brick: red brick as before',await W({bk:'y',bc:'r'})==='Red brick'&&await W({bk:'y'})==='Red brick'&&await W({bk:'s',bc:'r'})==='Some red brick');
      ok('brick: red with another colour',await W({bk:'s',bc:'m'})==='Some red brick, with brick of another colour',await W({bk:'s',bc:'m'}));
      ok('brick: buff, dark, glazed and painted brick are named, and are not red brick',await W({bk:'n',bc:'b'})==='Buff or yellow brick'&&await W({bk:'n',bc:'d'})==='Dark brick'&&await W({bk:'n',bc:'g'})==='Glazed brick'&&await W({bk:'n',bc:'p'})==='Painted brick',await W({bk:'n',bc:'b'}));
      ok('brick: walls that may be brick, where a picture cannot tell, say so',await W({bk:'n',bc:'u'})==='May be brick'&&await W({bk:'n',bc:'u',fb:1})==='May be brick · Fire brick',await W({bk:'n',bc:'u'}));
      ok('brick: no brick at all, or not looked at, says nothing',await W({bk:'n',bc:'x'})===''&&await W({bk:'n'})===''&&await W({})==='');
      ok('brick: fire brick is added when a source says so',await W({bk:'n',bc:'b',fb:1})==='Buff or yellow brick · Fire brick'&&await W({bk:'n',fb:1})==='Fire brick',await W({bk:'n',bc:'b',fb:1})); }
    // ---- a link to a place opens in the app (the owner, December 1, 2026): the app hands the place's id to the page
    { const r=await p.evaluate(()=>[typeof window.atlasOpen, window.atlasOpen&&window.atlasOpen('no-such-place-zz'), window.atlasOpen&&window.atlasOpen('joliet-iron-works'), location.hash]); await p.waitForTimeout(600);
      ok('atlasOpen(id) opens that place and says so; an id nobody has says no',r[0]==='function'&&r[1]===false&&r[2]===true&&(await p.evaluate(()=>location.hash))==='#joliet-iron-works'&&(await p.evaluate(()=>!!document.querySelector('#v-detail')&&document.querySelector('#v-detail').offsetParent!==null)),JSON.stringify(r));
      await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.waitForTimeout(400); }
    // ---- a flame at the top of a place that burned (the owner, December 5, 2026: "a flame icon if the building has been burned and rebuilt")
    { const W=o=>p.evaluate(o=>window.__atlasGo.fire(o),o), Sb=o=>p.evaluate(o=>window.__atlasGo.sub(o),o);
      ok('fire: burned and rebuilt',await W({fi:[[1871,'r']]})==='\u{1F525} Burned 1871, rebuilt',await W({fi:[[1871,'r']]}));
      ok('fire: burned twice and rebuilt',await W({fi:[[1871,'r'],[1904,'r']]})==='\u{1F525} Burned 1871 and 1904, rebuilt',await W({fi:[[1871,'r'],[1904,'r']]}));
      ok('fire: damaged, an earlier building, a ruin: each in its own words',await W({fi:[[1904,'d']]})==='\u{1F525} Fire 1904'&&await W({fi:[[1880,'p']]})==='\u{1F525} Earlier building burned 1880'&&await W({fi:[[1936,'u']]})==='\u{1F525} Burned 1936',[await W({fi:[[1904,'d']]}),await W({fi:[[1880,'p']]}),await W({fi:[[1936,'u']]})]);
      ok('fire: two kinds, one flame',await W({fi:[[1871,'r'],[1904,'d']]})==='\u{1F525} Burned 1871, rebuilt; fire 1904',await W({fi:[[1871,'r'],[1904,'d']]}));
      // a fire dated only roughly, or not at all, or with nothing said of what came of it (December 23, 2026)
      ok('fire: about a year',await W({fi:[[1871,'r',1]]})==='\u{1F525} Burned about 1871, rebuilt',await W({fi:[[1871,'r',1]]}));
      ok('fire: a rough year beside an exact one',await W({fi:[[1871,'r',1],[1904,'r']]})==='\u{1F525} Burned about 1871 and 1904, rebuilt',await W({fi:[[1871,'r',1],[1904,'r']]}));
      ok('fire: no date given (carried apart, as letters): the words without a year',await W({fu:'r'})==='\u{1F525} Burned, rebuilt'&&await W({fu:'d'})==='\u{1F525} Fire'&&await W({fu:'u'})==='\u{1F525} Burned'&&await W({fu:'p'})==='\u{1F525} Earlier building burned'&&await W({fu:'b'})==='\u{1F525} Fire',[await W({fu:'r'}),await W({fu:'d'}),await W({fu:'u'}),await W({fu:'p'})]);
      ok('fire: burned, with nothing said of what came of it, reads as a fire and its year',await W({fi:[[1890,'b']]})==='\u{1F525} Fire 1890'&&await W({fi:[[1890,'b',1]]})==='\u{1F525} Fire about 1890'&&await W({fi:[[1890,'b'],[1904,'d']]})==='\u{1F525} Fire 1890 and 1904',[await W({fi:[[1890,'b']]}),await W({fi:[[1890,'b'],[1904,'d']]})]);
      ok('fire: a dated fire and an undated one of the same kind: the date is given',await W({fi:[[1904,'r']],fu:'r'})==='\u{1F525} Burned 1904, rebuilt',await W({fi:[[1904,'r']],fu:'r'}));
      ok('fire: an undated fire of one kind beside a dated one of another',await W({fi:[[1904,'d']],fu:'r'})==='\u{1F525} Burned, rebuilt; fire 1904',await W({fi:[[1904,'d']],fu:'r'}));
      ok('fire: no fire on file, or a letter this copy does not know, says nothing',await W({})===''&&await W({fi:[]})===''&&await W({fi:[[1900,'z']]})==='');
      ok('fire: it stands in the line under the name, after the brick',await Sb({name2:'Old Hall',town:'Troy',years:'1871\u20131873',bk:'y',fi:[[1871,'r']]})==='Old Hall \u00b7 Troy \u00b7 1871\u20131873 \u00b7 Red brick \u00b7 \u{1F525} Burned 1871, rebuilt',await Sb({name2:'Old Hall',town:'Troy',years:'1871\u20131873',bk:'y',fi:[[1871,'r']]}));
      ok('fire: a place with none has the line it always had',await Sb({name2:'Old Hall',town:'Troy',years:'1890',bk:'y'})==='Old Hall \u00b7 Troy \u00b7 1890 \u00b7 Red brick'); }
    // ---- "Legos" (November 27, 2026): the peg blocks under the eaves (mutules, guttae) and the grooved blocks (triglyphs)
    { const W=o=>p.evaluate(o=>window.__atlasGo.lego(o),o);
      ok('legos: the count of pegs on a block is said with them, when it is known',await W({lg:'p',ln:'2x7'})==='Legos (mutules with pegs, 2 rows of 7)'&&await W({lg:'h',ln:'3x6',tg:1})==='Legos with holes (mutules, 3 rows of 6) · Triglyphs'&&await W({lg:'p'})==='Legos (mutules with pegs)'&&await W({lg:'y',ln:'1x6'})==='Legos (mutules, 1 row of 6)',await W({lg:'p',ln:'2x7'}));
      ok('legos: pegs, holes and a yes of unseen kind are named in the owner\'s word with the proper one after it',await W({lg:'p'})==='Legos (mutules with pegs)'&&await W({lg:'h'})==='Legos with holes (mutules)'&&await W({lg:'y'})==='Legos (mutules)',await W({lg:'h'}));
      ok('legos: triglyphs are added, or stand alone',await W({lg:'p',tg:1})==='Legos (mutules with pegs) · Triglyphs'&&await W({tg:1})==='Triglyphs');
      ok('legos: none, or not looked at, says nothing',await W({lg:'n'})===''&&await W({})==='');
      await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(400);      // the check before this one leaves words in the search box
      const want=await p.evaluate(()=>JSON.parse(document.getElementById('d-sites').textContent).sites.filter(x=>x.lg==='p'||x.lg==='h'||x.lg==='y'||x.tg).length);
      await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
      const chip=await p.evaluate(()=>{ const c=[...document.querySelectorAll('#filters .chip')].find(b=>/^Legos/.test(b.textContent)); if(!c) return null; const all=[...c.parentNode.children].map(x=>x.textContent); c.click(); return {after:all[all.indexOf(c.textContent)-1]}; }); await p.waitForTimeout(350);
      const got=await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0]);
      ok('legos: the filter sits beside Red brick among the quick picks and lists the places marked, and only those',!!chip&&/Red brick/.test(chip.after)&&want>=3&&got===want,JSON.stringify(chip)+' '+got+' listed, '+want+' marked');
      await p.fill('#q','mutules'); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(400);
      ok('legos: the proper name finds them in the search box too',await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0])>=1); await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); }
    // ---- architects (the owner, November 27, 2026): tap a building's architect and see the others by the same hand
    { await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur()); await p.evaluate(()=>{ const c=[...document.querySelectorAll('#filters .chip')].find(b=>/^Legos/.test(b.textContent)); if(c&&c.getAttribute('aria-pressed')==='true') c.click(); const f=document.querySelector('#filters'); if(f&&f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(300);
      const pick=await p.evaluate(()=>{ const S=JSON.parse(document.getElementById('d-sites').textContent).sites, n={}; S.forEach(s=>(s.ar||[]).concat(s.bb||[]).forEach(x=>{ n[x]=(n[x]||0)+1; }));
        const name=Object.keys(n).sort((a,b)=>n[b]-n[a])[0], one=Object.keys(n).find(k=>n[k]===1); return {name:name,n:n[name],id:S.find(s=>(s.ar||[]).includes(name)).id,one:one,oneId:S.find(s=>(s.ar||[]).includes(one)).id,total:S.length}; });
      ok('architects: the place data names them, and some are on several places',!!pick.name&&pick.n>=5,JSON.stringify(pick));
      await p.goto(url+'#'+pick.id); await p.reload(); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(900);
      const line=await p.evaluate(()=>{ const l=[...document.querySelectorAll('#v-detail .archline')].find(x=>/^Architect/.test(x.textContent))||document.querySelector('#v-detail .archline');      /* the line about when it was built has the same look and may come first (it did on December 7, 2026, once the place picked here got a date) */
        return l?{t:l.textContent,btn:[...l.querySelectorAll('button')].map(b=>b.textContent)}:null; });
      ok('architects: the place page says who, and how many more of theirs are on the Atlas',!!line&&/^Architect: /.test(line.t)&&line.btn.includes(pick.name)&&new RegExp((pick.n-1)+' more on the Atlas').test(line.t),JSON.stringify(line));
      await p.evaluate(n=>{ [...document.querySelectorAll('#v-detail .archline button')].find(b=>b.textContent===n).click(); },pick.name); await p.waitForTimeout(500);
      const got=await p.evaluate(()=>({n:+document.querySelector('#count').textContent.split(' ')[0],chip:(document.querySelector('#linechip')||{}).textContent||'',list:!!document.querySelector('#list li'),detail:(document.querySelector('#v-detail')||{}).hidden}));
      ok('architects: a tap lists that name\'s places, all of them and only them, and says whose they are',got.n===pick.n&&got.chip.indexOf('By '+pick.name)>=0&&got.list,JSON.stringify(got));
      await p.evaluate(()=>document.querySelector('#linechip button.x').click()); await p.waitForTimeout(400);
      ok('architects: the ✕ beside the name brings every place back',await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0])===pick.total||await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0])>pick.n*50);
      await p.fill('#q',pick.name); await p.evaluate(()=>document.querySelector('#q').blur()); await p.waitForTimeout(450);
      ok('architects: the name finds them in the search box too',await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0])>=pick.n); await p.fill('#q',''); await p.evaluate(()=>document.querySelector('#q').blur());
      await p.goto(url+'#'+pick.oneId); await p.reload(); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(900);
      const solo=await p.evaluate(()=>{ const l=document.querySelector('#v-detail .archline'); return l?{t:l.textContent,btn:l.querySelectorAll('button').length}:null; });
      ok('architects: a name on one place only is plain words, not a button to a list of one',!!solo&&solo.t.indexOf(pick.one)>=0&&solo.btn===0&&!/more on the Atlas/.test(solo.t),JSON.stringify(solo)); }
    // ---- the words cut on a building (the owner, November 28, 2026): shown as cut, sorted by the stone's own word, and a tap lists the others
    { await p.goto(url); await p.reload(); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(700);
      const pick=await p.evaluate(()=>{ const S=JSON.parse(document.getElementById('d-sites').textContent).sites.filter(s=>s.sx), n={}; S.forEach(s=>{ n[s.sk]=(n[s.sk]||0)+1; });
        const k=Object.keys(n).sort((a,b)=>n[b]-n[a])[0], s=S.find(x=>x.sk===k); return {k:k,n:n[k],id:s.id,words:s.sx,all:S.length}; });
      ok('stones: the place data holds the words and their kind',pick.all>=10&&pick.n>=2&&!!pick.k,JSON.stringify(pick));
      await p.goto(url+'#'+pick.id); await p.reload(); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(900);
      const line=await p.evaluate(()=>{ const l=document.querySelector('#v-detail .stoneline'); return l?{t:l.textContent,btn:[...l.querySelectorAll('button')].map(b=>b.textContent)}:null; });
      ok('stones: the place page gives the words as cut, and their kind',!!line&&/^On the building: /.test(line.t)&&line.t.indexOf(pick.words)>=0&&line.btn.length===1,JSON.stringify(line));
      await p.evaluate(()=>document.querySelector('#v-detail .stoneline button').click()); await p.waitForTimeout(500);
      const got=await p.evaluate(()=>({n:+document.querySelector('#count').textContent.split(' ')[0],chip:(document.querySelector('#linechip')||{}).textContent||''}));
      ok('stones: a tap on the kind lists the places whose stone says the same, and says so',got.n===pick.n&&/^Says: /.test(got.chip),JSON.stringify(got));
      await p.evaluate(()=>document.querySelector('#linechip button.x').click()); await p.waitForTimeout(400);
      await p.evaluate(()=>{ const f=document.querySelector('#filters'); if(f&&!f.open) document.querySelector('#filt-btn').click(); }); await p.waitForTimeout(200);
      await p.evaluate(()=>{ [...document.querySelectorAll('#filters .chip')].find(b=>/^Words on the building/.test(b.textContent)).click(); }); await p.waitForTimeout(350);
      ok('stones: "Words on the building" under More filters lists every place that has them',await p.evaluate(()=>+document.querySelector('#count').textContent.split(' ')[0])===pick.all);
      await p.evaluate(()=>{ [...document.querySelectorAll('#filters .chip')].find(b=>/^Words on the building/.test(b.textContent)).click(); document.querySelector('#filt-btn').click(); });
      const W=o=>p.evaluate(o=>window.__atlasGo.stoneNote(o),o);
      ok('stones: a year on the stone that the write-up does not give is said, both ways round',/1887/.test(await W({sy:1887,sd:1,years:'1890–1892'}))&&/1890–1892/.test(await W({sy:1887,sd:1,years:'1890–1892'}))&&await W({sy:1892,years:'1890–1892'})==='',await W({sy:1887,sd:1,years:'1890–1892'})); }
    ok('go to: no script errors',errs.length===0,errs.join(' | ').slice(0,200)); await c.close(); }
  await b.close(); console.log(fails.length?('\n'+fails.length+' FAILED'):'\nplaces header test passed'); process.exit(fails.length?1:0);
})();
