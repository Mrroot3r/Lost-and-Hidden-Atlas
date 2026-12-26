// The best places stand out from far off (the owner, December 25, 2026: "we could have the 5 and 4 stars be bigger when zoomed out,
// but still show everything. Because I want to show off how impressive the atlas is by having lots of icons").
// With "Pins as one picture" on and the pins as icons (how the map comes):
//   - where the pins have become dots (from the 50-mile view out, iconFrom), a place with 4 or 5 stars is still drawn as the icon of
//     its kind, larger than a dot, a 5 larger than a 4, and over the dots. Every other place is drawn as before: nothing is hidden.
//   - where the numbered bubbles have taken over (from the 100-mile view out, dotsFrom), a 5 keeps a pin of its own beside the
//     bubbles, on the rim of one it would lie under; a 4 does too from the distance set in Settings (starFar), which starts at none
//   - close in, where every pin is an icon already, nothing is larger than anything else
//   - Settings, in the fold of pins and bubbles: how large they are drawn (starOut, 0 for not at all) and starFar
//   node tools/starpins_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing starLift(), pinsPicture(), clusterPlan() or the two settings.
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+String(extra).slice(0,300)+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const errs=[];
  const c=await b.newContext({viewport:{width:412,height:915},hasTouch:true,isMobile:true}), p=await c.newPage(); p.on('pageerror',e=>errs.push(e.message));
  await p.goto(url); await p.waitForFunction(()=>window.__atlasMap&&window.__atlasGo&&window.__atlasNM&&window.__atlasDots); await p.waitForTimeout(900);
  const view=async(la,lo,z)=>{ await p.evaluate(a=>window.__atlasMap.setView([a[0],a[1]],a[2],{animate:false}),[la,lo,z]); await p.waitForTimeout(1100); };
  const pref=async(k,v)=>{ await p.evaluate(([k,v])=>window.__atlasNM.setPref(k,v),[k,v]); await p.waitForTimeout(700); };
  // what the picture drew: every painted pin, in the order painted, with how large it was lifted (0: drawn as the rest)
  const st=()=>p.evaluate(()=>{ const d=window.__atlasDots(), B={}; window.__atlasNM.sites().forEach(s=>{ B[s.id]=s; }); const r=window.__atlasMap.getContainer().getBoundingClientRect();
    const all=d.pts.map((q,i)=>({i:i,id:q[0],x:q[1],y:q[2],big:q[3]||0,sr:(B[q[0]]||{}).sr||0})), P=all.filter(q=>q.x>=0&&q.x<=r.width&&q.y>=0&&q.y<=r.height);
    const bigs=P.filter(q=>q.big>0), low=P.filter(q=>!q.big);
    return {look:d.look,discs:d.discs.length,discSum:d.discs.reduce((a,c)=>a+c.n,0),total:d.pts.length,n:P.length,all4:P.filter(q=>q.sr===4).length,big4:P.filter(q=>q.sr===4&&q.big>0).length,all5:P.filter(q=>q.sr===5).length,big5:P.filter(q=>q.sr===5&&q.big>0).length,
      bigLow:P.filter(q=>q.sr<4&&q.big>0).length,s4:Math.max(0,...P.filter(q=>q.sr===4).map(q=>q.big)),s5:Math.max(0,...P.filter(q=>q.sr===5).map(q=>q.big)),onTop:!bigs.length||!low.length||Math.min(...bigs.map(q=>q.i))>Math.max(...low.map(q=>q.i)),
      five:(P.find(q=>q.sr===5)||null),stamps:d.stamps,left:r.left,top:r.top,sites:window.__atlasNM.sites().length}; });
  const HUD=[41.75,-73.95];      /* the Hudson valley: Bannerman's Castle, a 5, is at 41.455, -73.989 */

  // ---- 1. where the pins are dots ----
  await view(HUD[0],HUD[1],7); let s=await st();
  ok('at the 50-mile view the pins are dots and there are no bubbles',s.look==='dot'&&s.discs===0&&s.n>500,JSON.stringify([s.look,s.discs,s.n]));
  ok('every 4 and 5 in view is drawn larger, as an icon, and no other place is',s.all4>20&&s.big4===s.all4&&s.all5>=1&&s.big5===s.all5&&s.bigLow===0,JSON.stringify([s.all4,s.big4,s.all5,s.big5,s.bigLow]));
  ok('a 5 is larger than a 4, and a 4 is larger than a dot',s.s5>s.s4&&s.s4>=12&&s.s5<=40,s.s4+' and '+s.s5+' pixels');
  ok('they are painted over the dots',s.onTop===true);
  ok('nothing is hidden to make room: the picture still holds every place',s.n>3000||s.total>3000,s.n+' in view, '+s.total+' in the picture');
  const px=await p.evaluate(f=>{ const d=window.__atlasDots(); return f?d.alphaAt(f.x,f.y):-1; },s.five);
  ok('the 5 is painted where it stands',px>200,px);
  ok('the stamps the picture is made from stay few',s.stamps>0&&s.stamps<400,s.stamps);

  // ---- 2. close in, every pin is an icon and none is larger ----
  await view(41.455,-73.989,11); s=await st();
  ok('close in, where every pin is an icon, none is lifted',s.look==='icon'&&s.n>=1&&s.big4+s.big5+s.bigLow===0,JSON.stringify([s.look,s.n,s.big4,s.big5]));

  // ---- 3. where the bubbles have taken over ----
  await view(HUD[0],HUD[1],6); s=await st();
  const five6=s.five;
  ok('at the 100-mile view the bubbles stand in for the places',s.discs>5&&s.discSum>1000,JSON.stringify([s.discs,s.discSum]));
  ok('a 5 keeps a pin of its own beside the bubbles, drawn large',!!five6&&five6.big>0&&s.big5===s.all5,JSON.stringify(five6));
  const clear=await p.evaluate(f=>{ if(!f) return null; const d=window.__atlasDots(); return d.discs.map(q=>Math.round(Math.hypot(q.x-f.x,q.y-f.y)-q.r)).sort((a,b)=>a-b)[0]; },five6);
  ok('and it is not under a bubble: its middle is at the rim or outside',clear!==null&&clear>=0,clear);
  const four0=s.all4;
  await pref('starFar',6); s=await st();
  ok('a 4 leaves the bubbles too once Settings says from how far (none to begin with)',s.all4>four0+10&&s.big4===s.all4,four0+' then '+s.all4);
  await pref('starFar',0);

  // ---- 4. everything is still counted: bubbles and pins together are every place ----
  await view(45,-100,3); s=await st();
  ok('seen from farthest out, the bubbles and the pins together are every place of the Atlas',s.total+s.discSum===s.sites,(s.total+s.discSum)+' of '+s.sites);

  // ---- 5. a tap on one opens it ----
  await view(HUD[0],HUD[1],6); s=await st();
  if(s.five){ await p.touchscreen.tap(s.left+s.five.x,s.top+s.five.y); await p.waitForTimeout(900); }
  const opened=await p.evaluate(()=>location.hash.replace('#',''));
  ok('a tap on a 5 beside the bubbles opens that place',!!s.five&&opened===s.five.id,opened+' for '+(s.five&&s.five.id));
  await p.evaluate(()=>window.__atlasDotsTest.shut()); await p.waitForTimeout(500);

  // ---- 6. the settings ----
  await view(HUD[0],HUD[1],7);
  await pref('starOut',0); s=await st();
  ok('Settings: switched off, a 4 and a 5 are drawn like the rest',s.big4+s.big5===0&&s.all4>20,JSON.stringify([s.big4,s.big5,s.all4]));
  await view(HUD[0],HUD[1],6); s=await st();
  ok('Settings: and a 5 is back inside its bubble',s.all5===0||s.big5===0,JSON.stringify([s.all5,s.big5]));
  await pref('starOut',130); await view(HUD[0],HUD[1],7); const big=await st(); await pref('starOut',100); const mid=await st();
  ok('Settings: how large they are drawn is a choice',big.s5>mid.s5&&big.s4>mid.s4,[mid.s4,mid.s5,big.s4,big.s5].join(', '));
  await p.click('#lb-opt'); await p.click('#sheet-set'); await p.waitForTimeout(300);
  await p.evaluate(()=>{ const f=document.querySelector('#set-dots-more'); if(f) f.open=true; }); await p.waitForTimeout(200);
  const rows=await p.evaluate(()=>['starOut','starFar'].map(k=>{ const e=document.querySelector('#set-'+k); return e&&e.checkVisibility()?e.value+':'+[...e.options].map(o=>o.textContent).join('/'):''; }));
  ok('Settings: both are in the fold of pins and bubbles, and start as larger icons, with only the 5s out of the bubbles',/^100:/.test(rows[0])&&/Not at all|Off/i.test(rows[0])&&/^0:/.test(rows[1])&&/5 stars/i.test(rows[1]),JSON.stringify(rows));
  ok('no script errors',errs.length===0,errs.join(' | '));
  console.log(fails.length?fails.length+' FAILED':'star pins test passed'); await b.close(); process.exit(fails.length?1:0);
})();
