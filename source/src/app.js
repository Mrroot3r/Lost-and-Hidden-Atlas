(function(){
'use strict';
/* ---------- data ---------- */
/* The places: the text of the page's d-sites block. On the hosted copy the block is empty in the page and a file beside the page
   fills it before this runs (data/sites.js: tools/make.py, tools/sitesjs.py; January 2, 2027). When that file did not arrive, which
   a dropped connection on a first visit can do, there is nothing to show but the reason and a way to try again. */
const D=(()=>{ const t=document.getElementById('d-sites').textContent; if(t) return JSON.parse(t);
  const b=document.createElement('div'), say=document.createElement('span'), go=document.createElement('button'); b.id='nodata'; b.setAttribute('role','alert');
  say.textContent='The places did not load. Check the connection, then try again.'; go.type='button'; go.className='btn sm pri'; go.textContent='Reload'; go.onclick=()=>location.reload();
  b.append(say,go); document.body.append(b); throw new Error('The places did not load (data/sites.js).'); })();
const BASE=D.sites, HUBS=D.hubs;
let TOPO=null;
/* AT is set by boot.js when this runs inside the Android app; NATIVE means the phone's recorder is available too */
const AT=window.ATLAS||null, NATIVE=!!(AT&&AT.native);
const HOSTED=!document.getElementById('d-topo');   /* hosted copy: old maps, lines and leads are separate files fetched when needed */
/* ---------- a place in two parts (January 2027) ----------
   The page held every place whole and was 62 MB: a visit fetched and read all of it before anything showed (the owner, January 1,
   2027: "if I'm clicking a link to a direct place, it should load really fast ... I want the first experience to be better too").
   The page now carries, for every place, what the map, the list, the filters and the sorting read. The write-up (story, look,
   hook, accn), the sources (links), the pin note (pn) and the full records of its old map (tm) and its build dates (bd) are in
   data/p/, in 256 files by a sum of the place's id (pbOf, the same sum as pb_of in tools/make.py), each named with a stamp of
   its content; D.pb is the 256 stamps, eight letters each. A place not yet whole is in PART.
   - A place is fetched when it is opened: select() waits for need(s). Everything that shows a place page therefore sees it whole.
   - Words typed in the search box are looked for in names and towns at once and in the write-ups as they come: the first words
     typed start fetching all 256 files (wantAll), six at a time, and the list is drawn again as they arrive.
   - The Android app has every file on the phone and reads them all a few seconds after it starts.
   - Saving ground for offline fetches them all too, so the write-ups are kept with the maps (sw.js keeps data/p/).
   - A place added by the reader, and a place outside the Atlas's rule (data/off/), was never split: it is whole.
   A page without D.pb (an older build, or a copy that still holds every place whole) works as before: nothing is in PART. */
const PB=typeof D.pb==='string'&&D.pb.length===2048?D.pb:'';
const PART=new WeakSet(PB?BASE:[]), BASEID=new Map(), DET={have:new Set(),wait:new Map(),all:null,fail:0,want:0,step:null};
BASE.forEach(s=>BASEID.set(s.id,s));      /* every place of the Atlas by its id: the write-ups are merged through it, and byId() looks a place up in it */
function pbOf(id){ let h=0x811c9dc5; for(let i=0;i<id.length;i++){ h^=id.charCodeAt(i); h=Math.imul(h,0x01000193); } return ('0'+((h>>>0)&255).toString(16)).slice(-2); }
const whole=s=>!s||!PART.has(s);
function detMerge(j){ for(const id in j){ const s=BASEID.get(id); if(s&&PART.has(s)){ Object.assign(s,j[id]); PART.delete(s); HAY.delete(id); } } }
function detFetch(b){ if(DET.have.has(b)) return Promise.resolve(); let p=DET.wait.get(b); if(p) return p;
  const path='data/p/'+b+'-'+PB.substr(parseInt(b,16)*8,8)+'.json';
  p=(AT?AT.fetch(path):fetch(path)).then(r=>{ if(!r.ok) throw new Error('HTTP '+r.status); return r.json(); }).then(j=>{ detMerge(j); DET.have.add(b); DET.wait.delete(b); if(DET.step) DET.step(); },e=>{ DET.wait.delete(b); throw e; });
  DET.wait.set(b,p); return p; }
function need(s){ return whole(s)?Promise.resolve(s):detFetch(pbOf(s.id)).then(()=>s); }
function needAll(){ if(!PB||DET.have.size>=256) return Promise.resolve(); if(DET.all) return DET.all; let k=0;
  const run=()=>k<256?detFetch(('0'+(k++).toString(16)).slice(-2)).then(null,()=>{ DET.fail++; }).then(run):null;
  DET.all=Promise.all([0,1,2,3,4,5].map(run)).then(()=>{ DET.all=null; if(DET.fail){ DET.fail=0; throw new Error('some of the write-ups could not be fetched'); } }); return DET.all; }
const VQ=D.v?'?v='+D.v:'';
/* The old maps' shelves (January 2027; tools/topo_shelf.py says how a picture gets there). The pictures were two thirds of the published
   site, which had passed the 1 GB GitHub allows, so they live in a few repositories of their own, each with a site. A place whose
   picture a shelf holds carries the shelf's number (tm.s), and the page's data gives the shelves' address once (tsh, {n} for the
   number). Any other place's picture is in the Atlas's own topo/ folder, as before. Test: tools/shelfpage_test.js. */
const TSH=typeof D.tsh==='string'&&D.tsh.indexOf('{n}')>=0?D.tsh:'';
const topoAt=s=>s&&s.tm&&s.tm.s&&TSH?TSH.replace('{n}',s.tm.s):'';      /* the address of the shelf that holds this place's old map; '' for the Atlas's own folder */
const topoImg=s=>{ if(!s||!s.tm) return null; if(HOSTED) return topoAt(s)+'topo/'+s.id+'.webp'+(s.tm.v?'?'+s.tm.v:''); if(!TOPO){ try{TOPO=JSON.parse(document.getElementById('d-topo').textContent);}catch(e){TOPO={};} } return TOPO[s.id]?'data:image/webp;base64,'+TOPO[s.id]:null; };
/* the address of a place's old map; in the app it is fetched once and then kept on the phone, so this is a promise */
function topoSrc(s){ if(!s||!s.tm) return Promise.resolve(null); if(AT) return AT.topo(s.id,s.tm.v,topoAt(s)).catch(()=>null); return Promise.resolve(topoImg(s)); }
function topoWarm(list){ if(!HOSTED) return; list.forEach(x=>{ if(AT){ topoSrc(x); return; } const u=topoImg(x); if(u) fetch(u).catch(()=>{}); }); }

/* The kinds of place. This line is the one list: tools/check.py and tools/export.py read the codes, names and colours from it.
   What belongs in each kind is set out for research sessions in GUIDE.md section 4. */
const CAT={amuse:['Amusement & trolley parks','#d6338a'],hotel:['Hotels & resorts','#c8322b'],tavern:['Taverns, inns & stage stops','#c6a212'],canal:['Canal works','#2f8fd0'],rail:['Railroads & trolleys','#4b4f54'],industry:['Factories, works, brick & ice','#b4691f'],furnace:['Iron furnaces & forges','#ea4e18'],mill:['Mills','#1871fa'],mine:['Mines & quarries','#4a3802'],brewery:['Breweries & distilleries','#d0a481'],worship:['Places of worship','#9b1b45'],synagogue:['Synagogues','#8345df'],burial:['Burial grounds','#6b4fa0'],town:['Ghost, drowned & historic towns','#2e9e4a'],civic:['Civic & downtown buildings','#5c6bc0'],library:['Libraries','#84b4fc'],gov:['Courthouses & town halls','#0c7884'],fire:['Fire stations','#ea2e58'],jail:['Jails & lockups','#727890'],post:['Post offices','#012ecc'],school:['Schools & colleges','#9c78fc'],theatre:['Theatres & opera houses','#fc6c84'],lodge:['Lodges & fraternal halls','#6c0078'],bank:['Banks','#54e4d8'],shop:['Shops & commercial buildings','#763b09'],fort:['Forts & depots','#7a6a1e'],water:['Water works & buried creeks','#19a3b3'],inst:['Hospitals & institutions','#1f4e79'],park:['Parks & gardens','#0c6018'],light:['Lighthouses','#f08a24'],landmark:['Other houses & landmarks','#f2b705'],house:['Houses','#fcb4a8'],mansion:['Mansions & estates','#b484a8'],bridge:['Bridges','#f0a8fc'],cbridge:['Covered bridges','#c76270'],barn:['Barns','#964e3c'],farm:['Farms & ranches','#8eb086'],tower:['Fire towers & lookouts','#90d83c'],rock:['Rocks, caves & waterfalls','#8c8a70'],curio:['Curiosities & relics','#8db600'],lidar:['LiDAR finds, unverified','#00a88f']};
const ST={ruins:'Ruins you can see',traces:'Traces: grades, piers, earthworks',standing:'Still standing',marker:'Marker only',gone:'Nothing visible',water:'Under water'};
const STS={ruins:'Ruins',traces:'Traces',standing:'Standing',marker:'Marker only',gone:'Nothing visible',water:'Under water'};
const STRANK={standing:0,ruins:1,traces:2,marker:3,gone:4,water:5};      /* "Most to see": a building still standing has the most left (the owner, November 28, 2026; ruins came first until then) */
const PREC={exact:['Pin on the spot','On the structure or marker itself, within about 30 m.',30],site:['Pin within the site','Inside the documented footprint, within about 150 m.',150],area:['Pin approximate','Right vicinity, but the exact spot is not established. Scout it with the old map and LiDAR first.',500]};
/* How you get to see it. 'open' is a place you go into, at set times: a museum, a house shown by tour, a working inn or shop, a church that opens.
   tools/check.py and tools/export.py read this list from here. */
const ACC={public:'Public land or street',open:'Open to visitors, check hours',view:'View from the public way',ask:'Ask permission first',permit:'Permit required',boat:'On the water'};
const EFF={drive:'Drive-up',walk:'Short walk',hike:'Hike',boat:'Boat or shore view'};
const MY={'':'Not started',todo:'Want to scout',scouted:'Scouted online',asked:'Asked the owner',ok:'Have permission',visited:'Visited',filmed:'Filmed',skip:'Skip'};
/* states, their regions and start cities come from tools/states.py, so a new area needs no change here */
const STATES=D.states||[], REG={}, REG_STATE={}, STATE={other:'this area'};
STATES.forEach(st=>{ STATE[st.k]=st.name; st.regions.forEach(r=>{ REG[r[0]]=r[1]; REG_STATE[r[0]]=st.k; }); });
const HOLLOW={gone:1,marker:1,water:1};
const LOCAL=location.protocol==='file:';

/* ---------- helpers ---------- */
const $=(s,r)=>(r||document).querySelector(s);
function el(tag,a){
  const n=document.createElement(tag); let i=1;
  if(a&&typeof a==='object'&&!(a instanceof Node)&&!Array.isArray(a)){
    for(const k in a){ const v=a[k]; if(v==null||v===false) continue;
      if(k==='class') n.className=v; else if(k==='text') n.textContent=v;
      else if(k.slice(0,2)==='on') n.addEventListener(k.slice(2),v);
      else if(k==='style') n.style.cssText=v;
      else if(typeof v!=='string'&&k in n) n[k]=v;
      else n.setAttribute(k,v===true?'':v); }
    i=2; }
  for(;i<arguments.length;i++){ const c=arguments[i]; if(c==null||c===false) continue;
    if(Array.isArray(c)) c.forEach(x=>{ if(x!=null&&x!==false) n.append(x); }); else n.append(c); }
  return n;
}
/* a link out of the Atlas. Only a web address is ever made into one: an address from a place list, a reader's own place or a
   backup file that begins any other way (javascript:, data:) becomes a link that goes nowhere */
const webUrl=u=>/^https?:\/\//i.test(String(u||'').trim())?String(u).trim():'#';
const ext=(href,text,cls)=>el('a',{href:webUrl(href),target:'_blank',rel:'noopener noreferrer',class:cls||'',text:text});
const rad=x=>x*Math.PI/180;
function hav(a,b,c,d){ const R=3958.8,dl=rad(c-a),dn=rad(d-b),h=Math.sin(dl/2)**2+Math.cos(rad(a))*Math.cos(rad(c))*Math.sin(dn/2)**2; return 2*R*Math.asin(Math.sqrt(h)); }
const fmtMin=m=> m<60? m+' min' : Math.floor(m/60)+' h '+String(m%60).padStart(2,'0');
const ll=(p,n)=>p.lat.toFixed(n||5)+', '+p.lon.toFixed(n||5);
function copy(text,btn){ const done=()=>{ if(btn){ const t=btn.textContent; btn.textContent='Copied'; setTimeout(()=>btn.textContent=t,1200);} };
  try{ navigator.clipboard.writeText(text).then(done,()=>fallbackCopy(text,done)); }catch(e){ fallbackCopy(text,done); } }
function fallbackCopy(text,done){ const t=el('textarea',{style:'position:fixed;left:-999px;top:0'}); t.value=text; document.body.append(t); t.select(); try{document.execCommand('copy');done();}catch(e){} t.remove(); }
const debounce=(f,ms)=>{ let t; return function(){ const a=arguments; clearTimeout(t); t=setTimeout(()=>f.apply(null,a),ms); }; };

/* ---------- your saved data (this browser only) ---------- */
const LS='lost-hidden-atlas-v1';
/* ---- a diary of what the app did and why, for finding faults (the owner, December 5, 2026: "a proper debugging tool ... easier
   for you to fix stuff and me to test stuff") ----
   dlog(kind, words) adds a line: [seconds, kind, words]. The last DBG_MAX lines are kept, in a store of their own, so the reader's
   backup does not carry them and a full diary cannot crowd out the places. Nothing is ever sent anywhere: "Save debug report"
   under Guide packs the diary with the last walks into a file the reader hands over. tools/replay.js plays such a file back.
   Write a line where the app DECIDES something a person may later ask about ("why two pins?"), with the numbers it decided on. */
const DBG_LS='lost-hidden-atlas-dbg', DBG_MAX=1500;
let dbg=[], dbgT=0; try{ const j=JSON.parse(localStorage.getItem(DBG_LS)||'[]'); if(Array.isArray(j)) dbg=j.filter(x=>Array.isArray(x)&&x.length===3).slice(-DBG_MAX); }catch(e){}
function dbgSave(){ if(dbgT){ clearTimeout(dbgT); dbgT=0; } try{ localStorage.setItem(DBG_LS,JSON.stringify(dbg)); }catch(e){ try{ dbg.splice(0,Math.ceil(dbg.length/2)); localStorage.setItem(DBG_LS,JSON.stringify(dbg)); }catch(e2){} } }
function dlog(k,x){ try{ dbg.push([Math.round(Date.now()/1000),String(k),String(x).slice(0,400)]); if(dbg.length>DBG_MAX) dbg.splice(0,dbg.length-DBG_MAX); if(!dbgT) dbgT=setTimeout(dbgSave,4000); }catch(e){} }
window.addEventListener('error',e=>dlog('error',(e.message||'error')+' @ '+String(e.filename||'').split('/').pop()+':'+(e.lineno||0)));
window.addEventListener('unhandledrejection',e=>dlog('error','while waiting: '+String((e.reason&&e.reason.message)||e.reason).slice(0,240)));
document.addEventListener('visibilitychange',()=>{ dlog('app',document.hidden?'put in the background':'brought back'); if(document.hidden) dbgSave(); });
window.addEventListener('pagehide',dbgSave);
const U0=()=>({v:1,home:{id:'alb'},status:{},notes:{},moved:{},custom:[],trip:[],fav:[],mute:[],visits:{},saved:{},dtc:null,me:{},logs:[],last:null,ui:{base:'streets',year:'Latest',light:'nw',hist:true,histOp:0.8,sort:'stars',land:false,lots:false,leads:false,lines:{oldrail:false,canal:false,rail:false},split:0,yrs:false}});
let U=U0(), storeOK=true;
try{ const raw=localStorage.getItem(LS); if(raw){ const j=JSON.parse(raw); U=Object.assign(U0(),j); U.ui=Object.assign(U0().ui,j.ui||{}); U.ui.lines=Object.assign(U0().ui.lines,(j.ui||{}).lines||{}); if(U.ui.base==='lidar1') U.ui.base='lidar'; if(!U.me||typeof U.me!=='object') U.me={}; } }catch(e){ storeOK=false; }
/* The list opens with the most stars first (the owner, December 25, 2026: "Change it to most stars ... that'll show cool stuff. And if
   you're going to look for more obscure stuff, you can search"). Until then it opened nearest first, and every device has that word
   stored whether or not its reader chose it, so it is moved over once (ui.sortStars says it has been); a reader who then picks
   "Nearest first" keeps it, and so does one who had chosen any other order. Called again when a backup is restored. */
function sortMove(){ if(!U.ui.sortStars&&(!U.ui.sort||U.ui.sort==='time')) U.ui.sort='stars'; U.ui.sortStars=1; }
sortMove();
/* ---- settings (the gear in the map options sheet). Stored in U.set; anything missing falls back to SET0. ---- */
const SET0={beta:false,sign:false,creditName:'',hideSpots:false,photoPins:true,rawTrack:false,blend:false,heat:false,heatFrom:6,pinchStand:true,dots:true,dotsFrom:6,dotsTiny:55,clusPx:40,pinLook:'icon',iconFrom:7,iconSize:22,starOut:100,starFar:0,starNear:8,starTap:14,randLean:2,pinGrow:2,addMore:false,dbl:3,wikiPhotos:true,quietGone:true,hideGone:false,nativeLeads:false,offPlaces:false,buzzVanished:false,theme:'auto',themeL:'brick',themeD:'tomorrow',units:'mi',clock:'auto',trk:'#2563eb',open:'last',start:'last',follow:true,autoPhotos:true,near:25,detail:'normal',buzz:true,trim:0,previews:true,autoBackup:true,kitBase:'topo',kitSign:'',cluster:true,tripStop:45};
const pref=k=>(U.set&&k in U.set)?U.set[k]:SET0[k];
const H12=()=>pref('clock')==='24'?false:pref('clock')==='12'?true:undefined;   /* undefined lets the phone's own setting decide */
const KM=()=>pref('units')==='km';
const fmtMi=(mi,dg)=>KM()?(mi*1.609344).toFixed(dg)+' km':(+mi).toFixed(dg)+' mi';            /* a distance measured in miles, shown in the chosen unit */
const miTxt=mi=>KM()?Math.round(mi*1.609344)+' km':mi+' mi';
const STEP=()=>({fine:2,normal:4,coarse:10})[pref('detail')]||4;                                 /* metres between saved track points */
/* Colour schemes: app.css has one block of colours for each. The reader chooses one light scheme and one dark scheme
   (themeL, themeD) and when each is used (theme: 'auto' lets the phone decide, 'light', 'dark'). To add a scheme: its
   block in app.css and a line here saying which kind it is; the two lists in Settings are made from this. */
const THEMES=[['brick','Brick and paper','l'],['slate','Slate and copper','l'],['survey','Survey green','l'],['daylight','Daylight, high contrast','l'],
  ['tomorrow','Tomorrow','d'],['oled','Tomorrow, true black (OLED)','d'],['morning','Tomorrow morning','d'],['blueprint','Blueprint night','d'],['black','Black and yellow, high contrast','d']];
const themeKind=k=>{ const t=THEMES.find(x=>x[0]===k); return t?t[2]:''; };
const DARKQ=window.matchMedia?window.matchMedia('(prefers-color-scheme: dark)'):null;
/* a build before November 18, 2026 kept one name in "theme" for mode and scheme together: split it once */
function themeMigrate(){ if(!U.set) return; if(U.set.trk==='#e11d74') delete U.set.trk;   /* the old pink is gone (November 18, 2026): back to the default */ const t=U.set.theme, k=themeKind(t); if(k==='l'){ U.set.themeL=t; U.set.theme='light'; } else if(k==='d'){ U.set.themeD=t; U.set.theme='dark'; } }
function themeNow(){ const m=pref('theme'), dark=m==='dark'||(m!=='light'&&!!(DARKQ&&DARKQ.matches));
  let k=dark?pref('themeD'):pref('themeL'); if(themeKind(k)!==(dark?'d':'l')) k=dark?'tomorrow':'brick'; return k; }
function applyTheme(){ themeMigrate(); const r=document.documentElement; r.setAttribute('data-theme',themeNow());
  try{ const m=document.querySelector('meta[name="theme-color"]'); if(m) m.setAttribute('content',getComputedStyle(r).getPropertyValue('--accent').trim()||'#a33a24'); }catch(e){} r.style.setProperty('--trk',pref('trk')); r.style.setProperty('--trk-ui',trkUI(r)); }
/* The track colour is also used on the panels (the Near arrow, the recording dot). Where it would not show against the
   panel, such as Black in a dark scheme, the text colour stands in. On the map the track keeps the colour chosen. */
function relLum(c){ let m=/^#([0-9a-f]{3}|[0-9a-f]{6})$/i.exec(String(c||'').trim()); if(!m) return null; let h=m[1]; if(h.length===3) h=h.replace(/./g,'$&$&');
  const v=[0,2,4].map(i=>parseInt(h.substr(i,2),16)/255).map(x=>x<=0.03928?x/12.92:Math.pow((x+0.055)/1.055,2.4)); return 0.2126*v[0]+0.7152*v[1]+0.0722*v[2]; }
function trkUI(r){ try{ const cs=getComputedStyle(r), t=pref('trk'), a=relLum(t), b=relLum(cs.getPropertyValue('--panel')); if(a==null||b==null) return t;
    return (Math.max(a,b)+0.05)/(Math.min(a,b)+0.05)<2?(cs.getPropertyValue('--ink').trim()||t):t; }catch(e){ return pref('trk'); } }
applyTheme();
if(DARKQ&&DARKQ.addEventListener) DARKQ.addEventListener('change',applyTheme);      /* the phone went to night mode, or back */
const save=debounce(()=>{ try{ localStorage.setItem(LS,JSON.stringify(U)); }catch(e){ storeOK=false; } },250);

/* No two pins for one place (the owner, November 21, 2026). A reader adds a place of their own, sends it in, and in time the
   public Atlas has it: their own copy would then sit on top of the public pin. So a place of the reader's own steps aside,
   kept but not shown, when a public place stands on the same spot: within 80 m of one marked "sent in by a reader", or within
   40 m of any public place once the reader has pressed Send for it (U.sent). "Show my copy" on the public place's page
   (U.keep) brings it back. The answer is worked out once and kept until the reader's places change.
   A pin made after the tip is not the pin the tip came from, and is shown (the owner's walk, December 6, 2026: he was near a place
   the Atlas had from a reader's tip of weeks before, and every pin he made there was hidden; the viewer, finding no
   pin for a photo, offered "Make a pin here" again, and each tap made one more pin nobody could see). When a pin was made is read
   from its id (pinMade); one whose id does not say steps aside as before. Two days of grace cover a tip dated the day it was sent. */
const pinMade=id=>{ const m=/^my-([0-9a-z]{8})/.exec(String(id||'')), t=m?parseInt(m[1],36):NaN; return t>1704067200000&&t<Date.now()+864e5?t:NaN; };
const tipOld=(b,made)=>{ if(!(made>0)) return true; const t=Date.parse(b.tip); return !(t>0)||made<=t+2*864e5; };      /* could this pin be the one that place's tip came from? */
let twinKey=null, twinMap=new Map();
function twins(){ const C=U.custom||[], key=C.map(x=>x.id+':'+x.lat+','+x.lon+','+x.cat).join('|')+'#'+Object.keys(U.sent||{}).join()+'#'+Object.keys(U.keep||{}).join();
  if(key===twinKey) return twinMap; twinKey=key; twinMap=new Map();
  C.forEach(m=>{ if((U.keep||{})[m.id]) return; const best=nearPub(m,!!(U.sent||{})[m.id],pinMade(m.id)); if(best) twinMap.set(m.id,best.id); });
  return twinMap; }
/* the public place a pin at m would step aside for: the nearest within 80 m that came from a reader's tip (and, when the pin's age is
   given, a tip no older than the pin), or within 40 m of any public place once the pin was sent. For an odd find, only a public odd find. */
function nearPub(m,sent,made){ const k=Math.cos(m.lat*Math.PI/180), odd=m.cat==='curio'; let best=null, bd=1e9;
  /* An odd find (a pin the reader marked "Odd find": a statue by the door, a carved stone, a railing) is nearly always beside a building
     the Atlas has, and is not that building: it steps aside only for a public odd find (the owner, December 7, 2026: "I want to make it
     so odd finds automatically place anyways since they are often going right be around existing landmarks"). */
  for(const b of BASE){ if(odd&&b.cat!=='curio') continue; const dy=(b.lat-m.lat)*111320; if(dy>80||dy<-80) continue; const dx=(b.lon-m.lon)*111320*k; if(dx>80||dx<-80) continue; const d=Math.hypot(dx,dy);
    if(d<bd&&((b.tip&&d<=80&&tipOld(b,made))||(sent&&d<=40))){ bd=d; best=b; } }
  return best; }
const twinsOf=id=>{ const out=[]; twins().forEach((b,m)=>{ if(b===id) out.push(m); }); return out.map(m=>(U.custom||[]).find(x=>x.id===m)).filter(Boolean); };
/* Places outside the Atlas's rule (the owner, December 23, 2026: a standing building has to have been put up by 1945, and "I don't want to
   clutter the map with stuff people aren't interested in"; then: "maybe there could be a toggle for unfitting places ... still on the atlas, but
   they don't show up by default ... Make it a hard rule, but also make a toggle ... I would like to see ... what got filtered"). The places
   taken off (tools/off.py) are not in D.sites: they travel in a second file, data/off/<stamp>.json, which D.off names, as the Native American
   sites among the leads do. The Atlas asks for it only when a reader has switched "offPlaces" on under the gear; each of its places carries
   off, the reason (OFFWHY). Switched off, which is how it starts, none of them is fetched, drawn, listed or found by a search. */
const OFFWHY={late:'Put up after 1945, and none of the later kinds the Atlas keeps (fire towers, covered bridges, late buildings in an old style, abandoned places)',modern:'A modern building: the Atlas leaves modernist and brutalist buildings out',notwanted:'Not what the Atlas is for',nearmiss:'Close to what the Atlas is for, but an odd fit for its rule: kept here because it is still worth finding'};
let OFFS=null, BASEOFF=null;
const base=()=>pref('offPlaces')&&OFFS?(BASEOFF||(BASEOFF=BASE.concat(OFFS))):BASE;
function offMore(){ const x=D.off; if(!x||!pref('offPlaces')||OFFS||offMore.wait||Date.now()-(offMore.fail||0)<30000) return;
  const p='data/off/'+x.h+'.json';
  offMore.wait=(AT?AT.fetch(p):fetch(p+'?v='+x.h)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
    .then(j=>{ const have=new Set(BASE.map(s=>s.id)); OFFS=(j.sites||[]).filter(s=>s&&s.id&&OFFWHY[s.off]&&!have.has(s.id)); BASEOFF=null; offMore.wait=null; if(typeof refresh==='function'&&map) refresh(); })
    .catch(()=>{ offMore.wait=null; offMore.fail=Date.now(); if(!offMore.said){ offMore.said=true; banner('The places outside the rule could not load. Check your signal.',true,6000); } }); }
const sites=()=>{ const T=twins(), B=base(); return T.size?B.concat(U.custom.filter(x=>!T.has(x.id))):B.concat(U.custom); };
/* Ids that gave way to a fuller entry for the same place: {old id: new id} (was= in a place list). What a reader had saved
   against the old id (status, notes, a moved pin, visit reports, a trip stop, a field-log note's place) moves to the new one. */
const ALIAS=D.alias||{};
function aliasMigrate(){ let ch=false; Object.keys(ALIAS).forEach(o=>{ const n=ALIAS[o];
    ['status','notes','moved','visits'].forEach(k=>{ const m=U[k]; if(m&&Object.prototype.hasOwnProperty.call(m,o)){ if(!Object.prototype.hasOwnProperty.call(m,n)) m[n]=m[o]; delete m[o]; ch=true; } });
    ['trip','fav'].forEach(k=>{ if(Array.isArray(U[k])){ const i=U[k].indexOf(o); if(i>=0){ if(U[k].indexOf(n)<0) U[k][i]=n; else U[k].splice(i,1); ch=true; } } });
    (U.logs||[]).forEach(l=>(l.notes||[]).forEach(x=>{ if(x.pl===o){ x.pl=n; ch=true; } })); });
  if(ch) save(); }
aliasMigrate();
/* "Nothing to see": a place marked Nothing visible or Marker only. Under water is not counted: something can show at low water.
   Settings: quietGone (default on) keeps them from buzzing; hideGone (default off) takes them off the map, the lists and Near. */
const nothingToSee=s=>!!s&&(s.st==='gone'||s.st==='marker');
/* A place by its id. One of the Atlas's own is looked up in a table; until January 2027 every call searched the whole list, 37,000
   places by then, after building that list afresh. Only an id the table does not hold (a pin of the reader's own, a place outside
   the rule) is searched for as before. Test: tools/sort_test.js. */
const byId=id=>BASEID.get(id)||sites().find(s=>s.id===id);
const pos=s=>{ const m=U.moved[s.id]; return m?{lat:m[0],lon:m[1]}:{lat:s.lat,lon:s.lon}; };
/* every way of moving a pin comes through here, so the diary says how far each one went and how (hav and dlog are declared further down; this runs later) */
function movePin(s,lat,lon,how){ const p=pos(s); dlog('move',s.id+' moved '+Math.round(hav(p.lat,p.lon,lat,lon)*1609.34)+' m '+how+(s.mv&&!U.moved[s.id]?', from where the camera stood':'')); U.moved[s.id]=[+(+lat).toFixed(6),+(+lon).toFixed(6)]; }
const dest=s=>s.th?{lat:s.th[0],lon:s.th[1]}:pos(s);
/* Nothing is measured from anywhere until the reader has a start place: one they chose (by 1), or the nearest start city to
   where their device said they were (by 2). The Atlas is used all over the map, so it does not open on one city's ground
   or count drive times from it for somebody who never asked. homeObj() still answers with the first start city then,
   for code that needs a point; nothing on the page shows it. */
const homePicked=()=>!!(U.home.by||U.home.id!=='alb');       /* 'alb' with no mark is only the value a fresh copy starts with; any other was chosen, by hand or by position */
const fromOK=()=>homePicked()||!!nearAt;                 /* a start place, or the reader's position while it is on */
function homeObj(){ if(U.home.id==='custom') return {id:'custom',name:U.home.name||'My spot',lat:U.home.lat,lon:U.home.lon}; return HUBS.find(h=>h.id===U.home.id)||HUBS[0]; }
const MAXB=[[17.5,-180.0],[84.0,-50.0]];      /* west to the date line (it stopped at 170 W, short of Adak and St. Paul Island) and north to the top of Nunavut (it stopped at 72 N): December 22, 2026. Kiska and Attu lie beyond the line, at east longitudes, and are still off it */
const inMap=(la,lo)=>la>=MAXB[0][0]&&la<=MAXB[1][0]&&lo>=MAXB[0][1]&&lo<=MAXB[1][1];
/* Until a start place is chosen by hand, it follows the nearest start city to where the reader is (or last was). */
function nearHome(ll,say){ if(!ll||U.home.by===1||U.home.id==='custom') return false; let b=null,bd=1e9; HUBS.forEach(h=>{ const d=hav(ll[0],ll[1],h.lat,h.lon); if(d<bd){ bd=d; b=h; } });
  if(!b||bd>300) return false;
  if(b.id===U.home.id){ if(!U.home.by){ U.home.by=2; save(); if(say){ buildHome(); drawHome(); refresh(); } } return false; }      /* already the nearest: it now counts as chosen */
  U.home={id:b.id,by:2}; save();
  if(say){ buildHome(); drawHome(); refresh(); banner('Drive times now count from '+b.name+', the nearest start city. Change it under the gear in Map options.',false,7000); } return true; }
const USBOX=[[24.5,-125],[49.5,-66.5]];                  /* the first view for somebody new: the whole country, pins grouped */
function startView(){ const v=U.ui.view, H=homeObj();
  if(pref('start')!=='home'&&v&&inMap(v[0],v[1])) return {c:[v[0],v[1]],z:Math.max(3,Math.min(20,v[2]||9))};
  if(!homePicked()) return {b:USBOX};
  return {c:[H.lat,H.lon],z:H.id==='custom'?11:10}; }
function setSpot(la,lo,name){ U.home={id:'custom',lat:+(+la).toFixed(5),lon:+(+lo).toFixed(5),by:1}; if(name) U.home.name=String(name).slice(0,60); save(); buildHome(); drawHome(); refresh(); banner('Working out drive times from '+(name||'your spot')+'…',false);
  fetchDT().then(ok=>{ banner(ok?'Drive times updated from '+(name||'your spot')+'.':'Could not reach the routing service, so times are rough estimates (marked ~).',!ok,5000); refresh(); }); }
/* A typed start place: "lat, lon" is read directly, anything else is looked up with OpenStreetMap's Nominatim. */
async function findSpot(q){ q=String(q||'').trim(); if(!q) return {err:'Type a town, an address, a ZIP code, or coordinates.'};
  const m=q.match(/^\s*(-?\d{1,2}(?:\.\d+)?)\s*[, ]\s*(-?\d{1,3}(?:\.\d+)?)\s*$/); let la,lo,name='';
  if(m){ la=+m[1]; lo=+m[2]; if(lo>0) lo=-lo; }
  else { try{ const r=await fetch('https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&countrycodes=us,ca&q='+encodeURIComponent(q)); const j=await r.json(); if(!j.length) return {err:'Nothing found for "'+q+'". Try a town and state, or coordinates like 39.10, -94.58.'}; la=+j[0].lat; lo=+j[0].lon; name=String(j[0].display_name||q).split(',').slice(0,2).join(',').trim(); }
    catch(e){ return {err:'Could not look that up (no connection?). Type coordinates like 39.10, -94.58, or choose "Pick a spot on the map".'}; } }
  if(!isFinite(la)||!isFinite(lo)||!inMap(la,lo)) return {err:'That is outside the area the Atlas covers.'};
  return {lat:la,lon:lo,name:name}; }
const homeKey=()=>{ const H=homeObj(); return H.lat.toFixed(4)+','+H.lon.toFixed(4); };
function roughMin(mi){ const road=mi*1.3, mph=road<8?26:road<35?40:50; return {min:Math.max(1,Math.round(road/mph*60)),mi:Math.round(road*10)/10}; }
/* Routed drive times from a start city come in a file of their own, data/dt/<city>-<stamp>.json, fetched the first time that city
   is the start place (they were a fifth of the page; tools/make.py). Until it arrives, and when it cannot be had, the time is the
   straight-line estimate, marked ~. A place that still carries its own table (the single-file copy, or older place data in the
   Android app) is read as before. */
const DTT={}, DTW={};
function dtLoad(h){ const x=(D.dtx||{})[h]; if(!x||DTT[h]||DTW[h]===true||(DTW[h]&&Date.now()-DTW[h]<60000)) return; DTW[h]=true; const p='data/dt/'+h+'-'+x+'.json';
  (AT?AT.fetch(p):fetch(p+'?v='+x)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
    .then(j=>{ DTT[h]=j; DTW[h]=0; if(U.home.id===h){ refresh(); if(sel&&view==='detail') renderDetail(sel); } })
    .catch(()=>{ DTW[h]=Date.now(); }); }
try{ window.__atlasDT=h=>DTT[h]?Object.keys(DTT[h]).length:0; }catch(e){}
function dt(s){
  const h=U.home.id;
  if(h!=='custom'&&!U.moved[s.id]){ const T=DTT[h]; if(T&&T[s.id]) return {min:T[s.id][0],mi:T[s.id][1],est:false}; if(s.dt&&s.dt[h]) return {min:s.dt[h][0],mi:s.dt[h][1],est:false}; if(!T&&homePicked()) dtLoad(h); }      /* nobody who has not chosen a start place downloads a table */
  if(U.dtc&&U.dtc.key===homeKey()&&U.dtc.t[s.id]) return {min:U.dtc.t[s.id][0],mi:U.dtc.t[s.id][1],est:false};
  const H=homeObj(),d=dest(s),r=roughMin(hav(H.lat,H.lon,d.lat,d.lon)); return {min:r.min,mi:r.mi,est:true};
}
/* What "nearest" is measured from in the Places list: where the reader is, while their position is being followed (the
   location button), otherwise their start place. The position used is a snapshot, renewed only after a quarter of a mile,
   so the list does not reshuffle under a thumb. From a live position the time is a rough estimate, marked ~. */
let nearAt=null, listFrom=null;
function nearFrom(){ const g=(typeof geo==='object'&&geo)?geo.ll:null; if(g){ if(!nearAt||hav(nearAt[0],nearAt[1],g[0],g[1])>0.25) nearAt=[g[0],g[1]]; } else nearAt=null; return nearAt; }
function dtl(s){ if(!nearAt) return dt(s); const d=dest(s), r=roughMin(hav(nearAt[0],nearAt[1],d.lat,d.lon)); return {min:r.min,mi:r.mi,est:true,live:true}; }
/* called when the position moves or is switched off: redo the list if its origin has changed */
/* A place page that is open is left alone (it may hold a half-written visit report); it shows the new origin when next opened. */
function nearMoved(){ const was=nearAt, now=nearFrom(); if(was===now) return; if(view==='trip'){ trip.real=null; renderTrip(); }      /* the estimate starts where the reader is */
  if(F.max&&view!=='detail') refresh(); else if(view==='list') renderList(); }
async function fetchDT(){
  const H=homeObj(),key=homeKey(),all=sites(),t={};
  try{
    for(let k=0;k<all.length;k+=80){
      const ch=all.slice(k,k+80);
      const coords=[H].concat(ch.map(dest)).map(p=>p.lon.toFixed(5)+','+p.lat.toFixed(5)).join(';');
      const r=await fetch('https://router.project-osrm.org/table/v1/driving/'+coords+'?sources=0&annotations=duration,distance');
      const j=await r.json(); if(j.code!=='Ok') throw new Error('route');
      ch.forEach((s,i)=>{ const du=j.durations[0][i+1], di=j.distances[0][i+1]; if(du!=null&&di!=null) t[s.id]=[Math.round(du/60),Math.round(di/160.934)/10]; });   /* no road (an island): leave it to the rough estimate */
    }
    U.dtc={key:key,t:t}; save(); return true;
  }catch(e){ return false; }
}

/* ---------- filters ---------- */
/* Favourites: the reader's own short list of the places they care most about (U.fav, ids in the order added; kept in this
   browser like the trip). A favourite's pin wears a white ring, is never folded into a grey group disc however far out the
   map is, and is never hidden as "nothing to see". Filters has "My favourites" to list them. */
const isFav=id=>Array.isArray(U.fav)&&U.fav.indexOf(id)>=0;
function favToggle(s){ if(!Array.isArray(U.fav)) U.fav=[]; const i=U.fav.indexOf(s.id); if(i>=0) U.fav.splice(i,1); else U.fav.push(s.id); save(); refresh(); return i<0; }
const F={stars:0,off:false,mv:false,fav:false,line:null,arch:'',says:'',stone:false,q:'',cat:new Set(),st:new Set(),reg:'',acc:new Set(),eff:new Set(),max:0,tag:'',now:false,lead:false,oldmap:false,pub:false,brick:false,lego:false,fast:false,imp:false,bt:'',tip:false,y0:0,y1:0,fresh:'',my:'any',hideDone:false};
/* Searching. Each place's words are gathered once, lower-cased and with accents removed: its names, its town, and the
   rest (years, kind, what is left, region, the texts, the access note, series tags). Every word typed must be found
   somewhere. In the list, places whose name has every word as a word come first, then all the words in the name anywhere, then name or
   town, then the rest (qTier). */
/* what the search box compares: lower case, accents off, apostrophes of every kind out (a phone types \u2019, a write-up may have ' or none:
   "St. Peter\u2019s", "St Peters" and "Chancellors" must all meet), and the full stop after a letter out ("St." is "St", "U.S." is "US"; 1.5 stays) */
const HAY=new Map(), fold=x=>String(x||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/['\u2018\u2019\u02bc\u2032`]/g,'').replace(/([a-z])\.(?![0-9])/g,'$1');
/* A flame under the name of a place that burned (the owner, December 5, 2026: "a flame icon if the building has been burned and
   rebuilt"). fi: [[year, letter]] from a source (tools/factrule.py, the fact "fire"): r this building burned and was rebuilt,
   d it was damaged, p an EARLIER building on the spot burned and this one took its place, u it burned and is a ruin. Each
   kind in its own words, one flame. A letter this copy does not know says nothing. */
function fireWords(s){ const f=(Array.isArray(s.fi)?s.fi:[]).concat((typeof s.fu==='string'?s.fu:'').split('').map(c=>[0,c])), of=k=>f.filter(x=>x&&k.indexOf(x[1])>=0), and=a=>a.length>1?a.slice(0,-1).join(', ')+' and '+a[a.length-1]:''+a[0], out=[];
  /* fi: dated fires, [year, letter, 1 when the year is only about right]; fu: the letters of fires no source dates (kept apart so that an app built before this never meets a year of 0); b, burned with nothing said of what came of it, reads as a fire */
  const say=(k,a,b)=>{ const e=of(k); if(!e.length) return; const y=e.filter(x=>x[0]).map(x=>(x[2]?'about ':'')+x[0]); out.push(a+(y.length?' '+and(y):'')+b); };
  say('r','Burned',', rebuilt'); say('u','Burned',''); say('db','Fire',''); say('p','Earlier building burned','');
  return out.length?'\u{1F525} '+out.map((t,i)=>i?t.charAt(0).toLowerCase()+t.slice(1):t).join('; '):''; }
/* the line under a place's name: its second name, town, years, brick, Legos, and a fire */
function subBits(s){ return [s.name2,s.town,s.years,hikeWords(s),brickWords(s),legoWords(s),fireWords(s)].filter(Boolean).join(' \u00b7 '); }
/* Stars: how exciting a place is to find, 1 to 5 (sr, which the build puts on every place: tools/starrule.py; the owner, December 25,
   2026: "here's a castle on an island that I've never heard of ... that's a 5 out of 5"). Filled stars only, as many as the rating:
   a rank, as in a guidebook, and not a score out of five with empty stars beside a war memorial. A place the reader added has none. */
const STARSAY={5:'you would drive two hours for this alone',4:'the best thing in its town, worth a detour',3:'worth a stop if you are near',2:'a good old building of a common kind',1:'little to see: a marker, a trace, or a place that is gone'};
function starN(s){ const n=+(s&&s.sr); return n>=1&&n<=5?n:0; }
function starWords(s){ return '\u2605'.repeat(starN(s)); }
function starSay(s){ const n=starN(s); return n?n+(n===1?' star: ':' stars: ')+STARSAY[n]+'.':''; }
/* Effort seen at a glance, and nothing new to search with (the owner, December 20, 2026: hikes with ruins are what he likes best, but
   "I just don't see myself ever really using that function to search for places ... I'm going to click on a place I see that's
   interesting ... a quick way to see the effort, but not like have it be like a way to search"). A hike says so in the line under its
   name, on its pin (a small peak: HKSVG, and pinDraw() for the pinch picture) and in its row of the list. How far: the trail's
   length and climb when the managing agency's page gave them (tr=[name, length, way, climb], the trail facts of tools/factrule.py,
   shown as the page gave them, never converted); otherwise the distance from the parking point to the pin, which is a straight line
   and says so, because a trail is always longer. Test: tools/hike_test.js. */
const HKSVG='<svg class="hk" viewBox="0 0 12 10" aria-hidden="true"><path d="M6 1 L11 9 H1Z"/></svg>';
const crowMi=s=>{ if(!s.th) return null; const p=pos(s); return hav(s.th[0],s.th[1],p.lat,p.lon); };
function crowTxt(mi){ if(mi<0.19){ const m=mi*1609.344; return KM()?Math.max(10,Math.round(m/10)*10)+' m':Math.max(50,Math.round(m*3.28084/50)*50)+' ft'; } return fmtMi(mi,1); }
const thousands=v=>String(v).replace(/^(\d+)(\d{3})(?=\D|$)/,'$1,$2');      /* "1400 ft" is kept so and shown "1,400 ft" */
function trailBits(s){ const t=s.tr||[]; return [t[1]?t[1]+(t[2]?' '+t[2]:''):'',t[3]?thousands(t[3])+' climb':''].filter(Boolean); }
function hikeWords(s){ if(s.eff!=='hike') return ''; const b=trailBits(s), c=crowMi(s);
  return 'Hike'+(b.length?': '+b.join(', '):c!=null?': about '+crowTxt(c)+' from parking in a straight line':''); }
/* the Effort row of Getting there: the same, with where the walk starts and the trail's name */
function effortWords(s){ const b=trailBits(s), c=(s.eff==='hike'||s.eff==='walk')?crowMi(s):null;
  return [(EFF[s.eff]||'')+(s.th?' from '+(s.thn||'the trailhead'):'')].concat(b.length?b:c!=null?['about '+crowTxt(c)+' from parking in a straight line']:[],(s.tr||[])[0]?[s.tr[0]]:[]).filter(Boolean).join(' \u00b7 '); }
/* the other places reached from the same parking point (within 100 m of it), nearest the cars first: several ruins on one trail are found
   from any one of them, with no field of their own. Eight at most. */
function sameTh(s){ if(!s.th) return []; const a=s.th;
  return sites().filter(o=>o.id!==s.id&&o.th&&Math.abs(o.th[0]-a[0])<0.002&&hav(a[0],a[1],o.th[0],o.th[1])<0.0622&&!goneHid(o)).sort((x,y)=>crowMi(x)-crowMi(y)).slice(0,8); }
/* the second line of a row in the list */
function rowBits(s,bt){ return [s.town,s.years,bt||'',s.eff==='hike'?'Hike'+((s.tr||[])[1]?' '+s.tr[1]:''):''].filter(Boolean).join(' \u00b7 '); }
/* What a place says of its brick. bk: red brick y (the main thing), s (some), n (none). bc: the brick's own colour, r red, b buff or
   yellow, d dark, g glazed, p painted, m red with another, x no brick at all, u may be brick (covered walls or a pale facing: a picture cannot tell; a line only, no filter: the owner, December 5, 2026). fb: a source says fire brick is there. Painted brick is
   never red brick (tools/brickrule.py holds the rules). The Red brick filter still goes by bk alone. */
function brickWords(s){ const c=s.bc, a=s.bk==='y'?'Red brick':s.bk==='s'?(c==='m'?'Some red brick, with brick of another colour':'Some red brick'):
    ({b:'Buff or yellow brick',d:'Dark brick',g:'Glazed brick',p:'Painted brick',u:'May be brick'})[c]||'';
  return [a,s.fb?'Fire brick':''].filter(Boolean).join(' · '); }
function hay(s){ let h=HAY.get(s.id); if(!h||h.s!==s){ h={s:s,n:fold(s.name+' '+(s.name2||'')),t:fold(s.town),
  x:fold([s.years,(CAT[s.cat]||[])[0],STS[s.st],REG[s.reg],s.hook,s.story,s.look,s.accn,s.hrs,Array.isArray(s.tags)?s.tags.join(' '):s.tags,brickWords(s).toLowerCase().replace(' · ',' '),legoWords(s).toLowerCase().replace(' · ',' '),(s.ar||[]).concat(s.bb||[]).join(' '),s.sx?(s.sx+' '+(STONEK[s.sk]||'')):'',s.tip?'sent in by a reader':'',s.eff==='hike'?'hike':'',(s.tr||[])[0]].filter(Boolean).join(' '))}; HAY.set(s.id,h); } return h; }      /* a hike is found by the word, and by its trail's name */
let qMemo=['',[]];
function qWords(){ if(qMemo[0]!==F.q) qMemo=[F.q,fold(F.q).split(/\s+/).filter(Boolean)]; return qMemo[1]; }
/* does w begin a word of n? "ida" begins one in "Mount Ida" and none in "Mount Sheridan" */
function qStart(n,w){ let i=-1; while((i=n.indexOf(w,i+1))>=0){ if(i===0||!/[a-z0-9]/.test(n.charAt(i-1))) return true; } return false; }
/* The order of the matches: 0, every word begins a word of the name; 1, every word is in the name somewhere; 2, in the name or the
   town; 3, the rest. The first step is of December 30, 2026: for "mount ida" the second match was "Mount Sheridan Fire Lookout". */
function qTier(s){ const h=hay(s), w=qWords(); return w.every(x=>qStart(h.n,x))?0:w.every(x=>h.n.indexOf(x)>=0)?1:w.every(x=>h.n.indexOf(x)>=0||h.t.indexOf(x)>=0)?2:3; }
/* Searching on a phone: see searchStart(). Kept here, early, because showView() ends it and runs while the page is still being set up. */
const SEARCH={on:false,low:false,t0:0,t:0,s:0};
/* hidden by "Hide places with nothing to see"? Not when its chip is chosen in Filters, not the place that is open, and not a stop on the trip */
const goneHid=s=>pref('hideGone')&&nothingToSee(s)&&!F.st.has(s.st)&&!(sel&&sel.id===s.id)&&U.trip.indexOf(s.id)<0&&!isFav(s.id);
/* a photo spot nobody has named yet, hidden by the switch in Map options (the owner, December 1, 2026); "Pins to move" still lists them */
function spotHid(s){ return !!(s.auto&&s.from&&s.from.ph&&pref('hideSpots')&&!F.mv&&!(sel&&sel.id===s.id)); }
function match(s){ return !goneHid(s)&&!spotHid(s)&&match0(s); }
function match0(s){
  if(F.line&&!F.line.ids.has(s.id)) return false;
  if(F.arch&&!((s.ar||[]).includes(F.arch)||(s.bb||[]).includes(F.arch))) return false;
  if(F.says&&s.sk!==F.says) return false;      /* the kind of words cut on the building */
  if(F.stone&&!s.sx&&!(U.stone&&U.stone[s.id])) return false;      /* one architect's or builder's places */
  if(F.off&&!s.off) return false;      /* only the places outside the Atlas's rule (there are any only while the reader has them switched on) */
  if(F.q){ const h=hay(s); if(!qWords().every(w=>h.n.indexOf(w)>=0||h.t.indexOf(w)>=0||h.x.indexOf(w)>=0)) return false; }
  if(F.cat.size&&!F.cat.has(s.cat)) return false;
  if(F.st.size&&!F.st.has(s.st)) return false;
  if(F.reg&&s.reg!==F.reg) return false;
  if(F.acc.size&&!F.acc.has(s.acc)) return false;
  if(F.eff.size&&!F.eff.has(s.eff)) return false;
  if(F.max&&fromOK()&&dtl(s).min>F.max) return false;
  if(F.now&&!s.now) return false;
  if(F.lead&&!(s.conf==='lead'||s.conf==='mixed'||s.prec==='area')) return false;
  if(F.oldmap&&!s.tm) return false;
  if(F.y0||F.y1){ const y=yearOf(s); if(y<0){ if(F.y0||!F.y1||-y>F.y1) return false; } else if(!y||(F.y0&&y<F.y0)||(F.y1&&y>F.y1)) return false; }      /* the year it dates from, within the range asked for; a place with no year is left out, not guessed */
  if(F.fav&&!isFav(s.id)) return false;
  if(F.mv&&!(s.mv&&!U.moved[s.id])) return false;      /* a pin made from pictures, still where the camera stood */
  if(F.tip&&!s.tip) return false;      /* a place that began as a reader's tip carries the day it was sent */
  if(F.fast&&!(s.bd&&s.bd.q)) return false;   /* "Built fast": a year or less by the recorded dates (tools/builtrule.py) */
  if(F.imp&&!(s.bd&&s.bd.i)) return false;    /* "Seems impossible": fast, through two or more cold months */
  /* a build time picked under More filters (the owner, December 1, 2026: "a year and a half, 2 years can still be" quick for a big
     building): '12', '24' or '36' months at most by the dates on record (bd.hi, the longest the dates allow), or 'any' on record */
  if(F.bt&&!(s.bd&&s.bd.hi!=null&&(F.bt==='any'||s.bd.hi<=+F.bt))) return false;
  if(F.lego&&!hasLego(s)) return false;       /* "Legos": the peg blocks under the eaves, or the grooved blocks that go with them */
  if(F.stars&&starN(s)<F.stars) return false;      /* at least so many stars; a place with no rating (the reader's own) is left out */
  if(F.brick&&s.bk!=='y'&&s.bk!=='s') return false;      /* red brick: bk is y (mostly), s (some), n (none); absent when nobody has looked */
  if(F.pub&&!(s.pl&&s.pl[2]==='OA')) return false;
  if(F.fresh&&s.new!==F.fresh) return false;
  const my=U.status[s.id]||'';
  if(F.my==='mine'){ if(!s.mine) return false; } else if(F.my!=='any'&&my!==F.my) return false;
  if(F.hideDone&&(my==='filmed'||my==='skip')) return false;
  return true;
}
/* The year a place dates from: the earliest year in its "years" text ("1764", "c. 1750–1924", "1840s", "18th century").
   Text that opens with what ended it ("razed 1962", "flooded 1950s") gives none: that year is not when it was built. */
const YEAR=new Map();
/* The year a place dates from: the first year in its dates. 0: none known. A NEGATIVE number: the dates begin "before 1900" or "by
   1800", so no year is known, only the latest it can be (-1899, -1800). Such a place answers "up to a year" and never a range with a
   first year, and is in no bar of the chart: a LiDAR find dated "before 1900–after 1946" was being listed under 1900 to 1915.
   A month, "about" or a decade may stand between the word and the year ("before May 1906", "by about 1877", "before the 1920s":
   a store dated "before May 1906" was listed under 1900 to 1915, December 25, 2026): the latest year is 1906, 1877 and 1919.
   Dates that open that way with no year to follow ("before the Revolution; restored after 1928") give no year at all: a later
   year in the text is not when the place dates from. */
function yearOf(s){ if(YEAR.has(s.id)) return YEAR.get(s.id); const t=String(s.years||''); let y=0;
  { const b=/^\s*(before|by|pre-?)\s*((?:(?:about|around|circa|ca?\.?|the|early|mid|late|(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?(?:\s+\d{1,2},?)?)\s+)*)(1[5-9]\d\d|20[0-2]\d)(s?)/i.exec(t);
    if(b){ const by=/^by$/i.test(b[1]), month=/(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)/i.test(b[2]);
      y=-(+b[3]+(b[4]?(by?9:-1):(by||month?0:-1))); YEAR.set(s.id,y); return y; }
    if(/^\s*(before|by)\b/i.test(t)){ YEAR.set(s.id,0); return 0; } }
  if(!/^\s*(razed|burned|flooded|filled|piped|closed|demolished|drowned|lost|gone|removed)/i.test(t)){
    (t.match(/(1[5-9]\d\d|20[0-2]\d)(?!\d)/g)||[]).forEach(m=>{ if(!y||+m<y) y=+m; });
    const c=/(\d\d)(st|nd|rd|th) century/i.exec(t); if(c){ const v=(+c[1]-1)*100; if(!y||v<y) y=v; } }
  YEAR.set(s.id,y); return y; }
function activeCount(){ return (F.line?1:0)+(F.arch?1:0)+(F.says?1:0)+(F.stone?1:0)+(F.q?1:0)+catCount()+F.st.size+(F.reg?1:0)+F.acc.size+F.eff.size+(F.max?1:0)+(F.now?1:0)+(F.lead?1:0)+(F.oldmap?1:0)+(F.pub?1:0)+(F.brick?1:0)+(F.stars?1:0)+(F.bt?1:0)+(F.lego?1:0)+(F.fast?1:0)+(F.imp?1:0)+(F.tip?1:0)+(F.mv?1:0)+(F.fav?1:0)+(F.y0||F.y1?1:0)+(F.fresh?1:0)+(F.my!=='any'?1:0)+(F.hideDone?1:0)+(F.off?1:0); }
function syncFcount(){ const n=activeCount()-(F.q?1:0), b=$('#filt-btn'); { const fc=$('#fclear'), ct=$('#f-clear-top'); if(fc) fc.hidden=!activeCount(); if(ct) ct.hidden=!activeCount(); } $('#fcount').textContent=n?String(n):''; b.classList.toggle('on',n>0); b.setAttribute('aria-expanded',String($('#filters').open)); b.setAttribute('aria-label',n?'Filters, '+n+' on':'Filters'); }
function clearF(){ setLine(null,true); F.arch=''; F.says=''; F.stone=false; F.q='';F.cat.clear();F.st.clear();F.reg='';F.acc.clear();F.eff.clear();F.max=0;F.now=false;F.lead=false;F.oldmap=false;F.pub=false;F.brick=false;F.stars=0;F.bt='';F.lego=false;F.fast=false;F.imp=false;F.tip=false;F.mv=false;F.fav=false;F.y0=0;F.y1=0;F.fresh='';F.my='any';F.hideDone=false;F.off=false; }
/* batches of places, oldest first; each data file names its own, so a new state needs no change here */
/* "Legos" (the owner's word, November 27, 2026): the flat blocks studded with pegs under the eaves of a building in the Doric order,
   properly mutules with their guttae, and the grooved blocks in the frieze below them, triglyphs. lg: p pegs, h holes where the pegs
   would be, y a source names them and nobody has seen which kind, n none. tg: triglyphs are there. A reader's own mark, U.lego[id] =
   {k:'p'|'h'|'n', t:0|1, x: a line more, d: the day}, is kept on the device and stands in for the Atlas's answer there
   (tools/legorule.py holds the rules for the Atlas's own; legoSection() is where a reader says so). */
/* n: how many pegs on one block, rows by pegs in a row ('2x7'), when somebody counted */
const legoN=n=>{ const m=/^([1-9])x([1-9][0-9]?)$/.exec(n||''); return m?m[1]+' row'+(m[1]==='1'?'':'s')+' of '+m[2]:''; };
function legoOf(s){ const m=s.id&&U.lego?U.lego[s.id]:null; return m?{k:m.k,t:m.t||(s.tg?1:0),n:m.k==='n'?'':(m.n||s.ln||'')}:{k:s.lg||'',t:s.tg?1:0,n:s.ln||''}; }
function legoWords(s){ const g=legoOf(s), c=legoN(g.n)?', '+legoN(g.n):'', a=g.k==='p'?'Legos (mutules with pegs'+c+')':g.k==='h'?'Legos with holes (mutules'+c+')':g.k==='y'?'Legos (mutules'+c+')':'';
  return [a,g.t?'Triglyphs':''].filter(Boolean).join(' · '); }
function hasLego(s){ const g=legoOf(s); return g.k==='p'||g.k==='h'||g.k==='y'||!!g.t; }
function legoExport(){ return Object.keys(U.lego||{}).map(id=>{ const m=U.lego[id], s=byId(id); return {id:id,place:s?s.name+(s.town?', '+s.town:''):'',lego:{p:'pegs',h:'holes',n:'no'}[m.k]||'',trig:m.t?'yes':'',count:m.k!=='n'&&legoN(m.n)?m.n:'',note:m.x||'',t:m.d||''}; }); }
/* Who designed or built a place (the owner, November 27, 2026: "tap on a building and see all buildings made by this architect").
   ar: the architects, bb: the builders, each name in one spelling (tools/archrule.py). A name that is on more than one place is a
   button on the place page: it clears the filters, lists that name's places and says so in a chip above the list (F.arch). */
let ARCHN=null;
function archCount(n){ if(!ARCHN){ ARCHN=new Map(); sites().forEach(s=>(s.ar||[]).concat(s.bb||[]).forEach(x=>ARCHN.set(x,(ARCHN.get(x)||0)+1))); } return ARCHN.get(n)||0; }
function archShow(n){ clearF(); F.arch=n; const q=$('#q'); if(q) q.value=''; deselect(); refresh(); }
function archLine(s){ const part=(label,list)=>{ if(!list||!list.length) return []; const out=[el('span',{class:'lbl2',text:label+': '})];
    list.forEach((n,i)=>{ const c=archCount(n); if(i) out.push(', ');
      if(c>1){ out.push(el('button',{class:'linkbtn archbtn',type:'button',title:'Show every place on the Atlas by '+n,onclick:()=>archShow(n)},n)); out.push(el('span',{class:'more',text:' · '+(c-1)+' more on the Atlas'})); } else out.push(n); }); return out; };
  const a=part('Architect',s.ar), b=part('Built by',s.bb);      /* "Architect" though a few are engineers of a bridge or an incline: everybody knows the word and it is short (the owner, November 28, 2026) */ if(!a.length&&!b.length) return null;
  return el('p',{class:'archline'},...a,(a.length&&b.length)?el('br'):null,...b); }
/* The words cut on a building (the owner, November 28, 2026: "I want to record the words on the building itself ... put them into
   categories"; "nothing ever lines up with online"). sx: the words as cut; sk: their kind, by the stone's own word; sy: the year on the
   stone; sd: that year is outside the years the write-up gives (tools/stonerule.py reads all three from the words). The page shows the
   words, the kind as a button that lists the others of that kind (F.says), and, when sd is set, both years side by side. A reader's own
   reading, U.stone[id] = {x: the words, w: where they are, d: the day}, is kept on the device and shown in place of the Atlas's. */
const STONEK={erected:'Erected',built:'Built',founded:'Founded',established:'Established',dedicated:'Dedicated',rebuilt:'Rebuilt',organized:'Organized',incorporated:'Incorporated',laid:'Laid',ad:'A.D.',date:'A date only',name:'A name and a date',other:'Other words'};
let STONEN=null;
function stoneCount(k){ if(!STONEN){ STONEN=new Map(); sites().forEach(s=>{ if(s.sx) STONEN.set(s.sk,(STONEN.get(s.sk)||0)+1); }); } return STONEN.get(k)||0; }
function stoneShow(k){ clearF(); F.says=k; const q=$('#q'); if(q) q.value=''; deselect(); refresh(); }
function stoneNote(s){ return s.sd&&s.sy?'The stone says '+s.sy+'; the write-up gives '+s.years+'.':''; }
/* When it was built (the owner, November 29, 2026: "some buildings really have extremely, extremely fast build times ... I'd sort of
   like a way to see those kinds of buildings"). s.bd is made by tools/builtrule.py from dates each taken from a source: t is the line,
   q marks a year or less, i marks "Seems impossible" (fast, through two or more months that average under 40 F at the nearest weather
   station, st; cm are those months). The mark is a judgement and always says "seems"; a tap gives the rule and how the dates are known.
   Nothing here explains the mark away: the owner wants the facts laid out and the reader left to judge. b.s says where the clock
   starts: 'stone', 'ground', or 'begun' when the only start a source gives is the day work began (b.b). */
const MONTHN=['January','February','March','April','May','June','July','August','September','October','November','December'];
function builtLine(s){ const b=s.bd; if(!b||!b.t) return null;
  const list=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];
  const why=el('div',{class:'snote bwhy',id:'d-built-why',hidden:true});
  if(b.i) why.append(el('p',{text:'Why it is marked: finished in a year or less, and '+list((b.cm||[]).map(m=>MONTHN[m-1]))+' average under 40\u00b0F at '+b.st+', the nearest weather station. Under 40\u00b0F is where the masonry trade itself begins to call the weather too cold for mortar. Those are today\'s averages, not a record of that winter. The dates come from the sources; the mark is the Atlas\'s judgement, for you to weigh.'}));
  /* a clock that starts from "work began" (the owner, November 30, 2026: "better to have the information on there and have it just say
     that it's not the same quality"): said plainly, before how the dates are known */
  if(b.s==='begun') why.append(el('p',{text:'The start here is the day a source says work began. That is a looser date than a cornerstone or a groundbreaking: sources use "began" for anything from clearing the site to the first wall, so weigh the build time with that in mind.'}));
  why.append(el('p',{text:'How the dates are known: '+b.w}));
  if(b.n) why.append(el('p',{text:'Also on record: '+b.n}));
  const flip=()=>{ why.hidden=!why.hidden; how.setAttribute('aria-expanded',String(!why.hidden)); };
  const how=el('button',{class:'linkbtn bhow',type:'button','aria-expanded':'false','aria-controls':'d-built-why',onclick:flip},'how we know');
  const imp=b.i?el('button',{class:'tag imp',type:'button',id:'d-imp',title:'Tap for the reasons',onclick:flip},'Seems impossible'):null;
  return el('div',{class:'builtline',id:'d-built'},el('p',{class:'archline'},el('span',{class:'bt',text:b.t}),' ',imp,how),why); }
function stoneLine(s){ const m=s.id&&U.stone?U.stone[s.id]:null; if(m&&m.x) return el('p',{class:'archline stoneline'},el('span',{class:'lbl2',text:'On the building: '}),'“'+m.x+'”',el('span',{class:'more',text:' · as you read it'}));
  if(!s.sx) return null; const c=stoneCount(s.sk), lab=STONEK[s.sk]||'Other words', note=stoneNote(s);
  return el('p',{class:'archline stoneline'},el('span',{class:'lbl2',text:'On the building: '}),'“'+s.sx+'” · ',
    el('button',{class:'linkbtn archbtn',type:'button',title:'Show every place whose stone says the same kind of thing',onclick:()=>stoneShow(s.sk)},lab),c>1?el('span',{class:'more',text:' · '+(c-1)+' more'}):null,
    note?el('br'):null,note?el('span',{class:'differs',text:note}):null); }
function stoneExport(){ return Object.keys(U.stone||{}).map(id=>{ const m=U.stone[id], s=byId(id); return {id:id,place:s?s.name+(s.town?', '+s.town:''):'',says:m.x||'',where:m.w||'',note:'',t:m.d||''}; }); }
const BATCHES=D.batches||[];
/* Short words for the filter buttons only (the owner, November 28, 2026: "some of those names could be simplified a little bit. Maybe even
   just for display ... a lot of the wording is too long, and we could definitely squeeze more buttons together side by side on the phone").
   CAT, ACC, STS and EFF stay the one list of each: the place page, the data and the research rules use their words, and a button's hint
   (title) gives the full one. A key missing here falls back to the full word. "Institutions" for estates, institutions and parks: of its
   564 places about 210 are hospitals and asylums, 150 schools and 60 estates, so the owner took the word that fits most of them. */
const CATS={amuse:'Amusement parks',hotel:'Hotels',tavern:'Taverns',canal:'Canals',rail:'Railroads',industry:'Industry',furnace:'Iron furnaces',mill:'Mills',mine:'Mines',brewery:'Breweries',worship:'Churches',synagogue:'Synagogues',burial:'Cemeteries',town:'Towns',civic:'Civic',library:'Libraries',gov:'Government',fire:'Fire stations',jail:'Jails',post:'Post offices',school:'Schools',theatre:'Theatres',lodge:'Lodges',bank:'Banks',shop:'Shops',fort:'Forts',water:'Water works',inst:'Institutions',park:'Parks',light:'Lighthouses',landmark:'Houses & bridges',house:'Houses',mansion:'Mansions',bridge:'Bridges',cbridge:'Covered bridges',barn:'Barns',farm:'Farms',tower:'Fire towers',rock:'Rocks & caves',curio:'Curiosities',lidar:'LiDAR finds'};
const ACCS={public:'Public',open:'Visitors',view:'From street',ask:'Ask first',permit:'Permit',boat:'Water'};
const STSS={ruins:'Ruins',traces:'Traces',standing:'Standing',marker:'Marker',gone:'Gone',water:'Underwater'};
const EFFS={drive:'Drive-up',walk:'Short walk',hike:'Hike',boat:'Boat'};
/* One group of buttons: the group's word leads the row and the buttons wrap after it, so a group costs no line of its own.
   short is the map of short words; order is the order of the keys when it is not the map's own. */
/* Two kinds were catch-alls and were split on December 21, 2026 (the owner: opera houses, town halls, post offices and banks "are
   their own thing"; Civic was three places in ten). A FAMILY is the old kind and what was split out of it. In Filters one chip still
   stands for the whole family, so the panel is no longer than it was with sixteen kinds; once any of a family is chosen a row under
   the kinds narrows it to its parts ("Other" is what is left in the old kind). tools/kindrule.py holds the same lists, and
   tools/kind_test.py keeps them the same. After changing any of it run tools/places_test.js.
   Two of the new kinds were split again on December 23, 2026 (the owner, with the icons on his phone: post offices "have like the
   government building sign, which I think isn't the right fit ... you could just have a piece of mail"; banks "could have the same
   symbol, but with like a $ sign"): post offices came out of the government buildings, and shops, markets and other commercial
   buildings out of "Banks & shops", which is banks alone now.
   Five more came out later the same day (the owner, of the five put to him: "Yeah, I think those splits are good"): fire towers and
   barns out of the landmarks, jails out of the courthouses and town halls, and, as two new families of two, taverns out of the
   hotels and iron furnaces out of the mills. A family may be an ordinary kind and one thing split from it: its chip still stands
   for both, so Filters is no longer than it was.
   Seven more on December 26, 2026 (the owner, of farmsteads drawn with the landmarks' obelisk: "a good placeholder", and "another
   pass ... to give those some new icons"; then "you can go ahead and work on the new kinds icons"): farms and covered bridges out of
   the landmarks and bridges, mills, mines and breweries out of the works, fire stations out of the courthouses and town halls, and
   synagogues out of the places of worship, which makes Churches a family of two. Filters shows the same eighteen chips. */
const FAMILY={civic:['library','gov','fire','jail','post','school','theatre','lodge','bank','shop'],landmark:['house','mansion','bridge','cbridge','barn','farm','tower'],hotel:['tavern'],industry:['furnace','mill','mine','brewery'],worship:['synagogue']};
const FAMNAME={civic:'Civic & downtown buildings of every kind: libraries, courthouses, fire stations, jails, post offices, schools, theatres, lodges, banks, shops and the rest',landmark:'Houses, mansions, bridges, covered bridges, barns, farms, fire towers and other landmarks',hotel:'Hotels and resorts, with the taverns, old inns and stage stops',industry:'Factories and works, with the iron furnaces, mills, mines, quarries and breweries',worship:'Places of worship, with the synagogues'};
const SUBKIND={}; Object.keys(FAMILY).forEach(f=>FAMILY[f].forEach(k=>{ SUBKIND[k]=f; }));
const famOf=k=>[k].concat(FAMILY[k]||[]);
function catCount(){ let n=0; Object.keys(CAT).forEach(k=>{ if(SUBKIND[k]) return; const m=famOf(k), c=m.filter(x=>F.cat.has(x)).length; n+=c===m.length?1:c; }); return n; }      /* a whole family chosen is one filter, not seven */
function kindGroup(){
  const box=el('div',{class:'chips'},el('span',{class:'lbl',text:'Kind'}));
  const chip=(k,label,title,on,click)=>el('button',{class:'chip',type:'button',title:title,'aria-label':title,'aria-pressed':on,'data-k':k,onclick:click},el('span',{class:'dot',style:'--c:'+CAT[k][1]}),label);
  Object.keys(CAT).forEach(k=>{ if(SUBKIND[k]) return; const m=famOf(k), c=m.filter(x=>F.cat.has(x)).length;
    box.append(chip(k,CATS[k]||CAT[k][0],FAMILY[k]?FAMNAME[k]:CAT[k][0],c===m.length?'true':c?'mixed':'false',()=>{ m.forEach(x=>{ c?F.cat.delete(x):F.cat.add(x); }); refresh(); })); });
  const out=el('div',{class:'fgrp',id:'fg-cat'},box);
  Object.keys(FAMILY).forEach(f=>{ const m=famOf(f); if(!m.some(x=>F.cat.has(x))) return;
    const sub=el('div',{class:'chips subk',id:'fg-sub-'+f},el('span',{class:'lbl',text:'Which'}));
    const whole=m.every(x=>F.cat.has(x));      /* with the whole family chosen a tap on one part means "only this"; after that the parts add up one by one */
    m.forEach(k=>sub.append(chip(k,k===f?'Other':(CATS[k]||CAT[k][0]),CAT[k][0],F.cat.has(k)?'true':'false',()=>{ if(whole){ m.forEach(x=>F.cat.delete(x)); F.cat.add(k); } else if(F.cat.has(k)) F.cat.delete(k); else F.cat.add(k); refresh(); })));
    out.append(sub); });
  return out; }
function chipGroup(id,label,map,set,colors,short,order){
  const box=el('div',{class:'chips'},el('span',{class:'lbl',text:label}));
  (order||Object.keys(map)).forEach(k=>{
    const name=Array.isArray(map[k])?map[k][0]:map[k];
    box.append(el('button',{class:'chip',type:'button',title:name,'aria-label':name,'aria-pressed':set.has(k)?'true':'false',onclick:()=>{ set.has(k)?set.delete(k):set.add(k); refresh(); }},
      colors?el('span',{class:'dot',style:'--c:'+map[k][1]}):null,(short&&short[k])||name));
  });
  return el('div',{class:'fgrp',id:id},box);
}
/* The bar of years (the owner, November 24, 2026): shut until asked for, behind one word on the count line, so it adds no clutter.
   Open, it is one bar a span of years for whatever is listed: 50 years across centuries, 25 across a couple, a decade across about
   one, and single years inside a decade or so. A tap on a bar sets the year range to it (the same two numbers as in Filters), and
   the bars then show that span more finely: 50 years, then decades, then years, which is how to see what one town built in one year.
   Places with no year, or only "before ...", are in no bar and are counted in the caption. */
function yearSpan(lo,hi){ const d=hi-lo+1; return d<=12?1:d<=130?10:d<=300?25:50; }
function yearsBar(){ const box=$('#yrs'), btn=$('#yrs-btn'); if(!box||!btn) return; const open=!!U.ui.yrs; btn.setAttribute('aria-expanded',String(open)); box.hidden=!open; box.replaceChildren();
  const ys=[]; let none=0; visible.forEach(s=>{ const y=yearOf(s); if(y>0) ys.push(y); else none++; }); box.dataset.none=String(none);
  /* the button says the span of years of what is listed, or the span chosen: it is the row's one big button (the owner, November 28, 2026:
     "Years needs to be bigger and more obviously something to click ... it kind of looks like a hyperlink") */
  { const r=$('#yrs-range'), a=F.y0||(ys.length?ys.reduce((m,y)=>y<m?y:m,9999):0), z=F.y1||(ys.length?ys.reduce((m,y)=>y>m?y:m,0):0); if(r) r.textContent=a&&z?(a===z?String(a):a+' to '+z):''; btn.classList.toggle('on',!!(F.y0||F.y1)); }
  if(!open) return;
  const on=!!(F.y0||F.y1), all=el('button',{class:'linkbtn yall',type:'button',hidden:on?null:'',onclick:()=>{ F.y0=0; F.y1=0; refresh(); }},'All years');
  if(!ys.length){ box.append(el('p',{class:'ycap'},'None of these places has a year. ',all)); return; }
  let lo=Math.min(...ys), hi=Math.max(...ys); if(F.y0) lo=Math.min(lo,F.y0); if(F.y1) hi=Math.max(hi,F.y1);
  const st=yearSpan(lo,hi), a0=Math.floor(lo/st)*st, bars=[]; for(let a=a0;a<=hi;a+=st) bars.push({a:a,z:a+st-1,n:0});
  ys.forEach(y=>{ bars[Math.floor((y-a0)/st)].n++; }); const max=Math.max(...bars.map(b=>b.n)), row=el('div',{class:'ybars'});
  bars.forEach(b=>{ const lab=st===1?String(b.a):st===10?b.a+'s':String(b.a), sel=on&&F.y0===b.a&&F.y1===b.z;
    row.append(el('button',{class:'ybar',type:'button','data-a':String(b.a),'data-z':String(b.z),'data-n':String(b.n),'aria-pressed':String(sel),disabled:b.n?null:'',title:(st===1?b.a:b.a+' to '+b.z)+': '+b.n+(b.n===1?' place':' places'),
      onclick:()=>{ if(sel){ F.y0=0; F.y1=0; } else { F.y0=b.a; F.y1=b.z; } refresh(); }},
      el('span',{class:'ynum',text:b.n?String(b.n):''}),el('span',{class:'yfill',style:'height:'+(b.n?Math.max(3,Math.round(46*b.n/max)):0)+'px'}),el('span',{class:'ylab',text:lab}))); });
  box.append(row,el('p',{class:'ycap'},(on?(F.y0&&F.y1?(F.y0===F.y1?String(F.y0):F.y0+' to '+F.y1):F.y0?'From '+F.y0:'Up to '+F.y1)+'. ':'')+'Tap a bar to narrow to it.'+(none?' '+none+(none===1?' place has':' places have')+' no year.':'')+' ',all)); }
/* after a change to the year range: the list, the map and the counts, without rebuilding the panel the reader is typing in */
function yearApply(){ renderList(); syncMarkers(); syncFcount(); const d=$('#f-done'); if(d) d.textContent=doneText(); const c=$('#f-clear-top'); if(c) c.hidden=!activeCount(); }
/* The Filters panel (the owner, November 28, 2026: "it's like 2 full pages"; it was about 1,490 points tall on a phone and is about half).
   Top to bottom: Sort and "Clear all filters"; the quick picks; the kinds; what is left; access; effort; region and drive time; the
   years; what is seldom used under "More filters"; and the way out. Shortcuts and "Only show" were two groups that said the same four
   things twice: they are one group of switches now, and a switch adds to whatever else is on instead of clearing it first. The words on
   the buttons are the short ones (CATS, ACCS, STSS, EFFS). After changing any of it run tools/places_test.js. */
let moreOpen=false;
const doneText=()=>visible.length===sites().length?'Show all '+visible.length.toLocaleString()+' places':'Show '+visible.length.toLocaleString()+' of '+sites().length.toLocaleString()+' places';
function buildFilters(){
  const fb=$('#fbody'), sortw=$('#sortwrap'); if(sortw) sortw.remove(); fb.textContent='';
  fb.append(el('div',{class:'ftop'},sortw,el('button',{class:'btn sm',type:'button',id:'f-clear-top',hidden:activeCount()?null:'',onclick:()=>{clearF();$('#q').value='';goSync('');refresh();}},'Clear all filters')));
  const tog=(label,key,title)=>el('button',{class:'chip',type:'button',title:title||null,'aria-pressed':F[key]?'true':'false',onclick:()=>{F[key]=!F[key];refresh();}},label);
  /* the newest batch: one line, however long its name */
  const last=BATCHES.length?BATCHES[BATCHES.length-1]:null;
  const newest=last?el('button',{class:'chip newest',type:'button',title:'Only the newest places: '+last.label,'aria-pressed':F.fresh===last.key?'true':'false',onclick:()=>{ F.fresh=F.fresh===last.key?'':last.key; refresh(); }},el('span',{class:'cut',text:'Newest: '+last.label})):null;
  fb.append(el('div',{class:'fgrp',id:'fg-quick'},el('div',{class:'chips',id:'presets'},newest,tog('Favourites','fav','My favourites'),el('button',{class:'chip',type:'button',id:'f-inside',title:'Places you can go inside: open to visitors, check the hours','aria-pressed':F.acc.has('open')?'true':'false',onclick:()=>{ F.acc.has('open')?F.acc.delete('open'):F.acc.add('open'); refresh(); }},'Go inside'),tog('Red brick','brick','Red brick to see'),tog('Legos','lego','Legos to see'),tog('Built fast','fast','Built in a year or less, by the dates on record'),tog('Seems impossible','imp','Built in a year or less through months that average under 40\u00b0F there'),tog('Changing now','now','Changing right now'),tog('Pins to confirm','lead','Leads and rough pins'),tog('Old map','oldmap','Has an old map to lay over'))));
  /* how exciting a place is to find: at least so many stars (starN()). One row, one choice at a time: a tap on the one that is on
     takes it off. "+" is "and up" (the label read out says so): with the words the third chip wrapped at phone size. Chips and not a fourth select: one tap, and the row of selects below has no room for another on a phone. */
  fb.append(el('div',{class:'fgrp',id:'fg-stars'},el('div',{class:'chips'},el('span',{class:'lbl',text:'Stars'}),[3,4,5].map(n=>el('button',{class:'chip fstar',type:'button','data-n':String(n),title:n===5?'5 stars':n+' stars and up','aria-label':n===5?'5 stars':n+' stars and up','aria-pressed':F.stars===n?'true':'false',onclick:()=>{ F.stars=F.stars===n?0:n; refresh(); }},el('span',{class:'fst',text:'\u2605'.repeat(n)}),n===5?null:'+')))));
  fb.append(kindGroup());
  fb.append(chipGroup('fg-st','Left',STS,F.st,false,STSS,['standing','ruins','traces','marker','gone','water']));
  fb.append(chipGroup('fg-acc','Access',ACC,F.acc,false,ACCS));
  fb.append(chipGroup('fg-eff','Effort',EFF,F.eff,false,EFFS));
  const reg=el('select',{id:'f-reg','aria-label':'Region',onchange:e=>{F.reg=e.target.value;refresh();}},el('option',{value:'',text:'All regions'}),STATES.map(st=>{ const used=st.regions.filter(r=>BASE.some(x=>x.reg===r[0])); return used.length?el('optgroup',{label:st.name},used.map(r=>el('option',{value:r[0],text:r[1]}))):null; }));
  reg.value=F.reg;
  const max=el('select',{id:'f-max','aria-label':'Drive time',onchange:e=>{ /* with no start place there is nothing to count minutes from: it used to switch on, show "Filters 1" and leave every place in the list */
      if(+e.target.value&&!fromOK()){ e.target.value='0'; banner('Say where you start first: "Use my location" or "Choose a place" on the Places tab. Drive times count from there.',true,8000); return; } F.max=+e.target.value;refresh();}},[[0,'Any drive'],[15,'15 min or less'],[30,'30 min or less'],[45,'45 min or less'],[60,'1 hour or less'],[90,'1½ hours or less'],[120,'2 hours or less']].map(o=>el('option',{value:String(o[0]),text:o[1]})));
  max.value=String(F.max);
  fb.append(el('div',{class:'frow'},reg,max));
  /* the year a place dates from (yearOf: the first year in its dates), as a range: either end may be left empty. The quick picks only
     fill the two boxes. Typing waits a moment before the list is made again, and the panel is not rebuilt under the fingers. */
  const AGES=[['','Any age'],['0-1699','Before 1700'],['0-1799','Before 1800'],['1800-1849','1800 to 1849'],['1850-1899','1850 to 1899'],['1900-1919','1900 to 1919'],['1920-1945','1920 to 1945'],['1946-0','After 1945']];
  const yBox=(id,k,ph)=>{ const i=el('input',{type:'text',inputmode:'numeric',maxlength:'4',id:id,placeholder:ph,'aria-label':ph+' year',value:F[k]?String(F[k]):''});
    i.addEventListener('input',debounce(()=>{ const v=+i.value.replace(/\D/g,''); F[k]=(v>=1000&&v<=2100)?v:0; ageSync(); yearApply(); },350)); return i; };
  const age=el('select',{id:'f-age','aria-label':'Quick picks for the years',onchange:e=>{ if(e.target.value==='own') return; const m=e.target.value.split('-'); F.y0=+m[0]||0; F.y1=+m[1]||0; $('#f-y0').value=F.y0?String(F.y0):''; $('#f-y1').value=F.y1?String(F.y1):''; yearApply(); }},AGES.map(a=>el('option',{value:a[0],text:a[1]})));
  /* years typed by hand that match no quick pick: the list says so, where it would otherwise go on saying "Any age" */
  const own=el('option',{value:'own',text:'The years typed',hidden:''}); age.append(own);
  const ageSync=()=>{ const k=(F.y0||0)+'-'+(F.y1||0), hit=AGES.some(a=>a[0]===k); own.hidden=hit||!(F.y0||F.y1); age.value=!(F.y0||F.y1)?'':hit?k:'own'; };
  ageSync();
  fb.append(el('div',{class:'yrow'},el('span',{class:'lbl',text:'Years'}),yBox('f-y0','y0','from'),el('span',{text:'to'}),yBox('f-y1','y1','to'),age));
  /* seldom used: folded, and open by itself while one of them is on */
  const my=el('select',{id:'f-my','aria-label':'My progress',onchange:e=>{F.my=e.target.value;refresh();}},el('option',{value:'any',text:'Any progress'}),Object.keys(MY).map(k=>el('option',{value:k,text:MY[k]})),el('option',{value:'mine',text:'Places I added'}));
  my.value=F.my;
  let bs=null; if(BATCHES.length){ bs=el('select',{id:'f-batch','aria-label':'Added in',onchange:e=>{F.fresh=e.target.value;refresh();}},el('option',{value:'',text:'Added any time'}),BATCHES.slice().reverse().map(b=>el('option',{value:b.key,text:b.label+' ('+b.n+')'}))); bs.value=F.fresh; }
  const bt=el('select',{id:'f-bt','aria-label':'Build time on record',onchange:e=>{F.bt=e.target.value;refresh();}},el('option',{value:'',text:'Any build time'}),el('option',{value:'12',text:'Built in a year or less'}),el('option',{value:'24',text:'Built in up to 2 years'}),el('option',{value:'36',text:'Built in up to 3 years'}),el('option',{value:'any',text:'Any build time on record'}));
  bt.value=F.bt;
  const moreOn=!!(F.off||F.bt||F.stone||F.tip||F.mv||F.pub||F.hideDone||F.my!=='any'||(F.fresh&&!(last&&F.fresh===last.key)));
  const more=el('details',{class:'fmore',id:'f-more'},el('summary',{text:'More filters'}),
    el('div',{class:'chips'},tog('Words on the building','stone'),tog('From readers','tip','Sent in by readers'),tog('Pins to move','mv'),tog('Public land','pub','On open public land'),tog('Hide filmed & skipped','hideDone'),pref('offPlaces')&&OFFS&&OFFS.length?tog('Outside the rule','off','Only the places outside the Atlas\u2019s rule, which you switched on in Settings'):null),
    el('div',{class:'frow'},my,bs),el('div',{class:'frow'},bt));
  more.open=moreOn||moreOpen; more.querySelector('summary').addEventListener('click',()=>setTimeout(()=>{ moreOpen=more.open; },0));
  fb.append(more);
  /* the way out of the panel: close it and go to the list. It also says how many places there are, which the line above the list did */
  fb.append(el('div',{class:'row fdone'},el('button',{class:'btn pri',type:'button',id:'f-done',onclick:()=>{ $('#filters').open=false; syncFcount(); const t=$('#v-list'); if(t&&t.scrollIntoView) t.scrollIntoView({block:'start'}); }},doneText()),
    el('button',{class:'btn sm',type:'button',onclick:()=>{clearF();$('#q').value='';refresh();}},'Clear all filters')));
}

/* ---------- list ---------- */
let visible=[], listAll=false, listKey=''; const LISTCAP=120;
/* The list's order (January 2027). With 37,000 places one sort took 200 ms on a desk computer and most of a second on a phone, at
   every drawing of the list: each pair of places was compared by name with localeCompare, half a million times, and by stars through
   a function call. Now every place gets its sort values once, as numbers (sortBy), and a name's value is its rank among all the
   names, worked out once and again only when a name turns up that was not there (a pin of the reader's own, added or renamed).
   The order is the same as before: Intl.Collator() compares as localeCompare does, equal names have equal ranks, and places whose
   values are all equal keep the order they came in. Test: tools/sort_test.js. */
const COLL=new Intl.Collator();
function ranks(names){ const arr=[...names].sort(COLL.compare), m=new Map(); let r=0; arr.forEach((n,i)=>{ if(i&&COLL.compare(arr[i-1],n)!==0) r++; m.set(n,r); }); return m; }
let NRANK=new Map(), RRANK=null;
function nameRank(a){ let all=true; for(let i=0;i<a.length;i++){ if(!NRANK.has(a[i].name)){ all=false; break; } } if(all) return NRANK;
  const names=new Set(NRANK.keys()); sites().forEach(s=>names.add(s.name)); a.forEach(s=>names.add(s.name)); NRANK=ranks(names); return NRANK; }
function regRank(s){ if(!RRANK) RRANK=ranks(new Set(Object.keys(REG).map(k=>REG[k]||'').concat(['']))); return RRANK.get(REG[s.reg]||''); }
/* sorts a in place by the values the functions in keys give, first key first; a value that is not a number counts as a tie on that key */
function sortBy(a,keys){ const n=a.length, K=keys.map(f=>{ const v=new Float64Array(n); for(let i=0;i<n;i++) v[i]=f(a[i]); return v; }), m=K.length, ix=new Array(n); for(let i=0;i<n;i++) ix[i]=i;
  ix.sort((i,j)=>{ for(let q=0;q<m;q++){ const d=K[q][i]-K[q][j]; if(d) return d; } return i-j; });
  const out=ix.map(i=>a[i]); for(let i=0;i<n;i++) a[i]=out[i]; return a; }
function sortSites(a){
  const ok=fromOK(), k=!ok&&U.ui.sort==='time'?'reg':U.ui.sort;      /* 'stars' needs no start place: it falls back to the name inside one rating */      /* nowhere to count from yet: by region, then name */
  if(F.line){ a.sort((x,y)=>F.line.ord.get(x.id)-F.line.ord.get(y.id)); return a; }
  const T=s=>ok?dtl(s).min:0, NR=nameRank(a), N=s=>NR.get(s.name);
  if(k==='name') sortBy(a,[N]);
  else if(k==='reg') sortBy(a,[regRank,N]);
  else if(k==='bt') sortBy(a,[s=>s.bd&&s.bd.hi!=null?s.bd.hi:1e9,s=>(s.bd&&s.bd.lo)||0,N]);      /* build time, shortest first; places with none on record come last */
  else if(k==='left') sortBy(a,[s=>STRANK[s.st],T,N]);
  else if(k==='stars') sortBy(a,[s=>-starN(s),T,N]);      /* most stars first; inside one rating the nearest, or by name with nowhere to count from */
  else sortBy(a,[T]);
  if(F.q) sortBy(a,[qTier]);      /* the sort keeps the chosen order inside each tier */
  return a;
}
/* Shown at the head of the list, and in the trip builder, until there is a start place. */
function startCard(must){ const pick=()=>{ openSettings(); setTimeout(()=>{ const n=$('#set-home'); if(n){ n.scrollIntoView({block:'center'}); n.focus(); } },80); };
  return el('div',{class:'startcard',id:'startcard'},
    el('b',{text:'Where are you starting from?'}),
    el('p',{text:'Drive times and "nearest first" count from there.'}),
    el('div',{class:'row'},
      el('button',{class:'btn sm',type:'button',id:'sc-me',onclick:()=>{ if(!map){ banner('Your location needs the map, and the map has not loaded. Choose a place instead.',true,7000); return; } if(geo.id===null){ geo.wide=true; locate(); } }},'Use my location'),
      el('button',{class:'btn sm',type:'button',id:'sc-pick',onclick:pick},'Choose a place'),
      must?null:el('button',{class:'later',type:'button',id:'sc-no',onclick:()=>{ U.ui.noStart=1; save(); renderList(); }},'Not now'))); }
/* the little shape beside a name, the same as the pin: a star for standing, a ring for nothing left, a diamond for a place of the reader's own */
/* The icon of a kind of place as an element, px wide, in the kind's colour: solid; st 'ruin' half filled; st 'gone' in outline. As
   pinIcon() draws the pin on the map. Used by the Guide's legend and by dot(). */
function glyphEl(k,px,st){ const G=glyphOf(k), c=inkOf((CAT[k]||CAT.landmark)[1]), x=el('span',{style:'flex:none;display:inline-flex'}), fr=G.nz?'':' fill-rule="evenodd"',
      full=G.f?'<path d="'+G.f+'" fill="'+c+'"'+fr+'/>':'<path d="'+G.s+'" fill="none" stroke="'+c+'" stroke-width="'+G.w+'" stroke-linecap="round" stroke-linejoin="round"/>', line=G.f?'<path d="'+G.f+'" fill="#fff" stroke="'+c+'" stroke-width="1.5" stroke-linejoin="round"'+fr+'/>':'<path d="'+G.s+'" fill="none" stroke="'+c+'" stroke-width="'+G.w+'" stroke-linecap="round" stroke-linejoin="round"'+(st==='ruin'?' opacity=".4"':' stroke-dasharray="3 2.6"')+'/>';      /* a kind drawn in line: ruins faint above and whole below, nothing left in dashes, as pinDraw() paints them */
    x.innerHTML='<svg class="gl" viewBox="0 0 24 24" width="'+px+'" height="'+px+'" aria-hidden="true" style="overflow:visible">'+(st?line+(st==='ruin'?'<svg x="-3" y="12.6" width="30" height="14.4" viewBox="-3 12.6 30 14.4">'+full+'</svg>':''):full)+'</svg>'; return x; }
/* The mark before a place's name in a list (the list of places, "Close by" and the badges on a place page): the icon of its kind, as its
   pin is on the map, solid for a place still standing, half filled for ruins and traces, in outline when nothing is left (the owner,
   December 25, 2026: the list "still uses the stars and stuff for locations ... it would be good if it showed like the icon it
   actually used"). full: solid whatever is left, for the badge that names the kind. With the old look chosen in Settings ("Stars
   and dots"), or "Pins as one picture" off, it is the star, circle or ring it was; a place of the reader's own stays a diamond, as its pin does. */
function dot(s,full){ if(pref('dots')&&pref('pinLook')!=='star'&&!s.mine){ const x=glyphEl(CAT[s.cat]?s.cat:'landmark',16,full||s.st==='standing'?'':HOLLOW[s.st]?'gone':'ruin'); x.className='gdot'; return x; }
  return el('span',{class:'dot'+(HOLLOW[s.st]?' hollow':'')+(s.mine?' mine':s.st==='standing'?' star':''),style:'--c:'+((CAT[s.cat]||CAT.landmark)[1])}); }
function renderList(){
  listFrom=nearFrom();
  { const o=$('#sort').options[0], n=homeObj().name||'your start'; o.textContent=nearAt?'Nearest to you':!homePicked()?'Nearest first':'Nearest to '+(n.length>20?n.slice(0,19)+'…':n); }
  { const slot=$('#startslot'); if(slot){ slot.textContent=''; if(!fromOK()&&!U.ui.noStart) slot.append(startCard()); } }
  visible=sortSites(sites().filter(match));
  oddSync();      /* an odd find's dot goes with its place when the filters hide it */
  const ul=$('#list'); ul.textContent='';
  syncFcount();
  { const c=$('#count'), on=activeCount()>0; c.hidden=!on; c.textContent=on?visible.length+' match':visible.length+' places'; }      /* with nothing on there is no count above the list: the Filters panel's way out says how many places there are */
  { const fd=$('#f-done'); if(fd) fd.textContent=doneText(); }
  yearsBar();
  const lc=$('#linechip'); lc.textContent=''; lc.hidden=!F.line; if(F.line){ lc.append(el('span',{class:'chip','aria-pressed':'true'},el('span',{class:'sw',style:'--c:'+LK[F.line.k][1]}),'Along '+F.line.label,el('button',{type:'button',class:'x','aria-label':'Stop following this line',onclick:()=>{setLine(null);refresh();}},'✕'))); }
  if(F.arch){ lc.hidden=false; lc.append(el('span',{class:'chip','aria-pressed':'true'},'By '+F.arch,el('button',{type:'button',class:'x','aria-label':'Stop showing only this name',onclick:()=>{F.arch='';refresh();}},'✕'))); }
  if(F.says){ lc.hidden=false; lc.append(el('span',{class:'chip','aria-pressed':'true'},'Says: '+(STONEK[F.says]||F.says),el('button',{type:'button',class:'x','aria-label':'Stop showing only this kind of wording',onclick:()=>{F.says='';refresh();}},'✕'))); }
  /* places that fit the search and the filters but are kept off by the setting: say so, or a search for one looks like a gap in the Atlas */
  const hid=pref('hideGone')?sites().filter(s=>goneHid(s)&&match0(s)).length:0;
  const hidRow=()=>el('li',{class:'pad hidnote'},el('span',{text:hid+(hid===1?' place':' places')+' with nothing to see '+(hid===1?'is':'are')+' hidden by your setting.'}),el('button',{class:'btn sm',type:'button',id:'hid-show',onclick:()=>{ setPref('hideGone',false); banner('Showing them again. Settings has the switch.',false,5000); }},'Show them'));
  if(!visible.length){ ul.append(el('li',{class:'empty pad'},hid?'Nothing else matches.':'Nothing matches. Clear a filter or two.')); if(hid) ul.append(hidRow()); return; }
  /* a long list is shown in two steps: the first 120 rows now, the rest when asked for. The map shows every pin either way. */
  const key=visible.length+'|'+(visible[0]?visible[0].id:'')+'|'+F.q; if(key!==listKey){ listKey=key; listAll=false; }
  const btOn=U.ui.sort==='bt'||!!F.bt||F.fast||F.imp;      /* while build times are being looked at, each row says its own ("Built in 11 months") */
  const frag=document.createDocumentFragment(), rows=listAll?visible:visible.slice(0,LISTCAP);
  if(sel&&!listAll&&rows.indexOf(sel)<0&&visible.indexOf(sel)>=0) rows.push(sel);
  rows.forEach(s=>{
    const d=dtl(s), my=U.status[s.id], far=fromOK();
    frag.append(el('li',null,el('button',{class:'item pad'+(sel&&sel.id===s.id?' cur':''),type:'button','data-id':s.id,onclick:()=>select(s,true)},
      dot(s),
      el('span',null,el('b',{text:s.name,'data-stars':starN(s)>=4?starWords(s):null}),el('small',{text:rowBits(s,btOn&&s.bd&&s.bd.hi!=null?String(s.bd.t).split(':')[0]:'')}),
        el('small',null,STS[s.st],s.now?' · changing now':'',s.prec==='area'?' · rough pin':'',s.tip?' · from a reader':'',isFav(s.id)?' · \u2665 favourite':'',my?' · '+MY[my]:'',U.trip.indexOf(s.id)>=0?' · in trip':'')),
      far?el('span',{class:'mins'},(d.est?'~':'')+fmtMin(d.min),el('i',{text:miTxt(d.mi)})):null)));
  });
  ul.append(frag);
  if(rows.length<visible.length) ul.append(el('li',{class:'pad'},el('button',{class:'btn',type:'button',id:'list-more',onclick:()=>{ listAll=true; renderList(); }},'Show the other '+(visible.length-rows.length)+' places')));
  else if(hid) ul.append(hidRow());
}

/* ---------- map ---------- */
let clusLayer=null;
let map=null, sel=null, markers=new Map(), baseLayer=null, cmpLayer=null, histLayer=null, selShapes=[], homeMarker=null, schematic=false, adding=false, pickingHome=false;
const stage=$('#stage');
{ const n=$('#loadnote'); if(n) n.remove(); }      /* the words the page shows while it is still arriving (app.body.html); this script running means it has */
{ const mb=$('#mapback'); if(mb) mb.addEventListener('click',()=>backFromPlace()); }      /* Back, floating on the map while a place is open */
const W=20037508.342789244;
let FnLayer=null;
const YEARS=['Latest','2025','2024','2023','2022','2021','2020','2018','2017','2016','2015','2014','2013','2012','2011','2010','2009','2008','2007','2006','2005','2004','2003','2002','2001','2000','napp'];
const LIGHT={nw:['Sun from northwest',315,40,2],ne:['Sun from northeast',45,40,2],low:['Low evening sun',300,18,3],s:['Sun from south',180,35,2]};
/* The LiDAR light, one tap away (the owner, December 5, 2026: "there should be a toggle for light direction that also pops up ... I haven't
   actually tested that at all yet because it's buried in the settings"). While LiDAR shows, as the map or as the compared layer, a small bar
   floats over the map above the layer bar (#lightf); its button names the light and each tap takes the next. Map options keeps its own list. */
const LIGHT_SHORT={nw:'From NW',ne:'From NE',low:'Low sun',s:'From S'};
function lightSet(k){ if(!LIGHT[k]) k='nw'; U.ui.light=k; save(); dlog('set','light='+k); if(U.ui.base==='lidar') setBase('lidar'); if(cmp.on&&cmp.key==='lidar') setCmp(); lightFloat(); const o=document.getElementById('lidar-light'); if(o) o.value=k; }
function lightFloat(){ const f=document.getElementById('lightf'); if(!f) return; const on=!!map&&!schematic&&(U.ui.base==='lidar'||(cmp.on&&cmp.key==='lidar')); f.hidden=!on; if(!on) return;
  document.getElementById('lightf-b').textContent=LIGHT_SHORT[U.ui.light]||LIGHT_SHORT.nw;
  const fd=document.getElementById('fade'), hf=document.getElementById('histf'); f.classList.toggle('up',!!((fd&&!fd.hidden)||(hf&&!hf.hidden))); }      /* above the strength slider when that is out */
/* which state a map tile is in: New York's eastern border as [latitude, longitude] steps */
/* which state a point is in: point-in-polygon on simplified Census outlines (they include coastal water, so harbor islands count) */
const OUTL=D.outlines||{}, regMemo=new Map();
function inRing(r,x,y){ let ins=false; for(let i=0,n=r.length/2,j=n-1;i<n;j=i++){ const xi=r[2*i],yi=r[2*i+1],xj=r[2*j],yj=r[2*j+1]; if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi) ins=!ins; } return ins; }
function regionOf(lat,lon){
  const key=lat.toFixed(3)+','+lon.toFixed(3); let v=regMemo.get(key); if(v) return v;
  v='other'; for(const k in OUTL){ if(OUTL[k].some(r=>inRing(r,lon,lat))){ v=k; break; } }
  if(v==='other'){ /* just off the edge of an outline: take the nearest state within about 3 km */
    let best=0.0009; for(const k in OUTL) OUTL[k].forEach(r=>{ for(let i=0;i<r.length;i+=2){ const dx=(r[i]-lon)*0.74, dy=r[i+1]-lat, d=dx*dx+dy*dy; if(d<best){ best=d; v=k; } } }); }
  if(regMemo.size>4000) regMemo.clear(); regMemo.set(key,v); return v; }
function tileCenter(c){ const n=Math.pow(2,c.z); return [Math.atan(Math.sinh(Math.PI*(1-2*(c.y+0.5)/n)))*180/Math.PI,(c.x+0.5)/n*360-180]; }
let PXM=1;   /* 2 while a big tile's address is being built (FnLayer, below) */
/* fmt 'jpgpng' (image services only): a JPEG where the service has the whole square, a see-through PNG where it has holes */
function exportUrl(base,c,extra,fmt){ const n=Math.pow(2,c.z),r=2*W/n,x0=-W+c.x*r,y1=W-c.y*r,px=PXQ()*PXM;
  return base+'?bbox='+[x0,y1-r,x0+r,y1].map(v=>v.toFixed(2)).join(',')+'&bboxSR=3857&imageSR=3857&size='+px+','+px+'&format='+(fmt||'jpg')+'&f=image'+(extra||''); }
function xyz(tpl,c,maxN){ let z=c.z,x=c.x,y=c.y,dz=0; if(z>maxN){ dz=z-maxN; x=x>>dz; y=y>>dz; z=maxN; }
  const u=tpl.replace('{z}',z).replace('{y}',y).replace('{x}',x); return dz?{url:u,dz:dz,ox:c.x-(x<<dz),oy:c.y-(y<<dz)}:u; }
const RIG='https://maps.edc.uri.edu/rigis/rest/services/', RILEAF=RIG+'IMG/RI_202603_RGB_3in_web/ImageServer/exportImage', RIDEM=RIG+'TOPO/Elevation_2022_Lidar_web/ImageServer/exportImage';
const hsRule=g=>'&interpolation=RSP_BilinearInterpolation&renderingRule='+encodeURIComponent(JSON.stringify({rasterFunction:'Hillshade',rasterFunctionArguments:{Azimuth:g[1],Altitude:g[2],ZFactor:g[3]},variableName:'DEM'}));
const NYHS='https://elevation.its.ny.gov/arcgis/rest/services/NYS_Statewide_Hillshade/MapServer/export', NYDEM='https://elevation.its.ny.gov/arcgis/rest/services/Latest_DEM/ImageServer/exportImage';
const WORLDIMG='https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}';
/* State flights beyond the first four. Ready-cut tiles: New Jersey 2020, Connecticut spring 2023, New Hampshire spring 2021-22.
   Cut to order: Kansas 2024 (about a second a tile), Maine's statewide mosaic (one to two seconds, and it has holes in the
   north woods), Pennsylvania 2021-23 (three to nine seconds a tile: the slowest server here). */
const NJLEAF='https://maps.nj.gov/arcgis/rest/services/Basemap/Orthos_Natural_2020_NJ_WM/MapServer/tile/{z}/{y}/{x}',
  CTLEAF='https://cteco.uconn.edu/ctraster/rest/services/images/Ortho_2023_tiled/ImageServer/tile/{z}/{y}/{x}',
  NHLEAF='https://nhgeodata.unh.edu/image/rest/services/ImageServices/NH_2021_2022_6in_tiled/ImageServer/tile/{z}/{y}/{x}',
  KSLEAF='https://services.kgs.ku.edu/arcgis7/rest/services/IMAGERY_STATEWIDE/NG911_Imagery_2024/ImageServer/exportImage',
  MELEAF='https://gis.maine.gov/image/rest/services/Misc/MaineOrthoimageryAggregate/ImageServer/exportImage',
  PALEAF='https://imagery.pasda.psu.edu/arcgis/rest/services/pasda/PEMAImagery2021_2023/MapServer/export';
function leafUrl(c){
  /* zoomed far out, a state flight and the world imagery look the same; the world imagery is ready-cut tiles that arrive at
     once and has no white blocks beyond a state's edge. An older flight, picked by year, is kept from zoom 9. */
  const z=c.gz||c.z;                                   /* the map's zoom: one more than a big tile's own (FnLayer._req) */
  if(z<(U.ui.year==='Latest'?11:9)) return xyz(WORLDIMG,c,19);
  const p=tileCenter(c), r=regionOf(p[0],p[1]);
  if(r==='ny') return exportUrl('https://orthos.its.ny.gov/arcgis/rest/services/wms/'+U.ui.year+'/MapServer/export',c);
  if(r==='ma') return xyz('https://tiles.arcgis.com/tiles/hGdibHYSPO59RG1h/arcgis/rest/services/orthos2023/MapServer/tile/{z}/{y}/{x}',c,20);
  if(r==='vt') return xyz('https://maps.vcgi.vermont.gov/arcgis/rest/services/EGC_services/IMG_VCGI_CLR_WM_CACHE/ImageServer/tile/{z}/{y}/{x}',c,19);
  if(r==='ri'&&z>=12) return exportUrl(RILEAF,c);
  if(z>=12){ if(r==='nj') return xyz(NJLEAF,c,20); if(r==='ct') return xyz(CTLEAF,c,20); if(r==='nh') return xyz(NHLEAF,c,20); }
  if(z>=14){ if(r==='ks') return exportUrl(KSLEAF,c,'','jpgpng'); if(r==='pa') return exportUrl(PALEAF,c,'&layers=show:3'); }     /* layer 3 is the picture alone: layer 0 draws the tiles' outlines over it */
  if(r==='me'&&z>=15) return exportUrl(MELEAF,c,'&bandIds=0,1,2','jpgpng');
  return xyz(WORLDIMG,c,19); }
const WORLDHS='https://services.arcgisonline.com/arcgis/rest/services/Elevation/World_Hillshade/MapServer/tile/{z}/{y}/{x}';
const CTHS='https://cteco.uconn.edu/ctraster/rest/services/elevation/Hillshade/ImageServer/exportImage',
  NHDEM='https://nhgeodata.unh.edu/image/rest/services/ImageServices/LiDAR_Bare_Earth_DEM_NH_2022/ImageServer/exportImage',
  MEDEM='https://gis.maine.gov/image/rest/services/DEM/Maine_Elevation_DEM_Statewide/ImageServer/exportImage',
  USDEM='https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage',
  CANADA={on:1,qc:1,nb:1,ns:1,pe:1,nl:1,mb:1,sk:1,ab:1,bc:1};
function lidarUrl(c){ const z=c.gz||c.z; if(z<9) return xyz(WORLDHS,c,15);
  const p=tileCenter(c), r=regionOf(p[0],p[1]);
  if(r==='ny'){ if(z<14) return exportUrl(NYHS,c); const g=LIGHT[U.ui.light]||LIGHT.nw;
    return exportUrl(NYDEM,c,hsRule(g)); }
  if(r==='ri'&&z>=11) return exportUrl(RIDEM,c,hsRule(LIGHT[U.ui.light]||LIGHT.nw));
  if(r==='ma') return xyz('https://tiles.arcgis.com/tiles/hGdibHYSPO59RG1h/arcgis/rest/services/LiDAR_ShadedRelief/MapServer/tile/{z}/{y}/{x}',c,18);
  if(r==='vt') return xyz('https://maps.vcgi.vermont.gov/arcgis/rest/services/EGC_services/IMG_VCGI_LIDARHILLSHD_WM_CACHE_v1/ImageServer/tile/{z}/{y}/{x}',c,19);
  if(z>=14){ const g=LIGHT[U.ui.light]||LIGHT.nw;
    if(r==='ct') return exportUrl(CTHS,c,'','jpgpng');                       /* drawn by the state with the sun in the northwest: the light setting does not move it */
    if(r==='nh') return exportUrl(NHDEM,c,hsRule(g),'jpgpng');
    if(r==='me') return exportUrl(MEDEM,c,hsRule(g),'jpgpng');
    /* every other state: the national elevation service has 1-metre LiDAR for most of the country. It takes three to ten
       seconds a tile, so it starts only where the world hillshade's ready-cut tiles run out of detail. */
    if(z>=16&&r!=='other'&&!CANADA[r]) return exportUrl(USDEM,c,hsRule(g),'jpgpng'); }
  return xyz(WORLDHS,c,15); }
/* Who to credit depends on the ground in view: one short line for the states on screen, not every state's office at once. */
const CREDIT={leaf:{ny:'NYS ITS',ma:'MassGIS',vt:'VCGI',ri:'RIGIS',nj:'NJ Office of GIS',ct:'CT ECO',nh:'NH GRANIT',pa:'PEMA, PASDA',me:'Maine GeoLibrary',ks:'Kansas NG911, DASC'},
  lidar:{ny:'NYS ITS',ma:'MassGIS',vt:'VCGI',ri:'RIGIS',ct:'CT ECO',nh:'NH GRANIT',me:'Maine GeoLibrary'}};
function creditFor(kind){ return m=>{ const b=m.getBounds(), c=m.getCenter(), out=[];
  [[c.lat,c.lng],[b.getNorth(),b.getWest()],[b.getNorth(),b.getEast()],[b.getSouth(),b.getWest()],[b.getSouth(),b.getEast()]].forEach(p=>{ const r=regionOf(p[0],p[1]);
    const t=CREDIT[kind][r]||(kind==='lidar'&&r!=='other'&&!CANADA[r]?'USGS 3DEP':''); if(t&&out.indexOf(t)<0) out.push(t); });
  out.push('Esri'); return out.join(', '); }; }
const LD={
  streets:{n:'Streets',d:'Roads and place names',mk:p=>L.tileLayer('https://services.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',{pane:p,maxZoom:20,maxNativeZoom:19,attribution:'Esri, HERE, Garmin, USGS'})},
  leaf:{n:'Leaf-off aerial',d:'State spring flights. The ground shows through bare trees',mk:p=>new FnLayer('',bigOpt({pane:p,maxZoom:20,ghost:true,fn:leafUrl,fast:c=>xyz(WORLDIMG,c,19),credit:creditFor('leaf')}))},
  lidar:{n:'LiDAR terrain',d:'Bare ground with the trees stripped off. Sharpens to 1 m as you zoom in',mk:p=>new FnLayer('',bigOpt({pane:p,maxZoom:20,ghost:true,fn:lidarUrl,fast:c=>xyz(WORLDHS,c,15),credit:creditFor('lidar')}))},
  sat:{n:'Satellite',d:'World imagery, usually leaves on',mk:p=>L.tileLayer('https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{pane:p,maxZoom:20,maxNativeZoom:19,attribution:'Esri, Maxar, Earthstar Geographics'})},
  topo:{n:'USGS topo, current',d:'Contours, streams and trails',mk:p=>new CachedXYZ('https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}',{pane:p,maxZoom:20,maxNativeZoom:16,attribution:'USGS The National Map'})},
  oldtopo:{n:'USGS topo, 1940s–80s',d:'Scanned paper quads. Purple marks later photo-revisions',mk:p=>L.tileLayer('https://services.arcgisonline.com/ArcGIS/rest/services/USA_Topo_Maps/MapServer/tile/{z}/{y}/{x}',{pane:p,maxZoom:20,maxNativeZoom:15,attribution:'USGS, National Geographic, i-cubed'})}
};
/* Compare: a second layer over the map, either behind a divider you drag ('swipe') or lying over it, see-through ('fade',
   called Overlay on the page). What was chosen is kept (U.ui.cmp): on or off, which way, which layer, how strong. */
let cmp=Object.assign({on:false,key:'lidar',mode:'swipe',x:0.5,op:0.6},(U.ui&&U.ui.cmp)||{}); cmp.x=0.5; if(cmp.mode!=='fade') cmp.mode='swipe'; cmp.op=Math.min(1,Math.max(0.1,+cmp.op||0.6));
function cmpSave(){ U.ui.cmp={on:!!cmp.on,key:cmp.key,mode:cmp.mode,op:cmp.op}; save(); }

/* tile cache: keeps every slow state-server tile in this browser */
const TTL=30*864e5, AUTOMAX=150*1048576;
const TC={db:null,mem:new Map(),memMax:250,pending:new Map(),size:0,pinSize:0,pinN:0,fetchOk:0,fetchFail:0,directOk:0,off:false};
function tcOpen(){ if(TC.db) return TC.db; TC.db=new Promise(res=>{ try{ const r=indexedDB.open('lost-hidden-atlas-tiles',1);
  r.onupgradeneeded=()=>{ const st=r.result.createObjectStore('t',{keyPath:'k'}); st.createIndex('t','t'); };
  r.onsuccess=()=>res(r.result); r.onerror=()=>res(null); r.onblocked=()=>res(null); }catch(e){ res(null); } }); return TC.db; }
function memPut(k,b){ TC.mem.delete(k); TC.mem.set(k,b); if(TC.mem.size>TC.memMax) TC.mem.delete(TC.mem.keys().next().value); }
async function tcGet(k,needPin){
  if(!needPin){ const m=TC.mem.get(k); if(m){ memPut(k,m); return m; } }
  const db=await tcOpen(); if(!db) return null;
  return new Promise(res=>{ try{ const q=db.transaction('t').objectStore('t').get(k);
    q.onsuccess=()=>{ const v=q.result; if(v&&(v.p||Date.now()-v.t<TTL)){ memPut(k,v.b); if(needPin&&!v.p) tcPut(k,v.b,true,v.s); res(v.b); } else res(null); };
    q.onerror=()=>res(null); }catch(e){ res(null); } }); }
async function tcPut(k,b,pin,wasSize){
  memPut(k,b); const db=await tcOpen(); if(!db) return;
  try{ const tx=db.transaction('t','readwrite'), st=tx.objectStore('t');
    if(pin){ st.put({k:k,b:b,t:Date.now(),s:b.size,p:1}); TC.pinSize+=b.size; TC.pinN++; if(wasSize) TC.size-=wasSize; }
    else { const g=st.get(k); g.onsuccess=()=>{ const o=g.result; st.put({k:k,b:b,t:Date.now(),s:b.size,p:o&&o.p?1:0}); if(!(o&&o.p)) TC.size+=b.size; }; }
  }catch(e){}
  if(TC.size>AUTOMAX) tcTrim(); }
let trimming=false;
async function tcTrim(){ if(trimming) return; trimming=true; const db=await tcOpen(); if(!db){ trimming=false; return; }
  try{ const tx=db.transaction('t','readwrite'), cur=tx.objectStore('t').index('t').openCursor();
    cur.onsuccess=()=>{ const c=cur.result; if(!c||TC.size<AUTOMAX*0.7) return; if(!c.value.p){ TC.size-=c.value.s; c.delete(); } c.continue(); };
    tx.oncomplete=tx.onabort=()=>{ trimming=false; }; }catch(e){ trimming=false; } }
async function tcScan(){ const db=await tcOpen(); if(!db) return; TC.size=0; TC.pinSize=0; TC.pinN=0;
  return new Promise(res=>{ try{ const cur=db.transaction('t').objectStore('t').openCursor();
    cur.onsuccess=()=>{ const c=cur.result; if(!c){ res(); return; } const v=c.value; if(v.p){ TC.pinSize+=v.s; TC.pinN++; } else TC.size+=v.s; c.continue(); };
    cur.onerror=()=>res(); }catch(e){ res(); } }); }
async function tcClear(){ TC.mem.clear(); const db=await tcOpen(); if(!db) return; await new Promise(res=>{ try{ const tx=db.transaction('t','readwrite'); tx.objectStore('t').clear(); tx.oncomplete=tx.onerror=()=>res(); }catch(e){ res(); } }); TC.size=TC.pinSize=TC.pinN=0; }
/* Fetching tiles. The state servers are slow, and about one request in thirty simply hangs for 15 seconds. So:
   - a request that has not answered in a few seconds is dropped and asked again (three tries, each allowed longer);
   - only a few run at a time for each server, the newest first, so what the map shows NOW is fetched before what it showed
     a moment ago;
   - a tile the map no longer wants (you zoomed on) is never asked for at all. */
const TQ={q:[],run:new Map(),max:8,avg:900,hav:new Map(),retried:0,dropped:0};
const tqHost=u=>{ const m=/^https?:\/\/([^/]+)/.exec(u); return m?m[1]:''; };
/* How long a tile usually takes is kept for each server: the national elevation service and Pennsylvania's aerials take
   several seconds a tile, and must be given that long without making the wait on a quick server longer. */
const SLOWHOST={'elevation.nationalmap.gov':3000,'imagery.pasda.psu.edu':3500};
const tqAvg=h=>TQ.hav.has(h)?TQ.hav.get(h):(SLOWHOST[h]||TQ.avg);
async function fetchTile(url){ let err=null; const h=tqHost(url);
  for(let k=0;k<3;k++){ const ac=typeof AbortController==='function'?new AbortController():null, lim=Math.min(20000,Math.max(5000,tqAvg(h)*5)*(k+1)), t0=Date.now(), tm=ac?setTimeout(()=>ac.abort(),lim):0;
    if(k) TQ.retried++;
    try{ const r=await fetch(url,{mode:'cors',credentials:'omit',signal:ac?ac.signal:undefined});
      if(!r.ok){ err=new Error('http '+r.status); if(r.status<500&&r.status!==429) break; continue; }
      const ct=r.headers.get('content-type')||''; if(ct.indexOf('image')<0&&ct.indexOf('octet-stream')<0){ err=new Error('not an image'); break; }
      const b=await r.blob(); TQ.hav.set(h,tqAvg(h)*0.9+(Date.now()-t0)*0.1); return b; }
    catch(e){ err=e; if(navigator.onLine===false) break;
      if(e.name==='AbortError') TQ.hav.set(h,Math.max(tqAvg(h),lim/3));                        /* on a slow connection, wait longer next time and do not ask twice */
      else if(k>=1) break; }                                                          /* a hang is tried three times; any other failure twice */
    finally{ clearTimeout(tm); } }
  throw err||new Error('tile failed'); }
function tqPump(){
  for(let i=TQ.q.length-1;i>=0;i--){ const j=TQ.q[i];
    if(!j.keep&&j.wants.length&&!j.wants.some(w=>w())){ TQ.q.splice(i,1); TQ.dropped++; j.rej(new Error('dropped')); continue; }
    const h=tqHost(j.url), n=TQ.run.get(h)||0; if(n>=TQ.max) continue;
    TQ.q.splice(i,1); TQ.run.set(h,n+1);
    fetchTile(j.url).then(j.res,j.rej).then(()=>{ TQ.run.set(h,Math.max(0,(TQ.run.get(h)||1)-1)); tqPump(); }); } }
/* want: a function that says whether the map still shows this tile. Leave it out for a tile that must be fetched whatever
   happens (saving an area for offline). */
async function tileBlob(url,pin,want){
  const hit=await tcGet(url,pin); if(hit) return hit;
  let j=TC.pending.get(url);
  if(j){ if(want) j.wants.push(want); else j.keep=true; const b=await j.pr; if(b&&pin) tcPut(url,b,true,b.size); return b; }
  j={url:url,wants:want?[want]:[],keep:!want}; j.pr=new Promise((res,rej)=>{ j.res=res; j.rej=rej; }); TC.pending.set(url,j); TQ.q.push(j); tqPump();
  try{ const b=await j.pr; TC.fetchOk++; tcPut(url,b,!!pin); return b; }
  catch(e){ if(e.message!=='dropped') TC.fetchFail++; throw e; }
  finally{ TC.pending.delete(url); } }
const CacheMixin={ createTile:function(c,done){
  const img=document.createElement('img'); img.alt=''; img.setAttribute('role','presentation'); const url=this.getTileUrl(c);
  const direct=()=>{ img.onload=()=>{ TC.directOk++; if(TC.fetchOk===0&&TC.fetchFail>=4&&TC.directOk>=4) TC.off=true; done(null,img); }; img.onerror=e=>done(e,img); img.src=url; };
  if(TC.off){ direct(); return img; }
  tileBlob(url,false,()=>img.isConnected!==false).then(b=>{ img._gap=b.type==='image/png'; const u=URL.createObjectURL(b); img.onload=()=>{ URL.revokeObjectURL(u); done(null,img); }; img.onerror=()=>{ URL.revokeObjectURL(u); done(new Error('bad tile'),img); }; img.src=u; },
    e=>{ if(e&&e.message==='dropped') return;                                       /* the map moved on before its turn came */
      if(navigator.onLine===false){ done(new Error('offline'),img); } else direct(); });
  return img; } };
/* A wide screen at ordinary sharpness needs sixty or more 256-pixel tiles for one view. There the slow layers are asked for
   in 512-pixel tiles, a quarter as many requests for the same picture. Decided once from the screen, not the window, so
   an area saved for offline matches what is shown later. */
const BIGT=(()=>{ try{ return (window.devicePixelRatio||1)<=1.4&&Math.max(screen.width||0,screen.height||0)>=1200; }catch(e){ return false; } })();
const bigOpt=o=>BIGT?Object.assign(o,{big:true,tileSize:512,zoomOffset:-1}):o;
let CachedXYZ=null, cspBlocked=false;
document.addEventListener('securitypolicyviolation',e=>{ const d=(e.effectiveDirective||e.violatedDirective||''); if(/img-src|default-src/.test(d)) cspBlocked=true; });
const PXQ=()=>(window.devicePixelRatio||1)>1.4?512:256;

/* save an area for offline */
const OFF=[['leaf',14,18],['lidar',15,18],['topo',13,16]], OFFR=500;
let saving=null;
function tilesAround(p,z,rm){ const n=Math.pow(2,z), dy=rm/111320, dx=rm/(111320*Math.cos(rad(p.lat)));
  const tx=lon=>Math.floor((lon+180)/360*n), ty=la=>{ const r=rad(la); return Math.floor((1-Math.log(Math.tan(r)+1/Math.cos(r))/Math.PI)/2*n); };
  const out=[]; for(let x=tx(p.lon-dx);x<=tx(p.lon+dx);x++) for(let y=ty(p.lat+dy);y<=ty(p.lat-dy);y++) out.push([x,y]); return out; }
function offlineUrls(pts){ const set=new Set();
  OFF.forEach(o=>{ const lyr=LD[o[0]].mk('tilePane'); for(let z=o[1];z<=o[2];z++){ lyr._tileZoom=z; pts.forEach(p=>tilesAround(p,z,OFFR).forEach(t=>set.add(lyr.saveUrl?lyr.saveUrl(t[0],t[1],z):lyr.getTileUrl({x:t[0],y:t[1],z:z})))); } });
  return Array.from(set); }
async function saveArea(id,urls){
  const tok={id:id,cancel:false,done:0,n:urls.length,bytes:0,fail:0,render:null}; saving=tok; let i=0;
  try{ if(navigator.storage&&navigator.storage.persist) navigator.storage.persist(); }catch(e){}
  const upd=()=>{ if(tok.render) tok.render(); };
  const worker=async()=>{ while(i<urls.length&&!tok.cancel){ const u=urls[i++]; try{ const b=await tileBlob(u,true); tok.bytes+=b.size; }catch(e){ tok.fail++; } tok.done++; upd(); } };
  await Promise.all([worker(),worker(),worker(),worker()]); saving=null; tok.finished=true; upd(); return tok; }
const mb=b=>(b/1048576).toFixed(b<10485760?1:0)+' MB';
/* "Save this map view": every leaf-off, LiDAR and USGS topo tile inside what the map shows, down to a chosen zoom */
const VIEWMAX=4500; let viewOpen=false, viewCap=17;
function viewUrls(b,cap){ const set=new Set(), rr=x=>rad(x);
  OFF.forEach(o=>{ const lyr=LD[o[0]].mk('tilePane'); for(let z=o[1];z<=Math.min(o[2],cap);z++){ lyr._tileZoom=z; const n=Math.pow(2,z), tx=lon=>Math.floor((lon+180)/360*n), ty=la=>{ const r=rr(la); return Math.floor((1-Math.log(Math.tan(r)+1/Math.cos(r))/Math.PI)/2*n); };
      if((tx(b.getEast())-tx(b.getWest())+1)*(ty(b.getSouth())-ty(b.getNorth())+1)>VIEWMAX*2){ set.add('too-many-'+o[0]+z); for(let i=0;i<VIEWMAX*2;i++) set.add('x'+o[0]+z+'_'+i); return; }
      for(let x=tx(b.getWest());x<=tx(b.getEast());x++) for(let y=ty(b.getNorth());y<=ty(b.getSouth());y++) set.add(lyr.saveUrl?lyr.saveUrl(x,y,z):lyr.getTileUrl({x:x,y:y,z:z})); } });
  return Array.from(set); }
function viewBox(){ const box=el('div',{id:'view-box'}); if(!map||schematic) return box;
  const b=map.getBounds(), urls=viewUrls(b,viewCap), est=urls.length*(PXQ()>256?62000:21000), msg=el('p',{class:'offmsg'}), bar=el('div',{class:'bar',hidden:true},el('span'));
  const sel2=el('select',{id:'view-detail','aria-label':'How much detail to save',onchange:e=>{ viewCap=+e.target.value; buildSheet(); }},[[16,'Fields and tracks (zoom 16)'],[17,'Walls and cellars (zoom 17)'],[18,'Everything (zoom 18)']].map(o=>el('option',{value:String(o[0]),text:o[1]}))); sel2.value=String(viewCap);
  box.append(el('div',{class:'lsub'},sel2));
  if(urls.length>VIEWMAX){ box.append(el('p',{class:'offmsg',text:'This view is too wide to save in one go'+(viewCap>16?' at that detail':'')+'. Zoom in until the map shows only the ground you will walk'+(viewCap>16?', or choose less detail':'')+'.'})); return box; }
  const id='view:'+b.getCenter().lat.toFixed(4)+','+b.getCenter().lng.toFixed(4)+':'+viewCap, btn=el('button',{class:'btn sm',type:'button',id:'view-save'});
  const show=()=>{ const t=saving&&saving.id===id?saving:null;
    if(t){ btn.textContent='Stop'; bar.hidden=false; bar.firstChild.style.width=Math.round(t.done/t.n*100)+'%'; msg.textContent='Saving '+t.done+' of '+t.n+' tiles · '+mb(t.bytes)+(t.fail?' · '+t.fail+' failed':'')+'. Keep the Atlas open.'; return; }
    bar.hidden=true; const s2=U.saved[id]; btn.textContent=s2?'Save again':'Save '+urls.length+' tiles, about '+mb(est);
    msg.textContent=s2?('Saved '+new Date(s2.at).toLocaleDateString()+': '+s2.mb+(s2.miss?', '+s2.miss+' tiles missing':'')+'. Works with no signal on this device.'):'Leaf-off aerial, LiDAR and the USGS topo map are saved. The street map and satellite are not: their owners do not allow copies to be kept.'; };
  btn.addEventListener('click',async()=>{
    if(saving){ if(saving.id===id) saving.cancel=true; else banner('Another area is still saving. Wait for it or stop it first.',true,5000); return; }
    const c=b.getCenter(), near=sites().map(s=>[hav(c.lat,c.lng,pos(s).lat,pos(s).lon),s]).sort((x,y)=>x[0]-y[0])[0], label='Map view '+(near&&near[0]<3?'near '+near[1].name:'at '+c.lat.toFixed(3)+', '+c.lng.toFixed(3));
    const t=saveArea(id,urls); saving.render=show; show(); const r=await t;
    if(!r.cancel||r.done>0) needAll().catch(()=>{});      /* the write-ups are kept with the maps: sw.js keeps each file of data/p/ it is asked for */
    if(!r.cancel||r.done>0){ U.saved[id]={at:Date.now(),label:label,mb:mb(r.bytes),n:r.done-r.fail,miss:r.fail+(r.n-r.done),y:U.ui.year,pts:[[+c.lat.toFixed(5),+c.lng.toFixed(5)]]}; saveNow(); }
    show(); if(r.cancel) msg.textContent='Stopped. '+(r.done-r.fail)+' tiles kept.'; else if(r.fail) msg.textContent+=' Some tiles failed; try Save again on better wifi.'; });
  box.append(el('div',{class:'row'},btn),bar,msg); show(); return box; }
function offlineBox(id,pts,label,bare){
  const info=U.saved[id], urls=offlineUrls(pts), est=urls.length*(PXQ()>256?62000:21000);
  const msg=el('p',{class:'offmsg'}), btn=el('button',{class:'btn sm',type:'button'});
  const bar=el('div',{class:'bar',hidden:true},el('span'));
  const show=()=>{ const t=saving&&saving.id===id?saving:null;
    if(t){ btn.textContent='Stop'; bar.hidden=false; bar.firstChild.style.width=Math.round(t.done/t.n*100)+'%'; msg.textContent='Saving '+t.done+' of '+t.n+' tiles · '+mb(t.bytes)+(t.fail?' · '+t.fail+' failed':'')+'. Keep this page open.'; return; }
    bar.hidden=true; const s2=U.saved[id];
    btn.textContent=s2?'Save again':'Save for offline ('+urls.length+' tiles, about '+mb(est)+')';
    msg.textContent=s2?('Saved '+new Date(s2.at).toLocaleDateString()+': '+s2.mb+(s2.miss?', '+s2.miss+' tiles missing':'')+'. Works with no signal on this device.'):''; };
  btn.addEventListener('click',async()=>{
    if(saving){ if(saving.id===id) saving.cancel=true; else banner('Another area is still saving. Wait for it or stop it first.',true,5000); return; }
    topoWarm((id.indexOf('trip:')===0?id.slice(5).split(','):[id]).map(byId).filter(Boolean)); linesWarm(pts);
    const t=saveArea(id,urls); saving.render=show; show(); const r=await t;
    if(!r.cancel||r.done>0) needAll().catch(()=>{});      /* the write-ups are kept with the maps: sw.js keeps each file of data/p/ it is asked for */
    if(!r.cancel||r.done>0){ U.saved[id]={at:Date.now(),label:label,mb:mb(r.bytes),n:r.done-r.fail,miss:r.fail+(r.n-r.done),y:U.ui.year,pts:pts.map(p=>[+p.lat.toFixed(5),+p.lon.toFixed(5)])}; save(); }
    show(); if(r.cancel) msg.textContent='Stopped. '+(r.done-r.fail)+' tiles kept.'; else if(r.fail) msg.textContent+=' Some tiles failed; try Save again on better wifi.'; });
  if(saving&&saving.id===id) saving.render=show;
  show();
  const why='Downloads the leaf-off aerial ('+(U.ui.year==='Latest'?'latest flight':U.ui.year==='napp'?'1990s infrared':U.ui.year+' flight')+'), sharp LiDAR ('+(LIGHT[U.ui.light]||LIGHT.nw)[0].toLowerCase()+') and USGS topo for about 500 m around '+(pts.length>1?'each stop':'the pin')+', so you can scout with no signal. Use wifi. Streets and satellite are not saved.';
  if(bare) btn.title=why;      /* a place page has the button alone (the owner, November 28, 2026); the Trip tab keeps the words */
  return el('div',{class:'offl'},bare?null:el('p',{style:'font-size:12.5px;color:var(--mute);margin:0 0 6px',text:why}),btn,bar,msg); }

function banner(msg,warn,ms){ const b=$('#banner'); if(!msg){ b.hidden=true; return; } if(warn) dlog('banner',msg); b.textContent=msg; b.className='float'+(warn?' warn':''); b.hidden=false; b.title='Click to dismiss'; b.onclick=()=>{b.hidden=true;}; clearTimeout(banner.t); if(ms) banner.t=setTimeout(()=>b.hidden=true,ms); }

function initMap(){
  /* A tile layer whose addresses come from a function (which state's service, which zoom).
     c  = the tile as Leaflet numbers it; rc = the same square in ordinary 256-pixel tile numbering (they differ for big tiles).
     An "export" address (bbox=...) is cut to order by a slow state server; anything else is a ready-cut tile. */
  const isExp=t=>typeof t==='string'&&t.indexOf('bbox=')>0;
  const abs=(n,x,y,w,h)=>{ n.style.cssText='position:absolute;max-width:none;left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px'; return n; };
  FnLayer=L.TileLayer.extend({ options:{updateWhenZooming:false,keepBuffer:4},
    onAdd:function(m){ L.TileLayer.prototype.onAdd.call(this,m); if(!this.options.credit) return;
      this._crFn=()=>{ const ac=this._map&&this._map.attributionControl; if(!ac) return; const t=this.options.credit(this._map); if(t===this._crText) return;
        if(this._crText) ac.removeAttribution(this._crText); this._crText=t; if(t) ac.addAttribution(t); };
      m.on('moveend',this._crFn); this._crFn(); },
    onRemove:function(m){ if(this._crFn){ m.off('moveend',this._crFn); if(this._crText&&m.attributionControl) m.attributionControl.removeAttribution(this._crText); this._crText=null; this._crFn=null; }
      L.TileLayer.prototype.onRemove.call(this,m); },
    _rc:function(c){ return this.options.big?{x:c.x,y:c.y,z:c.z-1}:c; },
    /* A big tile covers the ground of four ordinary ones, so its own z is one less than the map's. Which server to ask is
       decided by the map's zoom (gz), or a wide screen would cross every threshold a level late and ask a slow server
       for four small pictures where one big one will do. */
    _req:function(rc,small){ const big=this.options.big&&!small; PXM=big?2:1; try{ return this.options.fn(big&&rc.gz===undefined?{x:rc.x,y:rc.y,z:rc.z,gz:rc.z+1}:rc); } finally{ PXM=1; } },
    getTileUrl:function(c){ const t=this._req(this._rc(c)); return typeof t==='string'?t:t.url; },
    /* the address that will be fetched for the ground under ordinary tile x,y,z: what "save for offline" must keep */
    saveUrl:function(x,y,z){ const t=this._req({x:x,y:y,z:z},true);
      if(this.options.big&&isExp(t)&&z>0){ const b=this._req({x:x>>1,y:y>>1,z:z-1}); if(isExp(b)) return b; }
      return typeof t==='string'?t:t.url; },
    /* one ordinary tile drawn into a square of the given size; cb(error) when it has loaded or failed */
    _piece:function(rc,size,cb,t){ t=t||this._req(rc,true);
      /* an image with no picture yet is kept hidden: Chrome draws a grey outline round one */
      if(typeof t==='string'){ const im=CacheMixin.createTile.call({getTileUrl:()=>t},rc,e=>{ if(!e) im.style.visibility=''; cb(e); }); abs(im,0,0,size,size); im.style.visibility='hidden'; return im; }
      const bx=document.createElement('div'); bx.style.overflow='hidden'; const k=1<<t.dz, im=CacheMixin.createTile.call({getTileUrl:()=>t.url},rc,e=>{ if(!e) im.style.visibility=''; cb(e); });
      abs(im,-t.ox*size,-t.oy*size,size*k,size*k); im.style.visibility='hidden'; bx.appendChild(im); return abs(bx,0,0,size,size); },
    /* four ordinary tiles making up one big one */
    _quad:function(rc,sz,cb){ const g=document.createElement('div'); let left=4, good=0;
      for(let i=0;i<4;i++){ const dx=i&1, dy=i>>1, pc=this._piece({x:rc.x*2+dx,y:rc.y*2+dy,z:rc.z+1},sz/2,e=>{ if(!e) good++; if(--left===0) cb(good?null:new Error('no tile')); });
        pc.style.left=dx*sz/2+'px'; pc.style.top=dy*sz/2+'px'; g.appendChild(pc); }
      return abs(g,0,0,sz,sz); },
    /* While a slow tile is on its way, show the same ground from a tile this browser already holds: a wider one stretched,
       or the four finer ones shrunk. It is blurry or patchy for a second instead of blank. */
    _ghost:async function(rc,sz){
      const have=async(u,deep)=>TC.mem.get(u)||(deep?await tcGet(u):null), pic=b=>{ const im=document.createElement('img'), u=URL.createObjectURL(b); im.alt=''; im.onload=im.onerror=()=>URL.revokeObjectURL(u); im.src=u; return im; };
      for(let d=1;d<=5&&rc.z-d>=3;d++){ const a={x:rc.x>>d,y:rc.y>>d,z:rc.z-d}, u=this._req(a); if(typeof u!=='string') continue;
        const b=await have(u,d<=3); if(b){ const k=1<<d; return abs(pic(b),-(rc.x-(a.x<<d))*sz,-(rc.y-(a.y<<d))*sz,sz*k,sz*k); } }
      const g=document.createElement('div'); let n=0;
      for(let i=0;i<4;i++){ const u=this._req({x:rc.x*2+(i&1),y:rc.y*2+(i>>1),z:rc.z+1}); if(typeof u!=='string') continue;
        const b=await have(u,true); if(b){ n++; g.appendChild(abs(pic(b),(i&1)*sz/2,(i>>1)*sz/2,sz/2,sz/2)); } }
      return n?abs(g,0,0,sz,sz):null; },
    createTile:function(c,done){ const rc=this._rc(c), t=this._req(rc), sz=this.getTileSize().x, big=this.options.big;
      const box=document.createElement('div'); box.style.overflow='hidden';
      if(!isExp(t)){                                                   /* ready-cut tiles: quick, and never stretched */
        if(big) box.appendChild(this._quad(rc,sz,e=>{ box._real=!e; done(e,box); })); else if(typeof t==='string') return CacheMixin.createTile.call(this,c,done); else box.appendChild(this._piece(rc,sz,e=>{ box._real=!e; done(e,box); }));
        return box; }
      let told=false, fin=false, ghost=null, under=null; const tell=e=>{ if(!told){ told=true; done(e,box); } }, fastFn=this.options.fast;
      /* The world's ready-cut tile for the same ground, laid beneath. It is fetched when a slow state tile has not come and
         nothing held can stand in for it, and it stays when the state's picture has holes in it or never comes. */
      const lay=cb=>{ if(under||!fastFn){ if(cb) cb(under?null:new Error('no world tile')); return; }
        const u=this._piece(rc,sz,e=>{ if(under===u){ if(e){ u.remove(); under=null; } else box._under=true; } if(cb) cb(e); },fastFn(rc)); under=u; box.insertBefore(u,box.firstChild); };
      const unlay=()=>{ if(under){ under.remove(); under=null; box._under=false; } };
      const img=CacheMixin.createTile.call({getTileUrl:()=>t},c,e=>{ fin=true;
        if(!e){ box._real=true; img.style.visibility=''; if(ghost){ ghost.remove(); ghost=null; }
          if(img._gap) lay(); else unlay();
          tell(null); return; }
        if(ghost){ tell(null); return; }                               /* the real tile failed: the stand-in stays */
        if(fastFn&&navigator.onLine!==false){ img.remove(); lay(e2=>tell(e2?e:null)); return; }   /* or the world's tile takes its place */
        if(big&&navigator.onLine===false){ img.remove(); box.appendChild(this._quad(rc,sz,e2=>tell(e2))); return; }   /* no signal: ordinary tiles kept from before may cover it */
        tell(e); });
      box.appendChild(abs(img,0,0,sz+1,sz+1)); img.style.visibility='hidden'; Promise.resolve().then(()=>{ box.style.width=box.style.height=(sz+1)+'px'; });    /* one pixel over its neighbours: no hairline between tiles while a level is stretched */
      /* only when the real tile is not here within a moment: a tile this browser holds arrives sooner than a stand-in could be made */
      if(this.options.ghost&&!TC.mem.has(t)) setTimeout(()=>{ if(fin||box.isConnected===false) return;
        this._ghost(rc,sz).then(g=>{ if(g&&!fin&&box.isConnected!==false){ ghost=g; box._ghost=true; box.insertBefore(g,img); tell(null); } },()=>{}); },70);
      if(fastFn&&!TC.mem.has(t)) setTimeout(()=>{ if(fin||ghost||box.isConnected===false) return;
        lay(e=>{ if(!e&&!fin&&box.isConnected!==false){ box._ghost=true; tell(null); } }); },1200);
      return box; } });
  CachedXYZ=L.TileLayer.extend(Object.assign({options:{keepBuffer:4}},CacheMixin));
  setTimeout(tcScan,4000);
  window.addEventListener('offline',()=>banner('No signal. Leaf-off, LiDAR and Topo still show for areas you saved or looked at recently.',true,9000));
  window.addEventListener('online',()=>{ banner('Back online.',false,2500); linesRetry(); drawLines(); });
  map=L.map('map',{zoomControl:false,maxZoom:20,minZoom:3,zoomSnap:1,worldCopyJump:false,maxBounds:MAXB,maxBoundsViscosity:0.6}); if(U.last&&U.last.ll) nearHome(U.last.ll,false); { const sv=startView(); if(sv.b) map.fitBounds(sv.b,{animate:false}); else map.setView(sv.c,sv.z); }
  L.control.zoom({position:'bottomright'}).addTo(map);
  drawScale();
  map.attributionControl.setPrefix(false);
  map.createPane('cmp').style.zIndex=250;
  map.createPane('hist').style.zIndex=350;
  map.on('moveend',()=>{ if(U.ui.land) drawLand(); if(view==='near'&&NM.org==='map') nmDraw(); const c=map.getCenter(); U.ui.view=[+c.lat.toFixed(5),+c.lng.toFixed(5),map.getZoom()]; save(); });
  if(!LD[U.ui.base]) U.ui.base='streets';
  setBase(U.ui.base,true); if(cmp.on){ cmp.lap=0; setCmp(); }      /* a comparison left on is on again, the way it was */
  map.on('zoom',pinchFrame); map.on('zoomanim',pinchAnim); map.on('zoomend moveend',pinchEnd); map.on('zoomend',onZoom); onZoom(); map.on('moveend',syncMarkers);        /* a zoom ends with a moveend too */
  map.on('move zoom zoomend moveend resize viewreset',clipCmp);
  map.on('click',onMapClick); dotsListen(); map.on('move',dotsMove); map.on('resize',()=>{ if(dotSt) dotsPaint(1); }); drawSpots();
  /* A double tap. Leaflet's own goes in one step, which is slow work with one thumb, most of all with the map full screen:
     on open map it goes in as many steps as Settings says (three unless changed; Shift and a double click goes out); on a
     pin it goes to street level; on a numbered disc it goes at least that many steps toward the disc (dblPin, dblGroup below). */
  map.doubleClickZoom.disable();
  map.on('dblclick',e=>{ if(adding||pickingHome) return; const n=Math.max(1,Math.min(4,+pref('dbl')||3)), out=!!(e.originalEvent&&e.originalEvent.shiftKey);
    map.setZoomAround(e.containerPoint,Math.max(map.getMinZoom(),Math.min(map.getMaxZoom(),map.getZoom()+(out?-n:n)))); });
  map.on('contextmenu',onContext);
  map.on('mousemove',e=>{ const r=$('#readout'); r.hidden=false; r.textContent=e.latlng.lat.toFixed(5)+', '+e.latlng.lng.toFixed(5)+' · z'+map.getZoom(); });
  window.addEventListener('resize',debounce(()=>map.invalidateSize(),150));
  setupSwipe(); setupSplit(); drawLines(); drawLand(); drawLots(); drawLeads(); drawPockets(); drawOdd(); Object.keys(XL).forEach(drawXL); drawWalls(); try{ window.__atlasMap=map; window.__atlasTiles=TQ; window.__atlasNM={need:id=>need(byId(id)),all:()=>needAll(),whole:id=>whole(byId(id)),parts:()=>({pb:PB,have:DET.have.size,of:pbOf}),shelves:()=>TSH,byId:id=>byId(id),sites:sites,custom:()=>U.custom,addMine:o=>{ U.custom.push(o); save(); refresh(); },nmGoal:nmGoal,setPref:setPref,nmFix:nmFix,nmCollect:nmCollect,nmBuzzes:nmBuzzes,NM:NM,XL:XL,xlLoad:xlLoad,xlNeed:xlNeed,syncMarkers:syncMarkers,visible:()=>visible,randWeight:randWeight,randPick:randPick,randPool:randPool}; window.__atlasLines=()=>({split:!!LX,got:Object.assign({},lineGot),wide:!!lineWide,wideWait:lineWideWait,n:(LINES||[]).length}); window.__atlasShare=(cfg,kind,f)=>{ const o=Object.assign({},SHARE); Object.assign(SHARE,cfg); try{ return shareLinks(kind,f); } finally{ Object.assign(SHARE,o); } }; }catch(e){}
  syncMarkers(); drawHome();
  map.on('dragstart',()=>{ dragging=true; }); map.on('dragend',()=>{ dragging=false; });
  if(U.last&&U.last.ll) placeDot(U.last.ll,false);
}
function onZoom(){ map.getContainer().classList.toggle('zfar',map.getZoom()<12); }
function setBase(key,first){
  if(schematic) return;
  if(baseLayer) map.removeLayer(baseLayer);
  U.ui.base=key; save();
  baseLayer=LD[key].mk('tilePane').addTo(map); lightFloat();
  if(first&&navigator.onLine===false){ banner('No signal. Switch to Leaf-off, LiDAR or Topo on the bar to see areas you saved.',true,12000); first=false; }
  if(first){ let ok=0,bad=0,told=false; const lyr=baseLayer;
    const judge=()=>{ if(ok) return; if(cspBlocked){ goSchematic(); return; }
      if(bad>=3&&!told){ told=true; banner('Map tiles are not loading. Weak signal? Leaf-off, LiDAR and Topo still show for areas you saved.',true,12000); } };
    lyr.on('tileload',()=>{ok++;}); lyr.on('tileerror',()=>{ bad++; setTimeout(judge,50); });
    setTimeout(judge,7000); }
  onZoom(); syncBar();
}
function setCmp(){
  if(cmpLayer){ map.removeLayer(cmpLayer); cmpLayer=null; }
  const sw=$('#swipe'), fd=$('#fade'); const pane=map.getPane('cmp');
  if(!cmp.on||schematic){ sw.hidden=true; fd.hidden=true; pane.style.clip=''; pane.style.opacity=''; lightFloat(); return; }
  if(!LD[cmp.key]||cmp.key===U.ui.base) cmp.key=U.ui.base==='lidar'?'leaf':'lidar';      /* a layer is not compared with itself */
  cmpLayer=LD[cmp.key].mk('cmp').addTo(map);
  if(cmp.mode==='swipe'){ fd.hidden=true; pane.style.opacity=''; sw.hidden=false; $('#swipe-l').textContent=LD[U.ui.base].n; $('#swipe-r').textContent=LD[cmp.key].n; placeSwipe(); }
  else { sw.hidden=true; pane.style.clip=''; pane.style.opacity=cmp.op; fd.hidden=false; $('#fade-l').textContent=LD[cmp.key].n; $('#fade-op').value=String(cmp.op); }
  onZoom(); lightFloat();
}
function clipCmp(){ if(!map) return; const pane=map.getPane('cmp'); if(!cmp.on||cmp.mode!=='swipe'){ return; }
  const sz=map.getSize(),nw=map.containerPointToLayerPoint([0,0]); const x=nw.x+sz.x*cmp.x;
  pane.style.clip='rect('+nw.y+'px,'+(nw.x+sz.x)+'px,'+(nw.y+sz.y)+'px,'+x+'px)'; }
function placeSwipe(){ $('#swipe').style.left=(cmp.x*100)+'%'; clipCmp(); }
/* Upright phone: the layer bar is the edge between the map and the list, and can be dragged up and down to share the screen
   differently (U.ui.split: the map's share of the height; 0 is the layout's own 44%). The map never gets less than its 220-pixel
   strip, and the list always keeps its tabs and about one entry. Sideways the bar still scrolls its buttons. */
const SPLITMAP=220, SPLITLIST=230;      /* 230: the tabs, the search row, the count and the first entry */
function splitClamp(f,H){ const lo=SPLITMAP/H, hi=1-SPLITLIST/H; return Math.min(Math.max(f,lo),Math.max(lo,hi)); }
function splitApply(){ const a=$('#app'); if(U.ui.split>0) a.style.setProperty('--split',(U.ui.split*100).toFixed(2)+'%'); else a.style.removeProperty('--split'); }
/* If the page is magnified all the same (the owner, November 25, 2026: tapping through places, the whole screen "zoomed in a hair and
   cut off the edges" and would not go back), the Atlas draws itself inside the part of the page that shows: fixed to the visual
   viewport, at its size. Everything is then a little bigger, as with a larger text setting, and nothing is cut off. At normal size
   this does nothing; the keyboard coming up changes the height only, not the scale, and is left alone. */
function vvFit(){ const v=window.visualViewport, a=$('#app'); if(!v||!a) return; const on=v.scale>1.01, was=a.classList.contains('vvfit');
  if(on){ a.classList.add('vvfit'); a.style.left=v.offsetLeft+'px'; a.style.top=v.offsetTop+'px'; a.style.width=v.width+'px'; a.style.height=v.height+'px'; }
  else if(was){ a.classList.remove('vvfit'); a.style.left=a.style.top=a.style.width=a.style.height=''; }
  if((on||was)&&map){ clearTimeout(vvFit.t); vvFit.t=setTimeout(()=>map.invalidateSize({pan:false}),80); } }
if(window.visualViewport){ visualViewport.addEventListener('resize',vvFit); visualViewport.addEventListener('scroll',vvFit); }
function setupSplit(){
  splitApply(); if(map) map.invalidateSize({pan:false});      /* the map was made before the saved height was applied */
  const bar=$('#lbar'), app=$('#app'); let st=null, quiet=0;
  const stacked=()=>stage.getBoundingClientRect().bottom<=$('#side').getBoundingClientRect().top+1;      /* not side by side, as a wide window and a phone on its side are */
  /* the tabs under the bar are a handle too (the owner, November 28, 2026: with the bar slimmer, "make the grab area bigger") */
  const grabs=[bar,document.querySelector('.tabs')].filter(Boolean);
  grabs.forEach(g=>g.addEventListener('pointerdown',e=>{ if((e.pointerType==='mouse'&&e.button!==0)||app.classList.contains('mapbig')||!stacked()) return; st={id:e.pointerId,x:e.clientX,y:e.clientY,on:false,h0:stage.getBoundingClientRect().height,raf:0,el:g}; }));
  /* moves and the lift are heard on the window: a finger stays with the bar it touched, but a mouse that leaves the bar would be lost */
  window.addEventListener('pointermove',e=>{ if(!st||e.pointerId!==st.id) return; const dx=e.clientX-st.x, dy=e.clientY-st.y;
    if(!st.on){ if(Math.abs(dy)<10||Math.abs(dy)<Math.abs(dx)*1.5) return; st.on=true; try{st.el.setPointerCapture(e.pointerId);}catch(x){} bar.classList.add('dragging'); }
    const H=app.getBoundingClientRect().height; U.ui.split=splitClamp((st.h0+dy)/H,H); splitApply(); e.preventDefault();
    if(!st.raf){ const s0=st; s0.raf=requestAnimationFrame(()=>{ s0.raf=0; if(map) map.invalidateSize({pan:false}); }); } });
  const end=e=>{ if(!st||e.pointerId!==st.id) return; const was=st.on; st=null; bar.classList.remove('dragging'); if(!was) return;
    quiet=Date.now()+400; save(); if(map){ map.invalidateSize({pan:false});
      /* a place is open and the drag left its pin under the bar or at the map's edge: bring it back to the middle. A pin still well inside is left alone. */
      if(view==='detail'&&sel){ const q=pos(sel), pt=map.latLngToContainerPoint([q.lat,q.lon]), z=map.getSize(), my=Math.min(45,z.y/4), mx=30;
        if(pt.y<my||pt.y>z.y-my||pt.x<mx||pt.x>z.x-mx) map.panTo([q.lat,q.lon],{animate:true,duration:0.3}); } } };
  window.addEventListener('pointerup',end); window.addEventListener('pointercancel',end);
  grabs.forEach(g=>g.addEventListener('click',e=>{ if(Date.now()<quiet){ e.stopPropagation(); e.preventDefault(); } },true));      /* letting go over a button after a drag is not a tap on it */
}
function setupSwipe(){
  const g=$('#swipe .grip'); let drag=false;
  g.addEventListener('pointerdown',e=>{ drag=true; try{g.setPointerCapture(e.pointerId);}catch(x){} e.preventDefault(); });
  g.addEventListener('pointermove',e=>{ if(!drag) return; const r=stage.getBoundingClientRect(); cmp.x=Math.min(0.97,Math.max(0.03,(e.clientX-r.left)/r.width)); placeSwipe(); });
  const up=()=>{drag=false;}; g.addEventListener('pointerup',up); g.addEventListener('pointercancel',up);
  g.addEventListener('keydown',e=>{ if(e.key==='ArrowLeft'){cmp.x=Math.max(0.03,cmp.x-0.03);placeSwipe();} if(e.key==='ArrowRight'){cmp.x=Math.min(0.97,cmp.x+0.03);placeSwipe();} });
  /* Overlay's own slider, on the map, so the strength is set without opening Map options */
  { const lb=document.getElementById('lightf-b'); if(lb) lb.addEventListener('click',()=>{ const ks=Object.keys(LIGHT); lightSet(ks[(ks.indexOf(U.ui.light)+1)%ks.length]); }); }
  $('#fade-op').addEventListener('input',e=>{ cmp.op=Math.min(1,Math.max(0.1,+e.target.value||0.6)); if(map&&cmp.on&&cmp.mode==='fade') map.getPane('cmp').style.opacity=cmp.op; cmpSave(); const o=document.getElementById('cmp-op'); if(o) o.value=String(cmp.op); });
}
/* layer bar: one row of icon buttons, plus an options sheet with a Done button that is always in reach */
const ICON={
  streets:'<path d="M9 3 6 21M15 3l3 18M12 5v3M12 11v3M12 17v3"/>',
  leaf:'<path d="M12 21v-9M12 12 8 8M12 12l4-4M12 16l-3-2M12 16l3-2M8 8V4M8 8H4M16 8V4M16 8h4"/>',
  lidar:'<path d="M2 19 9 7l4 7 3-4 6 9zM9 7l1.5 6M16 10l.5 5"/>',
  sat:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3.5 3 3.5 15 0 18M12 3c-3.5 3-3.5 15 0 18"/>',
  topo:'<path d="M4 12c0-5 3.5-8 8-8s8 3 8 8-3.500 8-8 8-8-3-8-8z"/><path d="M8 12c0-2.500 1.700-4 4-4s4 1.500 4 4-1.700 4-4 4-4-1.500-4-4z"/>',
  oldtopo:'<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"/>',
  rails:'<path d="M7 3v18M17 3v18M7 7h10M7 12h10M7 17h10"/>',
  canal:'<path d="M3 8c2-2 4-2 6 0s4 2 6 0 4-2 6 0M3 14c2-2 4-2 6 0s4 2 6 0 4-2 6 0M3 20c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/>',
  hist:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/>',
  land:'<path d="M12 3l5 7h-3l4 6H6l4-6H7zM12 16v5"/>',
  lots:'<path d="M4 4h16v16H4zM4 11h16M11 4v7M15 11v9"/>',
  leads:'<path d="M12 21s-6-5.500-6-10a6 6 0 1 1 12 0c0 4.500-6 10-6 10z"/><path d="M12 8v3.500M12 14h.01"/>',
  pock:'<circle cx="12" cy="12" r="8.500"/><path d="M8.500 15.500v-5l3.500-2.500 3.500 2.500v5zM11 15.500v-2.500h2v2.500"/>',
  cmp:'<path d="M12 3v18M4 6h5v12H4zM15 6h5v12h-5z"/>',
  who:'<circle cx="9" cy="8" r="3.500"/><path d="M3 20c0-3.500 2.500-6 6-6 1.500 0 2.800.400 3.800 1.200M17 13v.01M17 16v5M14.500 9.500a2.500 2.500 0 1 1 3.500 2.300"/>',
  opt:'<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>',
  loc:'<circle cx="12" cy="12" r="4"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>',
  rand:'<rect x="4" y="4" width="16" height="16" rx="3.500"/><g fill="currentColor" stroke="none"><circle cx="8.500" cy="8.500" r="1.300"/><circle cx="15.500" cy="8.500" r="1.300"/><circle cx="12" cy="12" r="1.300"/><circle cx="8.500" cy="15.500" r="1.300"/><circle cx="15.500" cy="15.500" r="1.300"/></g>',
  big:'<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
  list:'<path d="M4 6h16M4 12h16M4 18h16"/>'
};
function ico(k){ const s=document.createElement('span'); s.className='ic'; s.innerHTML='<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+ICON[k]+'</svg>'; return s; }
const BAR=[['streets','Streets','Street map'],['leaf','Leaf-off','Leaf-off aerial: spring flights with bare trees'],['lidar','LiDAR','LiDAR terrain: bare ground with the trees stripped off'],['sat','Satellite','Satellite imagery'],['topo','Topo','Current USGS topo map'],['oldtopo','Old topo','USGS paper maps, 1940s to 1980s'],
  ['rails','Old rails','Old railroad and trolley lines'],['canal','Canals','Canals, old and current'],['hist','Old map','Lay the old survey sheet over the selected place'],['land','Public land','Shade public and protected land by access'],['lots','Lot lines','Property lines (New York and Massachusetts, zoom in close)'],['leads','Leads','Yellow dots: ruins and old sites mapped on OpenStreetMap that nobody has checked for the Atlas. Vanished places and old mines are separate switches under More'],['pock','Old towns','Purple discs: old town centres and other pockets of listed buildings and historical markers. Zoom in to street level for the single buildings'],
  ['cmp','Compare','Compare two layers: tap for a divider to drag, again to lay one over the other, again to stop'],['who','Owner?','Tap the map to see whose land it is']];
let asking=false, lotLayer=null, spotting=false;
function barState(k){
  if(LD[k]) return !schematic&&U.ui.base===k;
  if(k==='rails') return !!U.ui.lines.oldrail; if(k==='canal') return !!U.ui.lines.canal;
  if(k==='hist') return !!U.ui.hist; if(k==='land') return !!U.ui.land; if(k==='lots') return !!U.ui.lots; if(k==='leads') return !!U.ui.leads; if(k==='pock') return !!U.ui.pockets;
  if(k==='cmp') return cmp.on; if(k==='who') return asking; return false; }
function barTap(k){
  if(!map) return;
  if(LD[k]){ setBase(k); if(cmp.on) setCmp(); }
  else if(k==='rails'){ U.ui.lines.oldrail=!U.ui.lines.oldrail; save(); drawLines(); }
  else if(k==='canal'){ U.ui.lines.canal=!U.ui.lines.canal; save(); drawLines(); }
  else if(k==='hist'){ U.ui.hist=!U.ui.hist; save(); showHist();
    if(U.ui.hist&&!sel) banner('Old map is on. Pick a place to see its old survey sheet laid over the map.',false,6000);
    else if(U.ui.hist&&!sel.tm) banner('No old survey sheet is stored for this place.',false,5000);
    if(!U.ui.hist) histFloat(false); }
  else if(k==='land'){ U.ui.land=!U.ui.land; save(); drawLand(); if(U.ui.land) banner(map.getZoom()<11?'Public land is on. Zoom in to see it.':'Green is open to the public, amber is restricted, red is closed. Purple has no access on record.',false,7000); }
  else if(k==='lots'){ U.ui.lots=!U.ui.lots; save(); drawLots(); if(U.ui.lots) banner(map.getZoom()<15?'Lot lines are on. Zoom in close to see them. New York and Massachusetts.':'Orange lines are property lines. Tap Owner? and then a lot to see who owns it.',false,7000); }
  else if(k==='leads'){ U.ui.leads=!U.ui.leads; save(); drawLeads(); if(U.ui.leads) banner(map.getZoom()<LEADZ?'Leads are on. Zoom in to see them: yellow dots, unchecked ruins and old sites from OpenStreetMap.':'Yellow dots are unchecked ruins, mines, kilns and quarries from OpenStreetMap. Tap one.',false,7000); }
  else if(k==='pock'){ U.ui.pockets=!U.ui.pockets; save(); drawPockets(); if(U.ui.pockets) banner(map.getZoom()<POCKZ?'Old town centres are on. Zoom in to see them: purple discs, from about the 20-mile scale.':'Purple discs are old town centres and other pockets of listed buildings. Tap one, or zoom in to street level.',false,7000); }
  else if(k==='cmp'){ cmpTap(); }
  else if(k==='who'){ setAsking(!asking); }
  syncBar(); }
/* The Compare button goes round three stops: off, the way used last time, the other way, off. Passing through the second way
   on the way to off (a tap within a second and a half) does not make it the way to remember. */
function cmpTap(){ const other=m=>m==='swipe'?'fade':'swipe', now=Date.now();
  if(!cmp.on){ cmp.on=true; cmp.lap=0; cmp.x=0.5; }
  else if(!cmp.lap){ cmp.lap=1; cmp.home=cmp.mode; cmp.mode=other(cmp.mode); cmp.since=now; }
  else { cmp.on=false; cmp.lap=0; if(now-(cmp.since||0)<1500&&cmp.home) cmp.mode=cmp.home; }
  setCmp(); cmpSave();
  if(cmp.on&&cmp.mode==='swipe'&&!cmp.lap) banner('Swipe: drag the divider. Tap again to lay '+LD[cmp.key].n+' over the map instead.',false,4500); else banner(''); }      /* nothing is said over Overlay: its slider sits where the words would */
function setAsking(on){ tapStop(); asking=on; adding=false; spotting=false; pickingHome=false; addBar(); $('#add-here').hidden=true; stage.classList.toggle('adding',on); $('#addbar').hidden=!on; if(on) $('#addbar span').textContent='Tap the map to see whose land it is.'; syncBar(); }
function buildBar(){
  const sc=$('#lscroll'), fx=$('#lfix'); sc.textContent=''; fx.textContent='';
  BAR.forEach((b,i)=>{ if(schematic&&(LD[b[0]]||b[0]==='cmp'||b[0]==='lots'||b[0]==='land'||b[0]==='who')) return;
    if(b[0]==='cmp') return;      /* Compare is fixed at the right with More and Me, always in reach (below) */
    if((i===6||i===12)&&sc.childNodes.length) sc.append(el('span',{class:'lsep'}));
    sc.append(el('button',{class:'lb',type:'button',id:'lb-'+b[0],title:b[2],'aria-label':b[2],'aria-pressed':'false',onclick:()=>barTap(b[0])},ico(b[0]),el('span',{class:'lt',text:b[1]}))); });
  { const b=BAR.find(x=>x[0]==='cmp'); if(!schematic) fx.append(el('button',{class:'lb',type:'button',id:'lb-cmp',title:b[2],'aria-label':b[2],'aria-pressed':'false',onclick:()=>barTap('cmp')},ico('cmp'),el('span',{class:'lt',text:b[1]}))); }
  fx.append(el('button',{class:'lb',type:'button',id:'lb-opt',title:'Flight year, light direction, compare and line options','aria-label':'More map options',onclick:openSheet},ico('opt'),el('span',{class:'lt',text:'More'})));
  fx.append(el('button',{class:'lb',type:'button',id:'lb-rand',title:'Open a random place: one of those the filters allow, likelier the more stars it has','aria-label':'Open a random place',onclick:randGo},ico('rand'),el('span',{class:'lt',text:'Random'})));      /* randGo(), by select() */
  fx.append(el('button',{class:'lb',type:'button',id:'lb-loc',title:'Show where I am','aria-label':'Show where I am','aria-pressed':String(geo.id!==null),onclick:()=>{ if(map) locate(); }},ico('loc'),el('span',{class:'lt',text:'Me'})));
  const big=$('#app').classList.contains('mapbig');
  fx.append(el('button',{class:'lb',type:'button',id:'lb-big',title:'Make the map fill the screen','aria-label':big?'Show the list':'Bigger map',onclick:()=>{ $('#app').classList.toggle('mapbig'); buildBar(); if(map) setTimeout(()=>map.invalidateSize(),60); }},ico(big?'list':'big'),el('span',{class:'lt',text:big?'List':'Full'})));
  const mo=el('button',{class:'lmore',type:'button','aria-label':'More layers',title:'More layers',onclick:()=>sc.scrollBy({left:sc.clientWidth*0.7,behavior:'smooth'})},'›');
  const old=$('#lbar .lmore'); if(old) old.remove(); $('#lbar').append(mo);
  const fit=()=>{ mo.style.right=fx.offsetWidth+'px'; mo.hidden=sc.scrollLeft+sc.clientWidth>=sc.scrollWidth-4; };
  sc.onscroll=fit; buildBar.fit=fit; if(!buildBar.rs){ buildBar.rs=true; window.addEventListener('resize',debounce(()=>{ if(buildBar.fit) buildBar.fit(); },120)); } requestAnimationFrame(fit); setTimeout(fit,400);
  syncBar(); }
function syncBar(){ BAR.forEach(b=>{ const n=document.getElementById('lb-'+b[0]); if(n) n.setAttribute('aria-pressed',String(barState(b[0]))); });
  { const n=document.querySelector('#lb-cmp .lt'); if(n) n.textContent=!cmp.on?'Compare':cmp.mode==='swipe'?'Swipe':'Overlay'; }      /* the button says which way is showing */ if(!$('#sheet').hidden) buildSheet(); }
let sheetMode='map';
function drawScale(){ if(!map) return; if(drawScale.c) map.removeControl(drawScale.c); drawScale.c=L.control.scale({position:'bottomleft',imperial:!KM(),metric:KM()}).addTo(map); }
/* send the recorder's settings to the phone; it reads them when a recording starts and when a mark is dropped */
function pushPrefs(){ if(NATIVE) AT.call('configure',{units:pref('units'),step:STEP(),every:({fine:1000,normal:2000,coarse:5000})[pref('detail')]||2000,buzz:!!pref('buzz'),blend:!!pref('blend')}).catch(()=>{}); }
function setPref(k,v){ if(!U.set) U.set={}; U.set[k]=v; dlog('set',k+'='+JSON.stringify(v)); saveNow(); applyTheme(); drawScale(); pushPrefs();
  if(k==='cluster'||k==='heat'||k==='heatFrom'||k==='dots'||k==='dotsFrom'||k==='dotsTiny'||k==='clusPx'||k==='pinLook'||k==='iconFrom'||k==='iconSize'||k==='starOut'||k==='starFar'||k==='starNear'||k==='starTap') syncMarkers();
  if(k==='offPlaces'){ if(v) offMore(); else F.off=false; refresh(); }
  if(k==='pinLook'||k==='dots'){ if(view==='list') renderList(); else if(view==='detail'&&sel) renderDetail(sel); }      /* the marks in the lists follow the look of the pins (dot()) */
  if(k==='nativeLeads'){ if(v&&LEADS) leadsMore(); drawLeads(); NM.ver++; NM.cand=null; NM.in.clear(); nmPush(true); if(view==='near') nmDraw(true); }
  if(k==='hideGone'||k==='quietGone'||k==='buzzVanished'){ NM.ver++; NM.cand=null; NM.in.clear(); nmPush(true); if(k==='hideGone') refresh(); if(view==='near') nmDraw(true); }
  if(k==='rawTrack'){ const sl=shownLog&&logById(shownLog); if(sl) showLog(sl,false); if(view==='log') renderLog(); }
  if(k==='trk'){ if(rec) drawRec(); if(NM.ring&&NM.ring._icon) NM.ring._icon.style.setProperty('--trk',v); if(NM.line) NM.line.setStyle({color:v}); const sl=shownLog&&logById(shownLog); if(sl) showLog(sl,false); }
  if(k==='units'){ const nv=$('#v-near'); if(nv) nv.textContent=''; if(view==='near') renderNear(); nmPush(true); }
  if(k==='units'||k==='clock'){ renderList(); if(sel&&view==='detail') renderDetail(sel); if(view==='log') renderLog(); if(view==='trip') renderTrip(); syncRec(); } }
function showSettings(on){ sheetMode=on?'set':'map'; $('#sheet-t').textContent=on?'Settings':'Map options'; const g=$('#sheet-set'); g.setAttribute('aria-label',on?'Back to map options':'Settings'); g.classList.toggle('back',!!on);
  if(on) buildSettings(); else buildSheet(); $('#sheet-b').scrollTop=0; }
function openSettings(head){ openSheet(); showSettings(true); if(head){ const h=[...$('#sheet-b').querySelectorAll('h3')].find(n=>n.textContent===head); if(h) h.scrollIntoView({block:'start'}); } }
function buildSettings(){ const lb=$('#sheet-b'); lb.textContent=''; lb.classList.add('guide');
  const H=t=>el('h3',{text:t});
  const pick=(key,label,choices,sub)=>{ const id='set-'+key, x=el('select',{id:id},choices.map(c=>el('option',{value:String(c[0]),text:c[1]}))); x.value=String(pref(key));
    x.addEventListener('change',()=>{ const c=choices.find(c=>String(c[0])===x.value); setPref(key,c?c[0]:x.value); }); return el('label',{class:'field setrow',for:id},el('span',{text:label}),x,sub?el('small',{class:'snote',text:sub}):null); };
  const tog=(key,label,sub)=>{ const id='set-'+key; return el('label',{class:'lopt',for:id},el('input',{type:'checkbox',id:id,checked:!!pref(key),onchange:e=>setPref(key,e.target.checked)}),el('span',null,label,sub?el('small',null,sub):null)); };
  const sw=el('div',{class:'swatches',role:'radiogroup','aria-label':'Track colour'}); [['#2563eb','Blue'],['#dc2626','Red'],['#7c3aed','Purple'],['#0f766e','Teal'],['#111827','Black']].forEach(c=>{ const b=el('button',{type:'button',role:'radio','aria-checked':String(pref('trk')===c[0]),'aria-label':c[1],title:c[1],style:'--c:'+c[0]}); b.addEventListener('click',()=>{ setPref('trk',c[0]); buildSettings(); }); sw.append(b); });
  const hs=el('select',{id:'set-home'}); [...$('#home').children].forEach(n=>hs.append(n.cloneNode(true))); hs.value=homePicked()?U.home.id:''; hs.addEventListener('change',()=>{ const h=$('#home'); h.value=hs.value; if(hs.value==='pick') closeSheet(); const ev=new Event('change'); ev.go=true; h.dispatchEvent(ev); });
  const fq=el('input',{type:'text',id:'set-find',placeholder:'Town, address, ZIP or 39.10, -94.58',autocomplete:'off',enterkeyhint:'search'}), fb=el('button',{type:'button',class:'btn',text:'Set'}), fm=el('small',{class:'snote',text:'Use this when the device cannot find you, such as a desktop with location turned off. Names are looked up with OpenStreetMap; coordinates are not sent anywhere.'});
  const go=async()=>{ fb.disabled=true; fm.textContent='Looking…'; const r=await findSpot(fq.value); fb.disabled=false; if(r.err){ fm.textContent=r.err; return; } setSpot(r.lat,r.lon,r.name); if(map) map.setView([r.lat,r.lon],11); buildSettings(); };
  fb.addEventListener('click',go); fq.addEventListener('keydown',e=>{ if(e.key==='Enter'){ e.preventDefault(); go(); } });
  const nmPick=(k,label,list,sub)=>{ const id='set-nm-'+k, x=el('select',{id:id},list.map(c=>el('option',{value:String(c[0]),text:c[0]?(KM()?c[2]:c[1]):'Off'}))); x.value=String(nmSet()[k]);
    x.addEventListener('change',()=>{ const o={}; o[k]=+x.value; nmSave(o); const n=$('#near-'+k); if(n) n.value=x.value; }); return el('label',{class:'field setrow',for:id},el('span',{text:label}),x,sub?el('small',{class:'snote',text:sub}):null); };
  const ks=el('textarea',{id:'set-kitSign',rows:'2',placeholder:'More walks: youtube.com/@yourchannel'}); ks.value=pref('kitSign'); ['change','blur'].forEach(ev=>ks.addEventListener(ev,()=>{ if(ks.value.trim()!==pref('kitSign')) setPref('kitSign',ks.value.trim()); }));
  /* "Pins as one picture" and what goes with it. The owner, December 22, 2026, of where the bubbles start: "I shouldn't be having to have you change it
     through an app update. Why don't we just make it a freaking setting?", and later that day: "I want to make all these settings we add adjustable too
     it'll make deciding the defaults easier if i can test". So each number that was fixed in the app is a choice here, in a fold under the switch (Settings
     stays short), shown while the switch is on. What each starts as is what he chose after trying them. The distances are what the scale bar in the map's
     corner reads at each zoom in the middle latitudes. */
  const dotsTog=tog('dots','Pins as one picture','Every pin and numbered bubble is painted on one picture that moves with the map: the map stays quick with thousands of places in view, and close in each pin is the icon of its kind. The place you opened and your favourites keep pins of their own. Off: the old way, a separate element for every pin, slower, with stars and dots only.');
  const far=a=>a.map(c=>[c[0],c[1]+' and wider']);
  const dotsMore=el('details',{id:'set-dots-more',class:'setfold',hidden:!pref('dots')},el('summary',{text:'Pins and bubbles: sizes and distances'}),
    pick('pinLook','Pins look like',[['icon','Icons'],['star','Stars and dots']],'Icons: a small picture of the kind of place. Stars and dots: as before, a star for a place still standing.'),
    pick('iconFrom','Icons change to dots at',[[0,'Never']].concat(far(KM()?[[12,'2 km'],[11,'5 km'],[10,'10 km'],[9,'20 km'],[8,'30 km'],[7,'50 km'],[6,'100 km']]:[[12,'1 mi'],[11,'3 mi'],[10,'5 mi'],[9,'10 mi'],[8,'20 mi'],[7,'50 mi'],[6,'100 mi']])),'Seen from far out, icons pile into a blot, so they become plain dots. The distance is what the scale bar in the corner of the map reads. Never: icons at every distance.'),
    pick('iconSize','Icons are',[[18,'Small'],[22,'Medium'],[26,'Large']]),
    pick('dotsFrom','Bubbles start at',[[0,'Never']].concat(far(KM()?[[9,'20 km'],[8,'30 km'],[7,'50 km'],[6,'100 km'],[5,'300 km']]:[[9,'10 mi'],[8,'20 mi'],[7,'50 mi'],[6,'100 mi'],[5,'200 mi']])),'Where the numbered bubbles take over from the pins. Never: pins at every distance. Needs "Zoomed out, stand in for the pins" switched on. The heat map has a distance of its own, beside its switch.'),
    pick('clusPx','A bubble gathers places',[[40,'Close together'],[58,'A middling way apart'],[80,'Far apart']],'Close together: more, smaller bubbles. Far apart: fewer, bigger ones.'),
    pick('dotsTiny','Pins seen from far out are',[[55,'Tiny'],[70,'Small'],[85,'Medium'],[100,'Full size']],'From the 20-mile view out. Closer in, pins are always their usual size.'),
    pick('starOut','Places with 4 and 5 stars, seen from far out',[[0,'Not at all larger'],[80,'Small icons'],[100,'Icons'],[130,'Large icons']],'Where the pins have become dots, a place with 4 or 5 stars is still drawn as the icon of its kind, a 5 larger than a 4, so the best places stand out. Every other place is still shown.'),
    pick('starFar','Out of the bubbles come',[[0,'Places with 5 stars']].concat((KM()?[[6,'100 km'],[5,'300 km']]:[[6,'100 mi'],[5,'200 mi']]).map(c=>[c[0],'4 stars too, as far out as '+c[1]]),[[3,'4 stars too, at every distance']]),'A place with 5 stars keeps a pin of its own beside the numbered bubbles. Places with 4 stars can too: there are many of them, so from far out they crowd the map.'),
    pick('starNear','They stay larger as near as',[[0,'Only where the pins are dots']].concat((KM()?[[8,'30 km'],[9,'20 km']]:[[8,'20 mi'],[9,'10 mi']]).map(c=>[c[0],'The '+c[1]+' view'])),'Closer in than the dots every pin is an icon again. A place with 4 or 5 stars is still drawn larger there, as near as this. The distance is what the scale bar reads; by latitude it may read a little more.'),
    pick('starTap','A finger may miss one of them by',[[8,'A little'],[14,'More'],[22,'A finger\u2019s width']],'A larger pin is a larger thing to tap. A tap on it opens it, though a dot lies nearer under the finger, and a tap this far outside its edge still opens it.'),
    pick('pinGrow','While the map zooms in, pins grow',[[1,'Not at all'],[1.5,'By half'],[2,'To twice their size'],[3,'To three times their size']],'Under two fingers, or while the map flies to a place, the pins grow with the map and are their own size again when it rests. This is where they stop growing.'));
  dotsTog.querySelector('input').addEventListener('change',e=>{ dotsMore.hidden=!e.target.checked; });
  /* the heat map and where it starts: the distance is shown only while the switch is on, so Settings is no longer with it off */
  const heatTog=tog('heat','Zoomed out, show a heat map','Colour shows where places are thick, blue for a few, red for many, in place of the pins and the numbered discs; tap it for a count, double-tap to zoom in.');
  const heatFrom=pick('heatFrom','Heat map starts at',far(KM()?[[9,'20 km'],[8,'30 km'],[7,'50 km'],[6,'100 km'],[5,'300 km']]:[[9,'10 mi'],[8,'20 mi'],[7,'50 mi'],[6,'100 mi'],[5,'200 mi']]),'Closer in than this the pins are shown. The distance is what the scale bar in the corner of the map reads.');
  heatFrom.hidden=!pref('heat'); heatTog.querySelector('input').addEventListener('change',e=>{ heatFrom.hidden=!e.target.checked; });
  const add=(...a)=>a.forEach(x=>{ if(x) lb.append(x); });      /* Element.append(null) would print the word "null" */
  add(H('Look and units'),
    pick('theme','Colours',[['auto','Follow the phone'],['light','Always light'],['dark','Always dark']]),
    pick('themeL','Light colours',THEMES.filter(t=>t[2]==='l')),
    pick('themeD','Dark colours',THEMES.filter(t=>t[2]==='d')),
    tog('addMore','Adding a place also asks its kind, year and name','Off: one tap on Standing, Ruin, Trace or Odd find saves the place. "More details" on that card always opens the full form.'),
    tog('wikiPhotos','Photos from Wikipedia on place pages','Fetched from the place\'s Wikipedia article when you open it, with the photographer\'s credit. Off saves data on a weak signal.'),
    pick('units','Distances',[['mi','Miles and feet'],['km','Kilometres and metres']]),
    pick('clock','Clock',[['auto','Follow the phone'],['12','12-hour (2:30 PM)'],['24','24-hour (14:30)']]),
    el('div',{class:'field setrow'},el('span',{text:'Track colour'}),sw),
    H('Map'),
    pick('open','The map opens showing',[['last','Whatever was last showing']].concat(['streets','leaf','lidar','sat','topo'].filter(k=>LD[k]).map(k=>[k,LD[k].n]))),
    tog('cluster','Zoomed out, stand in for the pins','Numbered discs in place of hundreds of pins, each standing for the pins under it; tap one to open it up. Off: every pin at every zoom, which is slow where places are thick.'),
    heatTog, heatFrom,
    tog('pinchStand','Smooth pinching','While two fingers are down the pins are shown as one picture that stretches with the map, and they come back when you let go. Off: every pin is moved on its own, which is slow where places are thick.'),
    dotsTog, dotsMore,
    pick('dbl','A double tap on the map zooms in',[[1,'One step'],[2,'Two steps'],[3,'Three steps'],[4,'Four steps']],'A double tap on a pin goes straight to street level.'),
    pick('randLean','Random leans toward more stars',[[1,'Not at all'],[1.5,'A little'],[2,'Some'],[3.5,'A lot']],'Random, in the bar under the map, opens one place of those your filters allow. The more it leans, the likelier a place with more stars; places of every rating still come up.'),
    tog('hideGone','Hide places with nothing to see','Takes places marked "Nothing visible" or "Marker only" off the map, the Places list and the Near tab. Choosing either one in Filters still shows them. Drowned places stay: something can show at low water.'),
    D.off&&D.off.n?tog('offPlaces','Show places outside the Atlas\u2019s rule','The Atlas is for old buildings: a standing one has to have been put up by 1945, and modern ones are left out. '+D.off.n+' places that are not, near misses among them, are kept off the map. On: they are on the map and in the list, each marked "Outside the rule", and Filters gains a switch that shows only them.'):null,
    tog('nativeLeads','Show Native American sites among the leads','Mounds, pueblos, rock art, heiau and other sites mapped on OpenStreetMap, and old sites on reservation land: turquoise dots when Unchecked leads is on, and rows in the Near tab. Off unless you switch it on here. Many are sacred, protected by law or closed: go only where whoever looks after the place invites visitors.'),
    tog('follow','Keep the map on me as I move','When your dot walks off the edge of the map, the map moves with it.'),
    pick('start','The map opens at',[['last','Where I left it'],['home','My start place']]),
    el('label',{class:'field setrow',for:'set-home'},el('span',{text:'Start place'}),hs,el('small',{class:'snote',text:'Drive times count from here, and the Places list puts the nearest first. While your location is switched on, the list counts from where you are instead. Until you choose a start place, the Atlas uses the start city nearest to where you are or last were.'})),
    el('div',{class:'field setrow'},el('label',{for:'set-find',text:'Or type your start place'}),el('div',{class:'findrow'},fq,fb),fm),
    H('Trip'),
    pick('tripStop','Time at each stop',[20,30,45,60,90,120].map(m=>[m,fmtMin(m)]),'Used for the arrival times and the sunset warning in the Trip tab.'),
    H('Near me'),
    nmPick('r','List what is within',NMR),
    nmPick('al','Buzz when I walk within',NMA,NATIVE?'While a field log is recording the phone buzzes with the screen off too. Old town centres are listed but never buzz.':'Works while the Atlas is open and showing where you are. Old town centres are listed but never buzz.'),
    tog('quietGone','No buzz for places with nothing to see','Places marked "Nothing visible" or "Marker only" are still listed in the Near tab, but do not buzz.'),
    tog('buzzVanished','Buzz for vanished places too','The orange dots: places the federal names file marks as gone. Off, they are listed in the Near tab but never buzz. Turn it on when you want to go and see whether anything is left.'),
    el('small',{class:'snote',text:'Which kinds count (places, leads, vanished places, mines, town centres) is chosen with the chips at the top of the Near tab.'}),
    el('div',{class:'field setrow'},el('span',{id:'set-muted',text:(U.mute&&U.mute.length?U.mute.length+(U.mute.length===1?' place is':' places are')+' silenced: listed in the Near tab, never buzzing.':'No single place is silenced. To silence one (the one by your house, say), tap it in the Near tab, then "Never buzz here".')}),U.mute&&U.mute.length?el('button',{class:'btn sm',id:'set-unmute',type:'button',onclick:()=>{ U.mute=[]; saveNow(); NM.ver++; NM.in.clear(); nmPush(true); showSettings(true); }},'Let them all buzz again'):null),
    H('Field log'),
    pick('detail','Track detail',[['fine','Fine: a point every 2 m'],['normal','Normal: every 4 m'],['coarse','Coarse: every 10 m']],NATIVE?'Coarse also checks GPS less often, which saves some battery on long days. Takes effect on the next recording.':'Takes effect on the next recording.'),
    tog('rawTrack','Show tracks as recorded','Off: a finished log is drawn tidied. Where the track tangled in one small area for minutes, as it does indoors, there is one dot with the time spent, and a jump out and back is left out. Nothing is thrown away: on shows every point as it was saved.'),
    NATIVE?tog('blend','Record with the phone\u2019s blended position','Off: GPS alone, as before. On: Android mixes GPS with Wi-Fi and mobile masts, which often wanders less indoors and between tall buildings. Takes effect on the next recording. Try it on one walk and compare.'):null,
    NATIVE?tog('buzz','Vibrate on "Mark here"','A short buzz so you know the pin was dropped without looking.'):null,
    NATIVE?tog('photoPins','Pictures taken on a walk make pins','When a log\u2019s photos are found, the ones taken at one spot get a pin of your own with the pictures on its page. A pin stands where the camera stood until you move it. Off: pictures stay on the track.'):null,
    NATIVE?tog('autoPhotos','Find photos and video when a log ends'):null,
    NATIVE?pick('near','A photo joins a note within',[[10,'10 m'],[25,'25 m'],[50,'50 m']],'After changing this, use "Look again for photos" on a log. Photos you placed by hand stay put.'):null,
    H('Episode kit'),
    pick('kitBase','Draw the route map picture on',Object.keys(KITMAP).map(k=>[k,KITMAP[k][0]])),
    el('label',{class:'field setrow',for:'set-kitSign'},el('span',{text:'Lines to end every description'}),ks,el('small',{class:'snote',text:'Your channel link, credits or a standing thank-you. The kit adds them to each description it writes, above the Atlas credit.'})),
    H('Sharing and privacy'),
    pick('trim','Trim the ends of a shared walk',[[0,'Do not trim'],[100,'First and last 100 m'],[200,'First and last 200 m'],[500,'First and last 500 m']],'Applies to "Share this walk" and the GPX file, so a shared walk does not show where you parked or live. Your own copy is not changed.'),
    tog('previews','Include photo previews in a shared walk'),
    H('Your data'),
    NATIVE?tog('autoBackup','Save a backup file when a log ends','Download / Lost Hidden Atlas / atlas-backup.json on the phone.'):null);
  dataSections(lb); }
function openSheet(){ sheetMode='map'; $('#sheet-t').textContent='Map options'; $('#sheet-set').classList.remove('back'); $('#sheet-set').setAttribute('aria-label','Settings'); buildSheet(); $('#sheet').hidden=false; $('#scrim').hidden=false; try{ $('#sheet-x').focus({preventScroll:true}); }catch(e){} }
function closeSheet(){ $('#sheet').hidden=true; $('#scrim').hidden=true; }
function buildSheet(){
  if(sheetMode!=='map') return;
  const lb=$('#sheet-b'), keep=lb.scrollTop; lb.textContent=''; lb.classList.remove('guide'); lb.classList.toggle('tips',!!U.ui.tips);
  /* the sheet lists every switch and nothing else; the small print under each shows only when asked for */
  lb.append(el('button',{class:'btn sm '+(U.ui.tips?'on':'pri'),id:'sheet-tips',type:'button','aria-pressed':String(!!U.ui.tips),onclick:()=>{ U.ui.tips=!U.ui.tips; save(); buildSheet(); }},U.ui.tips?'Hide the explanations':'What do these do?'));
  const H=t=>el('h3',{text:t}), note=t=>el('small',{class:'snote',text:t});
  const ck=(id,on,label,sub,fn)=>el('label',Object.assign({class:'lopt',for:id},sub?{title:sub}:{}),el('input',{type:'checkbox',id:id,checked:!!on,onchange:e=>fn(e.target.checked)}),el('span',null,label,sub?el('small',null,sub):null));
  if(schematic){ lb.append(el('p',{style:'margin:8px 0 0',text:LOCAL?'Live imagery could not load, so the map is showing a built-in outline. Old-map overlays and every scouting link still work. Reload when you are back online.':'This online copy cannot load live imagery, so the map is a built-in outline. Old-map overlays and every scouting link still work. Open the Atlas file, or host it, for satellite, leaf-off, LiDAR, public land and owner lookups.'})); }
  else {
    lb.append(H('Leaf-off aerial'));
    const y=el('select',{id:'leaf-year','aria-label':'Flight year',onchange:e=>{ U.ui.year=e.target.value; save(); if(U.ui.base==='leaf') setBase('leaf'); if(cmp.on&&cmp.key==='leaf') setCmp(); }},YEARS.map(v=>el('option',{value:v,text:v==='napp'?'1990s infrared':v==='Latest'?'Latest flight':v})));
    y.value=U.ui.year; lb.append(el('div',{class:'lsub'},el('span',{text:'Flight year'}),y),note('The year applies to New York. Blank? That year skipped this county. Massachusetts, Vermont, New Jersey, Connecticut and New Hampshire show their own latest state flight (the Vermont one is not always leaf-off). Rhode Island, Kansas, Pennsylvania and Maine show theirs once you zoom in past town level. Pennsylvania\'s server is slow: the satellite picture shows first and the bare-tree flight takes its place after a few seconds. Everywhere else is satellite, usually with leaves on.'));
    lb.append(H('LiDAR light'));
    const s=el('select',{id:'lidar-light','aria-label':'Light direction',onchange:e=>lightSet(e.target.value)},Object.keys(LIGHT).map(v=>el('option',{value:v,text:LIGHT[v][0]})));
    s.value=U.ui.light; lb.append(el('div',{class:'lsub'},s),note('Changing the light makes faint walls and grades pop. It applies once you zoom in close, everywhere except Massachusetts, Vermont and Connecticut, which draw their LiDAR with a fixed light. Outside New York and New England the 1-metre LiDAR comes from the USGS at the last few zoom levels and takes a few seconds a tile; a coarser picture shows first.'));
    lb.append(H('Compare two layers'));
    lb.append(ck('cmp-on',cmp.on,'Show a second layer over the map','Drag a divider (Swipe), or lay one over the other (Overlay). The Compare button on the bar steps through both',v=>{ cmp.on=v; cmp.lap=0; setCmp(); cmpSave(); syncBar(); }));
    if(cmp.on){
      const ks=el('select',{id:'cmp-key','aria-label':'Second layer',onchange:e=>{cmp.key=e.target.value;setCmp();cmpSave();}},Object.keys(LD).map(k=>el('option',{value:k,text:LD[k].n}))); ks.value=cmp.key;
      const ms=el('select',{id:'cmp-mode','aria-label':'Compare mode',onchange:e=>{cmp.mode=e.target.value;cmp.lap=0;setCmp();cmpSave();syncBar();}},el('option',{value:'swipe',text:'Swipe'}),el('option',{value:'fade',text:'Overlay'})); ms.value=cmp.mode;
      lb.append(el('div',{class:'lsub'},ks,ms));
      if(cmp.mode==='fade') lb.append(el('div',{class:'lsub'},el('input',{type:'range',id:'cmp-op',min:'0.1',max:'1',step:'0.05',value:String(cmp.op),'aria-label':'Second layer strength',oninput:e=>{cmp.op=Math.min(1,Math.max(0.1,+e.target.value||0.6));map.getPane('cmp').style.opacity=cmp.op;$('#fade-op').value=String(cmp.op);cmpSave();}})));
    }
  }
  lb.append(H('Old survey map'));
  lb.append(ck('hist-on',U.ui.hist,'Lay it over the selected place','1890s–1930s USGS sheets, where one exists',v=>{ U.ui.hist=v; save(); showHist(); syncBar(); if(!v) histFloat(false); }));
  lb.append(el('div',{class:'lsub'},el('span',{text:'Strength'}),el('input',{type:'range',id:'hist-op',min:'0.1',max:'1',step:'0.05',value:String(U.ui.histOp),'aria-label':'Old map strength',oninput:e=>{U.ui.histOp=+e.target.value;save();if(histLayer)histLayer.setOpacity(U.ui.histOp);}})));
  lb.append(H('Lines'));
  Object.keys(LGRP).forEach(g=>{ lb.append(ck('ln-'+g,U.ui.lines[g],LGRP[g][0],null,v=>{ U.ui.lines[g]=v; save(); drawLines(); syncBar(); }));
    if(U.ui.lines[g]||U.ui.tips) lb.append(el('div',{class:'lkeys'},LGRP[g][1].map(k=>el('span',{class:'lkey'},el('span',{class:'sw'+(LK[k][2]?' dash':''),style:'--c:'+LK[k][1]}),LK[k][0])))); });
  lb.append(note('Tap any line for its name and the Atlas places along it.'));
  if(!schematic){
    lb.append(H('Land and owners'));
    lb.append(ck('land-on',U.ui.land,'Public and protected land','From the national protected-areas database. Zoom in to town level',v=>{ U.ui.land=v; save(); drawLand(); syncBar(); }));
    if(U.ui.land||U.ui.tips) lb.append(el('div',{class:'lkeys'},Object.keys(PADC).map(k=>el('span',{class:'lkey'},el('span',{class:'sw',style:'--c:'+PADC[k][1]}),PADC[k][0]))));
    lb.append(ck('lots-on',U.ui.lots,'Lot lines','New York and Massachusetts property lines. Zoom in close',v=>{ U.ui.lots=v; save(); drawLots(); syncBar(); }));
    lb.append(note('Tap Owner? on the bar, then tap the map, to see the public-land unit and the parcel owner at that spot. Long-press the map for the same thing. Massachusetts is covered statewide; in New York not every county shares owner names.'));
  }
  lb.append(H('Leads'));
  lb.append(ck('leads-on',U.ui.leads,'Unchecked leads','Yellow dots: ruins, abandoned buildings, kilns, quarries and old farms that OpenStreetMap volunteers have mapped. Nobody has checked them for the Atlas, so one may be a fine ruin or nothing at all. Every state and province',v=>{ U.ui.leads=v; save(); drawLeads(); syncBar(); if(v&&map&&map.getZoom()<LEADZ) banner('Zoom in to see them: they show from about state level.',false,5000); }));
  lb.append(ck('xl-vanished',xlOn('vanished'),'Vanished places','Hamlets, churches, forts, airfields, hospitals and post offices the federal names file marks as gone: usually nothing is left, sometimes a cellar hole or a cemetery. Orange dots, from town level in. Every state; nobody has checked them',v=>{ xlSet('vanished',v); buildSheet(); }));
  if(xlOn('vanished')) lb.append(ck('xl-schools',U.ui.xl&&U.ui.xl.schools,'Old school sites too','Mostly one-room schoolhouses. There are thousands, so they are off unless you ask',v=>xlSet('schools',v)));
  lb.append(ck('xl-mines',xlOn('mines'),'Old mines and quarries','Iron mines, quarries, clay pits and prospects from U.S. Geological Survey records, most long closed. Grey dots, from town level in. Positions are rough and nobody has checked them; a separate kind of hunting from old buildings',v=>xlSet('mines',v)));
  lb.append(H('Found on LiDAR'));
  lb.append(ck('walls-on',U.ui.walls,'Stone walls','Low straight ridges a program picked out of the LiDAR ground model: field walls, yard walls, walled lanes. Zoom in to street level to see each one; zoomed out, shaded squares show where they are thick, which is where the old farms were. Only pieces that line up into a run, a corner or a yard are drawn; stray short pieces are left out, and so is everything on ground too rough to trust. Unchecked: some are ditch banks or old road edges, and many walls are missed. Only on the public land that has been swept so far'+(WALLS?' ('+WALLS.units.length+' forests and parks, '+WALLS.km+' km of wall)':''),v=>{ U.ui.walls=v; save(); drawWalls(); buildSheet(); }));
  if(U.ui.walls||U.ui.tips) lb.append(el('div',{class:'lkeys'},el('span',{class:'lkey'},el('span',{class:'sw',style:'--c:#ff7a1a'}),'A wall found on LiDAR'),el('span',{class:'lkey'},el('span',{class:'sw',style:'--c:#c2410c;opacity:.5;height:9px'}),'Ground with many walls')));
  lb.append(H('Places with history'));
  lb.append(ck('pock-on',U.ui.pockets,'Historic pockets','Purple discs: old town centres, and other places where historical markers and National Register listings bunch together. They show from the 20-mile scale in; zoom in to street level for the single buildings',v=>{ U.ui.pockets=v; save(); drawPockets(); buildSheet(); syncBar(); }));
  if(U.ui.pockets&&POCK){ const all=pockNear(pockList.mode), other=pockList.mode==='other';
    lb.append(ck('pock-r',U.ui.pockR!==false,'Listed buildings','White dots at street level: buildings and sites on the National Register of Historic Places. Tap one for its name',v=>{ U.ui.pockR=v; save(); pockDetail(); }));
    lb.append(ck('pock-m',U.ui.pockM,'Historical markers','Purple dots at street level: roadside plaques from HMdb.org. Many mark something that is gone, so they are off unless you ask',v=>{ U.ui.pockM=v; save(); pockDetail(); }));
    lb.append(ck('pock-o',U.ui.pockO,'Also show other pockets','Dashed rings: estates, mill sites, battlefields, campuses and city neighbourhoods away from the centre. Off unless you ask, because a city has many',v=>{ U.ui.pockO=v; save(); pockReset(); }));
    const seg=el('div',{class:'pockseg'}); [['rich','Richest'],['near','Nearest'],['other','Other pockets']].forEach(m=>seg.append(el('button',{class:'btn sm'+(pockList.mode===m[0]?' on':''),type:'button','aria-pressed':String(pockList.mode===m[0]),onclick:()=>{ pockList={mode:m[0],n:8}; buildSheet(); }},m[1])));
    const from=homePicked()?'your start place':'the middle of the map';
    lb.append(note(other?'Estates, mill sites, battlefields and other pockets within 40 miles of '+from+'.':'Old town centres within 40 miles of '+from+'. Tap one to go there.'),seg);
    if(all.length){ const ul=el('div',{class:'pocklist'}); all.slice(0,pockList.n).forEach(o=>ul.append(el('button',{class:'btn sm',type:'button',onclick:()=>{ closeSheet(); map.setView([o.k[0],o.k[1]],15); }},el('b',{text:o.k[7]}),el('small',{text:' '+pockLine(o)})))); lb.append(ul);
      if(all.length>pockList.n) lb.append(el('button',{class:'btn sm',type:'button',id:'pock-more',onclick:()=>{ pockList.n+=8; buildSheet(); }},'Show more ('+(all.length-pockList.n)+')')); }
    else lb.append(note('None are mapped within 40 miles of '+from+' yet. The layer covers '+(Object.keys(POCK.s||{}).length>12?Object.keys(POCK.s).length+' states':Object.keys(POCK.s||{}).map(x=>STATE[x]||x).join(', '))+' so far.')); }
  { const has=U.custom.some(x=>x.from&&x.from.ph)||pref('hideSpots');      /* only in the Android app, or for a reader whose pictures have made pins: the sheet stays short for everybody else */
    if(NATIVE||has) lb.append(H('My photo spots'));
    if(NATIVE) lb.append(el('button',{class:'btn sm',type:'button',id:'photo-place',title:'Pick one of the phone\u2019s photos: it becomes a pin of your own where it was taken',onclick:photoPick},'Make a place from a photo'));
    if(has) lb.append(ck('spots-off',pref('hideSpots'),'Hide unnamed photo spots','The pins your pictures made that you have not named yet. "Pins to move" under Filters still lists them, and on a walk their pictures show as dots again.',v=>{ setPref('hideSpots',v); refresh(); const l=shownLog&&logById(shownLog); if(l) showLog(l,false); })); }
  if(map&&!schematic){ lb.append(H('Offline'));
    lb.append(el('button',{class:'btn sm',type:'button',id:'view-off','aria-expanded':String(viewOpen),onclick:()=>{ viewOpen=!viewOpen; buildSheet(); }},viewOpen?'Close':'Save this map view for offline…'));
    if(viewOpen) lb.append(viewBox()); }
  lb.scrollTop=keep;
}
function goSchematic(){
  if(schematic) return; schematic=true;
  if(baseLayer){ map.removeLayer(baseLayer); baseLayer=null; } if(cmpLayer){ map.removeLayer(cmpLayer); cmpLayer=null; } $('#swipe').hidden=true;
  let g; try{ g=JSON.parse(document.getElementById('d-base').textContent); }catch(e){ g=null; }
  if(g){ const cv=L.canvas({padding:0.3}); const css=getComputedStyle(document.documentElement); const v=n=>css.getPropertyValue(n).trim();
    const flip=c=>c.map(p=>[p[1],p[0]]);
    g.counties.forEach(c=>L.polyline(flip(c),{renderer:cv,color:v('--line'),weight:1,interactive:false}).addTo(map));
    g.lakes.forEach(c=>L.polygon(flip(c),{renderer:cv,color:v('--water'),weight:1,fillColor:v('--water'),fillOpacity:0.35,interactive:false}).addTo(map));
    g.rivers.forEach(c=>L.polyline(flip(c),{renderer:cv,color:v('--water'),weight:2,interactive:false}).addTo(map));
    g.roads.forEach(r=>L.polyline(flip(r.c),{renderer:cv,color:v('--brown'),weight:r.t?1.6:0.8,opacity:r.t?0.8:0.5,interactive:false}).addTo(map));
    g.towns.forEach(t=>L.marker([t[1],t[2]],{interactive:false,keyboard:false,icon:L.divIcon({className:'townlbl'+(t[3]?' big':''),html:'',iconSize:[0,0]})}).addTo(map).getElement().textContent=t[0]);
  }
  banner(LOCAL?'Live map imagery could not load, so you are seeing a built-in outline. Check your connection and reload.':'This online copy cannot load live map imagery. Pins, old maps, drive times and links all work here; open the Atlas file on a computer for satellite, leaf-off and LiDAR.',true,14000);
  buildBar(); showHist(); if(sel&&view==='detail') renderDetail(sel);
}

/* rail and canal lines */
const LK={ab:['Abandoned railroad','#ff5a1f','8 6'],tr:['Old trolley line','#e83fd0','2 6'],tl:['Rail trail on an old line','#12a150','8 6'],di:['Disused track, rails still down','#ffab1f',null],rr:['Railroad in use','#2b3136',null],co:['Old canal','#00b3ff','7 5'],cn:['Canal in use','#1464d2',null]};
const LGRP={oldrail:['Old rail and trolley lines',['ab','tr','tl','di']],canal:['Canals, old and current',['co','cn']],rail:['Railroads in use',['rr']]};
let LINES=null, lineLayer={}, lineHi=null, lineCanvas=null;
function prepLines(a){ a.forEach(f=>{ let x=90,b=-90,c=180,d=-180; f.c.forEach(p=>p.forEach(q=>{ if(q[0]<x)x=q[0]; if(q[0]>b)b=q[0]; if(q[1]<c)c=q[1]; if(q[1]>d)d=q[1]; })); f.bb=[x,c,b,d]; }); return a; }
function lineChunks(f){ if(f.c.length<2) return [f.c]; const m={}, o=[]; f.c.forEach(p=>{ const k=Math.floor(p[0][0]*2)+','+Math.floor(p[0][1]*2); if(!m[k]){ m[k]=[]; o.push(m[k]); } m[k].push(p); }); return o; }
let linesWait=null, linesTold=false;
/* ---- where the lines come from ----
   The Android app and the single-file copies hold every line in one file (data/lines.json, or the page itself).
   The hosted copy fetches them a state at a time, because all of them together are several megabytes and a reader looks
   at one or two states. The page data lists what there is (D.lx, written by tools/lines_split.py):
     data/lines/wide.json     every state's lines thinned for a wide view: what zoom 8 and wider are drawn from
     data/lines/<state>.json  one state at full detail: fetched from zoom 9 for each state with lines in or near the view,
                              and for the state a place page is in
   LINES is then whatever has arrived so far, so the code below never assumes a line is there. Each address carries a
   stamp of its content, and the offline worker keeps these files across builds (sw.js). */
const LX=HOSTED&&!AT&&D.lx&&D.lx.s?D.lx:null, LWIDE=2;         /* LWIDE: how many levels of LLEV are drawn from wide.json */
let lineWide=null, lineWideWait=0, lineGot={}, lineCells=null;   /* lineGot: state -> 1 asked for, 2 here, or the time it failed */
function linesData(){ if(LINES) return LINES; if(LX) return LINES=[]; const n=document.getElementById('d-lines'); if(!n){ loadLines(); return []; }
  try{ LINES=JSON.parse(n.textContent); }catch(e){ LINES=[]; } return prepLines(LINES); }
function linesArrived(full){ drawLines();
  if(full&&sel&&view==='detail'&&!/^(INPUT|TEXTAREA|SELECT)$/.test((document.activeElement||{}).tagName||'')){ const v=$('#v-detail'), y=v.scrollTop; renderDetail(sel); v.scrollTop=y; } }
function linesFailed(){ if(!linesTold){ linesTold=true; banner('Old rail and canal lines could not load. They will try again when you are back online.',true,7000); } }
function loadLines(){ if(linesWait||LINES) return;
  linesWait=(AT?AT.fetch('data/lines.json'):fetch('data/lines.json'+VQ)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); }).then(a=>{ LINES=prepLines(a); linesArrived(true); })
    .catch(()=>{ linesWait=null; linesFailed(); }); }
/* the states with lines in a box, from the quarter-degree squares each state's lines touch (LSQ squares to a degree, as
   SQ in tools/lines_split.py) */
const LSQ=4;
let lineBox=null;                                              /* the box round every line there is */
function lineStatesIn(s,w,n,e){ const out=new Set(); if(!LX) return out;
  if(!lineCells){ lineCells=new Map(); let a0=1e9,b0=1e9,a1=-1e9,b1=-1e9; Object.keys(LX.s).forEach(k=>{ const c=LX.s[k].c||[]; for(let i=0;i<c.length;i+=2){ const q=c[i]+','+c[i+1], a=lineCells.get(q); if(a) a.push(k); else lineCells.set(q,[k]);
      if(c[i]<a0)a0=c[i]; if(c[i]>a1)a1=c[i]; if(c[i+1]<b0)b0=c[i+1]; if(c[i+1]>b1)b1=c[i+1]; } }); lineBox=a1>=a0?L.latLngBounds([a0/LSQ,b0/LSQ],[(a1+1)/LSQ,(b1+1)/LSQ]):null; }
  if(n===undefined) return out;                                /* called only to work out lineBox */
  const i0=Math.floor(s*LSQ), i1=Math.floor(n*LSQ), j0=Math.floor(w*LSQ), j1=Math.floor(e*LSQ); if((i1-i0+1)*(j1-j0+1)>12000) return out;
  for(let i=i0;i<=i1;i++) for(let j=j0;j<=j1;j++){ const a=lineCells.get(i+','+j); if(a) a.forEach(k=>out.add(k)); }
  return out; }
function lineFetch(k){ const g=lineGot[k]; if(g===1||g===2||(g&&Date.now()-g<30000)) return; lineGot[k]=1;
  fetch('data/lines/'+k+'.json?v='+LX.s[k].h).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
    .then(a=>{ lineGot[k]=2; LINES=(LINES||[]).concat(prepLines(a)); lineForget(LWIDE,LLEV.length+1); linesArrived(true);
      /* the wide picture too, a little later, so that zooming out works with no signal; not when no line is switched on (a place page asked) or the phone is saving data */
      if(!lineWide&&Object.keys(LGRP).some(g=>U.ui.lines[g])&&!(navigator.connection&&navigator.connection.saveData)) setTimeout(lineWideFetch,6000); })
    .catch(()=>{ lineGot[k]=Date.now(); linesFailed(); }); }
function lineWideFetch(){ if(lineWide||lineWideWait===1||Date.now()-lineWideWait<30000) return; lineWideWait=1;
  fetch('data/lines/wide.json?v='+LX.w).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
    .then(j=>{ lineWide=j; lineWideWait=0; lineForget(0,LWIDE); linesArrived(false); })
    .catch(()=>{ lineWideWait=Date.now(); const z=map?map.getZoom():0; if(z>=LMINZ&&lineLevel(z)>=0&&lineLevel(z)<LWIDE) linesFailed(); }); }
/* new lines have arrived: take what was drawn from the old set off the map and forget it (levels a to b-1 of LLEV; the
   close-up pieces too when b is past the last level). The next syncLines() builds it again, for the view only. */
function lineForget(a,b){ for(let i=a;i<b&&i<LLEV.length;i++){ const m=lineIdx[i]; if(m){ m.forEach(t=>{ if(t.on) map.removeLayer(t.pl); }); lineIdx[i]=null; } }
  if(b>LLEV.length&&lineSet){ Object.keys(lineSet).forEach(g=>lineSet[g].forEach(c=>{ if(c.on) map.removeLayer(c.pl); })); lineSet=null; } }
function linesRetry(){ linesTold=false; if(lineWideWait>1) lineWideWait=0; Object.keys(lineGot).forEach(k=>{ if(lineGot[k]>2) delete lineGot[k]; }); }
/* the state files for some spots (a place page, an area being saved for offline) */
function linesWarm(pts){ if(LX) pts.forEach(p=>lineStatesIn(p.lat-0.01,p.lon-0.01,p.lat+0.01,p.lon+0.01).forEach(lineFetch)); }
function distToPart(lat,lon,part){ const kx=Math.cos(rad(lat))*111320, ky=110540; let best=1e12;
  for(let i=1;i<part.length;i++){ const ax=(part[i-1][1]-lon)*kx, ay=(part[i-1][0]-lat)*ky, bx=(part[i][1]-lon)*kx, by=(part[i][0]-lat)*ky, dx=bx-ax, dy=by-ay, L=dx*dx+dy*dy; let t=L?-(ax*dx+ay*dy)/L:0; t=t<0?0:t>1?1:t; const x=ax+t*dx, y=ay+t*dy, d2=x*x+y*y; if(d2<best) best=d2; }
  return Math.sqrt(best); }
function distToFeat(p,f,parts){ const m=0.006; if(!parts&&(p.lat<f.bb[0]-m||p.lat>f.bb[2]+m||p.lon<f.bb[1]-m||p.lon>f.bb[3]+m)) return 1e9; let best=1e9; (parts||f.c).forEach(pt=>{ const d=distToPart(p.lat,p.lon,pt); if(d<best) best=d; }); return best; }
const LGOF={ab:'r',tr:'r',tl:'r',di:'r',co:'c',cn:'x',rr:'x'};
function corridor(f,part){
  const grp=LGOF[f.k]; let base=[];
  if(f.n&&!part) linesData().forEach(g=>{ if(g.n===f.n&&LGOF[g.k]===grp) base=base.concat(g.c); }); else base=[part||f.c[0]];
  if(grp==='x') return base;
  let a=90,b=-90,c=180,d=-180; base.forEach(p=>p.forEach(q=>{ if(q[0]<a)a=q[0]; if(q[0]>b)b=q[0]; if(q[1]<c)c=q[1]; if(q[1]>d)d=q[1]; })); const m=0.002;
  const near=q=>{ if(q[0]<a-m||q[0]>b+m||q[1]<c-m||q[1]>d+m) return false; for(let i=0;i<base.length;i++){ if(distToPart(q[0],q[1],base[i])<=80) return true; } return false; };
  const out=base.slice(), have=new Set(base);
  linesData().forEach(g=>{ if(LGOF[g.k]!==grp) return; g.c.forEach(pt=>{ if(have.has(pt)) return; if(near(pt[0])||near(pt[pt.length-1])) out.push(pt); }); });
  return out;
}
function lineLabel(f){ return f.n||('an unnamed '+LK[f.k][0].toLowerCase()); }
function setLine(sel2,quiet){
  if(lineHi&&map){ map.removeLayer(lineHi); lineHi=null; }
  if(!sel2){ F.line=null; return; }
  const f=sel2.f, parts=corridor(f,sel2.parts?sel2.parts[0]:null), ids=new Set(), ord=new Map();
  let a=90,b=-90,c=180,d=-180; parts.forEach(p=>p.forEach(q=>{ if(q[0]<a)a=q[0]; if(q[0]>b)b=q[0]; if(q[1]<c)c=q[1]; if(q[1]>d)d=q[1]; }));
  const byLat=(b-a)*111>(d-c)*82;
  sites().forEach(s=>{ const p=pos(s); if(distToFeat(p,f,parts)<=450){ ids.add(s.id); ord.set(s.id,byLat?-p.lat:p.lon); } });
  F.line={k:f.k,label:lineLabel(f)+' and the segments it joins',ids:ids,ord:ord};
  if(map){ lineHi=L.polyline(parts,{pane:'lines',renderer:lineCanvas,color:'#ffe600',weight:9,opacity:0.55,interactive:false}).addTo(map); lineHi.bringToBack(); }
  if(!quiet){ showView('list'); sel=null; drawSel(); showHist(); refresh(); if(map){ try{ map.fitBounds(L.latLngBounds(parts.reduce((x,p)=>x.concat(p),[])).pad(0.1)); }catch(e){} } }
}
function lineWidePopup(k,latlng){
  const box=el('div',{class:'ctx'},el('b',{text:LK[k][0]}),el('span',{style:'color:#5b6660',text:'Zoom in for its name and the Atlas places along it.'}),
    el('button',{class:'btn sm',type:'button',onclick:()=>{ map.closePopup(); map.setView(latlng,11); }},'Zoom in here'));
  L.popup({maxWidth:270}).setLatLng(latlng).setContent(box).openOn(map); }
function linePopup(f,part,latlng){
  const whole={f:f}, one={f:f,parts:[part]}; const tgt=f.n?whole:one;
  const cp=corridor(f,f.n?null:part); const n=sites().filter(s=>distToFeat(pos(s),f,cp)<=450).length;
  const box=el('div',{class:'ctx'},el('b',{text:f.n||'Unnamed line'}),el('span',{style:'color:#5b6660',text:LK[f.k][0]+(f.y?' · '+f.y:'')}),
    f.k==='tl'?el('span',{style:'color:#5b6660',text:'Mapped as a path or trail today. Check the trail name for access.'}):null,
    el('button',{class:'btn sm',type:'button',disabled:!n,onclick:()=>{ map.closePopup(); setLine(tgt); }},n?('Show the '+n+' Atlas place'+(n>1?'s':'')+' along it'):'No Atlas places within 450 m'),
    ext('https://www.google.com/maps/search/?api=1&query='+latlng.lat.toFixed(5)+','+latlng.lng.toFixed(5),'This spot in Google Maps','btn sm'));
  L.popup({maxWidth:270}).setLatLng(latlng).setContent(box).openOn(map);
}
/* ---- drawing the lines fast ----
   The lines are 108,000 points in 16,000 pieces. Leaflet works out every point of every layer on the map again at each
   zoom step, in view or not, and each layer costs something on top of its points. So what is on the map depends on the zoom:
   - zoom 13 and closer: one layer for each piece of each line, at full detail, only where its half-degree cell is in or
     near the view. A tap picks the line directly.
   - wider than that (LLEV): one layer for each kind of line in each square of the map, thinned to what a pixel can show at
     that zoom, and only the squares in or near the view. The squares grow as the map zooms out. Measured round Albany:
     zoom 8 had 21,000 points on the map and has 13,500; zoom 9 had 337 layers and has 35.
   - one layer draws both the white casing and the colour, where there used to be two. */
const CasedLine=L.Polyline.extend({ _updatePath:function(){ const r=this._renderer, o=this.options; if(!r||!r._updatePoly) return;
  const c=o.color, w=o.weight, d=o._dashArray, op=o.opacity;
  o.color='#ffffff'; o.weight=o.casing; o._dashArray=null; o.opacity=0.75; r._updatePoly(this);
  o.color=c; o.weight=w; o._dashArray=d; o.opacity=op; r._updatePoly(this); } });
function thinPart(part,tol){ const n=part.length; if(n<3) return part;      /* Douglas-Peucker, in degrees */
  const keep=new Uint8Array(n); keep[0]=keep[n-1]=1; const st=[0,n-1], kx=Math.cos(rad(part[0][0])), t2=tol*tol;
  while(st.length){ const b=st.pop(), a=st.pop(), ax=part[a][1]*kx, ay=part[a][0], dx=part[b][1]*kx-ax, dy=part[b][0]-ay, l2=dx*dx+dy*dy; let md=0, mi=-1;
    for(let i=a+1;i<b;i++){ const px=part[i][1]*kx-ax, py=part[i][0]-ay; let t=l2?(px*dx+py*dy)/l2:0; t=t<0?0:t>1?1:t; const ex=px-t*dx, ey=py-t*dy, e=ex*ex+ey*ey; if(e>md){ md=e; mi=i; } }
    if(md>t2){ keep[mi]=1; st.push(a,mi,mi,b); } }
  const out=[]; for(let i=0;i<n;i++) if(keep[i]) out.push(part[i]); return out; }
let lineSet=null;
const LKG={}; Object.keys(LGRP).forEach(g=>LGRP[g][1].forEach(k=>{ LKG[k]=g; }));              /* kind of line -> its switch */
function lineSets(){ if(lineSet) return lineSet; const data=linesData(); if(!data.length) return null; lineSet={};
  Object.keys(LGRP).forEach(g=>{ lineSet[g]=[]; });
  data.forEach(f=>{ const g=LKG[f.k]; if(!lineSet[g]) return; lineChunks(f).forEach(ch=>{ let a=90,b=-90,c=180,d=-180; ch.forEach(p=>p.forEach(q=>{ if(q[0]<a)a=q[0]; if(q[0]>b)b=q[0]; if(q[1]<c)c=q[1]; if(q[1]>d)d=q[1]; }));
    lineSet[g].push({f:f,ch:ch,b:L.latLngBounds([a,c],[b,d]),pl:null,on:false}); }); });
  return lineSet; }
/* wide: square ends and plain corners. Rounding every end and corner of thousands of short pieces was a third of the cost
   of drawing a wide view, and cannot be seen on a line under 3 pixels thick. */
const lineStyle=(k,wide)=>{ const st=LK[k], o={pane:'lines',renderer:lineCanvas,color:st[1],weight:k==='rr'?1.5:2.6,casing:k==='rr'?3.5:5,opacity:1,dashArray:st[2],bubblingMouseEvents:false};
  if(wide){ o.lineCap='butt'; o.lineJoin='bevel'; } return o; };
function lineMake(c){ const f=c.f, pl=new CasedLine(c.ch,lineStyle(f.k));
  pl.on('click',e=>{ if(adding||pickingHome||asking){ onMapClick(e); return; } let part=c.ch[0], bd=1e12; if(c.ch.length>1) c.ch.forEach(q=>{ const d=distToPart(e.latlng.lat,e.latlng.lng,q); if(d<bd){ bd=d; part=q; } }); linePopup(f,part,e.latlng); });
  return pl; }
/* The wider levels. z: the closest zoom the level serves; cell: the side of its squares in degrees; tol: how
   far a thinned line may stray, in degrees of latitude, about one pixel at that zoom. */
const LLEV=[{z:6,cell:8,tol:0.016},{z:8,cell:2,tol:0.004},{z:10,cell:1,tol:0.0009},{z:12,cell:0.5,tol:0.00018}];
const lineLevel=z=>{ for(let i=0;i<LLEV.length;i++) if(z<=LLEV[i].z) return i; return -1; };
const LMINZ=5;      /* wider than this (the whole country on a phone) the lines are a smudge on one corner: none are drawn, and the hosted copy fetches none */
let lineIdx=[];
function lineTiles(li){ if(lineIdx[li]) return lineIdx[li]; const wide=!!LX&&li<LWIDE; if(wide&&!lineWide) return null;
  const S=LLEV[li].cell, m=new Map();
  const put=(k,p)=>{ const key=k+'|'+Math.floor(p[0][0]/S)+','+Math.floor(p[0][1]/S); let t=m.get(key); if(!t){ t={k:k,raw:[],a:90,b:-90,c:180,d:-180,pl:null,on:false}; m.set(key,t); }
    t.raw.push(p); p.forEach(q=>{ if(q[0]<t.a)t.a=q[0]; if(q[0]>t.b)t.b=q[0]; if(q[1]<t.c)t.c=q[1]; if(q[1]>t.d)t.d=q[1]; }); };
  if(wide) Object.keys(lineWide).forEach(k=>{ if(LKG[k]) lineWide[k].forEach(p=>put(k,p)); });
  else linesData().forEach(f=>{ if(LKG[f.k]) f.c.forEach(p=>put(f.k,p)); });
  m.forEach(t=>{ t.bb=L.latLngBounds([t.a,t.c],[t.b,t.d]); });
  return lineIdx[li]=m; }
function lineTileMake(t,li){ const tol=LLEV[li].tol, min=tol*1.3, geo=[], k=t.k;
  t.raw.forEach(p=>{ const q=thinPart(p,tol); if(q.length>2||Math.abs(q[0][0]-q[q.length-1][0])+Math.abs(q[0][1]-q[q.length-1][1])>min) geo.push(q); });      /* a piece shorter than a pixel is left out */
  if(!geo.length) return false;
  const pl=new CasedLine(geo,lineStyle(k,true));
  pl.on('click',e=>{ if(adding||pickingHome||asking){ onMapClick(e); return; } const la=e.latlng.lat, lo=e.latlng.lng; let bf=null, bp=null, bd=1e12;
    linesData().forEach(f=>{ if(f.k!==k||la<f.bb[0]-0.1||la>f.bb[2]+0.1||lo<f.bb[1]-0.1||lo>f.bb[3]+0.1) return; f.c.forEach(q=>{ const d=distToPart(la,lo,q); if(d<bd){ bd=d; bf=f; bp=q; } }); });
    /* the hosted copy, wide view: the line under the finger may be in a state not fetched yet, and the nearest line that
       has been fetched is then some other one. 12 pixels and the thinning are as far as the real line can be from a tap. */
    if(LX&&li<LWIDE&&bd>12*40075016*Math.cos(rad(la))/(256*Math.pow(2,map.getZoom()))+tol*111000){ lineWidePopup(k,e.latlng); return; }
    if(bf) linePopup(bf,bp,e.latlng); });
  return pl; }
function syncLines(){ if(!map||(!LX&&!lineSets())) return; const z=map.getZoom(), li=z<LMINZ?-2:lineLevel(z), vb=map.getBounds().pad(0.35);      /* li: a level of LLEV, -1 close up, -2 too wide to draw any */
  if(LX&&li>-2&&Object.keys(LGRP).some(g=>U.ui.lines[g])){     /* the hosted copy: ask for what this view is drawn from */
    if(li<0||li>=LWIDE) lineStatesIn(vb.getSouth(),vb.getWest(),vb.getNorth(),vb.getEast()).forEach(lineFetch);
    else { lineStatesIn(); if(lineBox&&vb.intersects(lineBox)) lineWideFetch(); } }      /* a wide view of ground with no lines at all fetches nothing */
  LLEV.forEach((_,i)=>{ if(i!==li&&!lineIdx[i]) return;                        /* a level never looked at has nothing on the map */
    const T=lineTiles(i); if(!T) return;                                       /* the wide picture has not arrived yet */
    T.forEach(t=>{ const want=i===li&&!!U.ui.lines[LKG[t.k]]&&vb.intersects(t.bb);
      if(want){ if(t.pl===null) t.pl=lineTileMake(t,i); if(t.pl&&!t.on){ t.pl.addTo(map); t.on=true; } }
      else if(t.on){ map.removeLayer(t.pl); t.on=false; } }); });
  const S=lineSets();
  if(S) Object.keys(LGRP).forEach(g=>{ const on=li===-1&&!!U.ui.lines[g];
    S[g].forEach(c=>{ const want=on&&vb.intersects(c.b); if(c.on===want) return;
      if(want){ if(!c.pl) c.pl=lineMake(c); c.pl.addTo(map); } else map.removeLayer(c.pl);
      c.on=want; }); });
  if(lineHi) lineHi.bringToBack(); }
function drawLines(){
  if(!map) return; if(!lineCanvas){ map.createPane('lines').style.zIndex=380; lineCanvas=L.canvas({pane:'lines',tolerance:7}); }
  if(!LINES){ linesData(); if(!LINES) return; }
  if(!map._lnOn){ map._lnOn=true; map.on('moveend',syncLines); }
  syncLines();
}
function nearLines(p){ linesWarm([p]); const out=[], seen=new Set(); linesData().forEach(f=>{ if(f.k==='rr'||f.k==='cn') return; if(f.n){ const d=distToFeat(p,f); if(d<=350&&!seen.has(f.k+f.n)){ seen.add(f.k+f.n); out.push({f:f,d:d}); } }
    else f.c.forEach(part=>{ const d=distToFeat(p,f,[part]); if(d<=350) out.push({f:f,parts:[part],d:d}); }); });
  return out.sort((a,b)=>a.d-b.d).slice(0,6); }

/* public land, lot lines, leads, and "whose land is it" */
const PADC={OA:['Open to the public','#1a9641'],RA:['Restricted: permit, fee or season','#e08a00'],XA:['Closed to the public','#d7191c'],UK:['Access not recorded','#7b6fb5']};
const PADRANK={OA:0,RA:1,UK:2,XA:3};
const PADU='https://services.arcgis.com/v01gqwM5QqNysAAi/arcgis/rest/services/PADUS_Public_Access/FeatureServer/0/query';
const PARU='https://services6.arcgis.com/EbVsqZ18sv1kVJ3k/arcgis/rest/services/NYS_Tax_Parcels_Public/FeatureServer/1/query';
const CNTU='https://services6.arcgis.com/EbVsqZ18sv1kVJ3k/arcgis/rest/services/NYS_Civil_Boundaries/FeatureServer/2/query';
const PCLASS={1:'Agricultural',2:'Residential',3:'Vacant land',4:'Commercial',5:'Recreation and entertainment',6:'Community services',7:'Industrial',8:'Public services',9:'Wild, forest, conservation land or public park'};
const MAPU='https://services1.arcgis.com/hGdibHYSPO59RG1h/arcgis/rest/services/Massachusetts_Property_Tax_Parcels/FeatureServer/0/query';
const MAUSE={0:'Mixed use',1:'Residential',2:'Open space',3:'Commercial',4:'Industrial',5:'Personal property',6:'Forest land (Chapter 61)',7:'Farm land (Chapter 61A)',8:'Recreation land (Chapter 61B)',9:'Tax-exempt: public, charitable or religious'};
const PCX={695:'Cemetery',931:'State Forest Preserve',932:'State reforestation land',961:'State park',963:'Municipal park'};
const land={grp:null,cv:null,cells:new Map(),seen:new Set(),told:false};
function drawLand(){
  if(!map) return;
  if(!U.ui.land||schematic){ if(land.grp) map.removeLayer(land.grp); return; }
  if(!land.grp){ const pn=map.createPane('land'); pn.style.zIndex=330; pn.style.pointerEvents='none'; land.cv=L.canvas({pane:'land',padding:0.3}); land.grp=L.layerGroup(); }
  land.grp.addTo(map);
  if(map.getZoom()<11) return;
  const b=map.getBounds(), CW=0.25, CH=0.2; let n=0;
  for(let x=Math.floor(b.getWest()/CW);x<=Math.floor(b.getEast()/CW);x++) for(let y=Math.floor(b.getSouth()/CH);y<=Math.floor(b.getNorth()/CH);y++){
    const k=x+','+y; if(land.cells.has(k)||n>=12) continue; n++; land.cells.set(k,1); loadLand(x*CW,y*CH,CW,CH,k); } }
async function loadLand(w,s,cw,ch,k){
  try{ const u=PADU+'?where=1%3D1&geometry='+[w,s,w+cw,s+ch].map(v=>v.toFixed(3)).join(',')+'&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&outFields=OBJECTID,Unit_Nm,Pub_Access&outSR=4326&maxAllowableOffset=0.0004&geometryPrecision=5&f=geojson';
    const j=await (await fetch(u)).json(); if(!j||!j.features) throw new Error('no data');
    j.features.forEach(f=>{ const id=f.properties.OBJECTID; if(land.seen.has(id)||!f.geometry) return; land.seen.add(id); const c=(PADC[f.properties.Pub_Access]||PADC.UK)[1];
      L.geoJSON(f,{pane:'land',renderer:land.cv,interactive:false,style:{color:c,weight:1.2,opacity:0.9,fillColor:c,fillOpacity:0.2}}).addTo(land.grp); });
  }catch(e){ land.cells.delete(k); if(!land.told){ land.told=true; banner(navigator.onLine===false?'Public land needs a signal to load.':'Public land could not load here. It works when the Atlas is opened as a file or from your own web address.',true,9000); } } }
function drawLots(){
  if(!map) return;
  if(!U.ui.lots||schematic){ if(lotLayer) map.removeLayer(lotLayer); return; }
  if(!lotLayer){ const pn=map.createPane('lots'); pn.style.zIndex=340; pn.style.pointerEvents='none';
    lotLayer=new FnLayer('',{pane:'lots',minZoom:15,maxZoom:20,attribution:'NYS DEC, MassGIS parcels',fn:c=>{ const p=tileCenter(c);
      if(regionOf(p[0],p[1])==='ma') return xyz('https://tiles.arcgis.com/tiles/hGdibHYSPO59RG1h/arcgis/rest/services/MassGIS_Level3_Parcels/MapServer/tile/{z}/{y}/{x}',c,20);
      return exportUrl('https://gisservices.dec.ny.gov/arcgis/rest/services/parcel_boundaries/MapServer/export',c,'&transparent=true').replace('format=jpg','format=png32'); }}); }
  lotLayer.addTo(map); }
/* Dots that are on the map only while they are in or near the view. Leaflet works out the position of every layer on the
   map again at each zoom step, on screen or not, so a few thousand dots a long way off made every zoom step slow.
   V = viewDots(); viewSync(V, the items wanted now, make(item) -> layer) returns how many were added. */
function viewDots(){ return {grp:L.layerGroup(),on:new Set(),mk:new Map()}; }
/* An odd find inside a place (a photograph in its gallery marked odd, with a position of its own) is a small dot in the colour of the
   curiosities from zoom ODDZ in, where the place's own pin no longer covers it (the owner, December 7, 2026: "they should still show
   in map, the location data seems accurate enough its helpful"). A tap opens the place at that photograph. Only for places the filters show. */
const ODDZ=17; let oddGrp=null, ODDS=null;
function oddRows(){ if(!ODDS){ ODDS=[]; Object.keys(PHXX||{}).forEach(id=>(PHXX[id]||[]).forEach(v=>{ if(v[7]&&typeof v[8]==='number'&&typeof v[9]==='number') ODDS.push({id:id,lat:v[8],lon:v[9],cap:v[6]||'',src:phxAbs(v[0])}); })); } return ODDS; }
function oddOpen(o){ const s=BASE.find(q=>q.id===o.id); if(!s) return; dlog('open','odd find at '+o.id+(o.cap?': '+o.cap:'')); GALWANT={id:o.id,src:o.src}; if(sel&&sel.id===s.id) renderDetail(s); else select(s,null); }
function oddSync(){ if(!map||!oddGrp) return; const z=map.getZoom(), R=z<ODDZ?[]:oddRows(); let want=[];
  if(R.length){ const b=map.getBounds().pad(0.2), vis=new Set(visible.map(x=>x.id)); want=R.filter(o=>vis.has(o.id)&&b.contains([o.lat,o.lon])); }
  viewSync(oddGrp,want,o=>{ const m=L.circleMarker([o.lat,o.lon],{pane:'lines',renderer:lineCanvas,radius:6.5,color:'#fff',weight:2,fillColor:(CAT.curio||[0,'#7a3b8f'])[1],fillOpacity:1,bubblingMouseEvents:false});
    m.on('click',e=>{ if(adding||pickingHome||asking){ onMapClick(e); return; } oddOpen(o); }); return m; }); }
function drawOdd(){ if(!map||!oddRows().length&&!oddGrp) return; if(!lineCanvas){ map.createPane('lines').style.zIndex=380; lineCanvas=L.canvas({pane:'lines',tolerance:7}); }
  if(!oddGrp){ oddGrp=viewDots(); oddGrp.grp.addTo(map); map.on('moveend',oddSync); }
  oddSync(); }
function oddReset(){ if(oddGrp){ viewSync(oddGrp,[],()=>null); oddGrp.mk.clear(); } ODDS=null; drawOdd(); }
try{ window.__atlasOdd=()=>({all:oddRows().length,on:oddGrp?oddGrp.on.size:0,at:oddGrp?[...oddGrp.on].map(o=>[o.lat,o.lon]):[]}); window.__atlasOddTap=i=>{ const o=oddGrp&&[...oddGrp.on][i]; if(o) oddOpen(o); }; }catch(e){}
function viewSync(V,want,make){ const w=new Set(want); let added=0;
  V.on.forEach(x=>{ if(!w.has(x)){ V.grp.removeLayer(V.mk.get(x)); V.on.delete(x); } });
  want.forEach(x=>{ if(V.on.has(x)) return; let m=V.mk.get(x); if(!m){ m=make(x); V.mk.set(x,m); } V.grp.addLayer(m); V.on.add(x); added++; });
  return added; }
let LEADS=null, leadGrp=null;
/* Lead dots show from zoom LEADZ in. Since November 2026 the leads cover the whole continent (7,400 of them): a view of
   half a country held thousands of dots and each zoom step took over half a second on a phone. At LEADZ and closer the
   most a view holds is about what the Northeast alone held before. */
const LEADZ=6;
/* Native American sites and leads on reservation land are their own category, kept in a second file (tools/leads.py), which
   data/leads.json names in x.native. The Atlas asks for it only when a reader has switched "nativeLeads" on under the gear
   and leads are in use; its rows carry a fifth value, 1, and are drawn (turquoise), listed in Near and tapped like any lead
   while the switch is on. Switched off, which is how it starts, none of it is fetched, drawn or listed. */
function leadRows(){ return LEADS.xp&&pref('nativeLeads')?(LEADS.all||(LEADS.all=LEADS.p.concat(LEADS.xp))):LEADS.p; }
function leadsMore(){ const x=LEADS&&LEADS.x&&LEADS.x.native; if(!x||!pref('nativeLeads')||LEADS.xp||leadsMore.wait||Date.now()-(leadsMore.fail||0)<30000) return;
  const p='data/leads/native-'+x.h+'.json';
  leadsMore.wait=(AT?AT.fetch(p):fetch(p+'?v='+x.h)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
    .then(j=>{ const ix=j.t.map(n=>{ let i=LEADS.t.indexOf(n); if(i<0) i=LEADS.t.push(n)-1; return i; }); LEADS.xp=j.p.map(q=>[q[0],q[1],ix[q[2]],q[3],1]); leadsMore.wait=null; drawLeads(); nmLoaded(); })
    .catch(()=>{ leadsMore.wait=null; leadsMore.fail=Date.now(); if(!leadsMore.said){ leadsMore.said=true; banner('The Native American sites could not load. Check your signal.',true,6000); } }); }
function drawLeads(){
  if(!map) return;
  if(!U.ui.leads){ if(leadGrp) map.removeLayer(leadGrp.grp); return; }
  if(!LEADS){ leadsLoad(); if(!LEADS) return; }
  if(!leadGrp){ leadGrp=viewDots(); map.on('moveend',()=>{ if(U.ui.leads&&LEADS) leadSync(); }); }
  leadsMore(); leadSync(); leadGrp.grp.addTo(map); }
function leadSync(){ const b=map.getBounds().pad(0.25), s=b.getSouth(), n=b.getNorth(), w=b.getWest(), e=b.getEast();
  viewSync(leadGrp,map.getZoom()<LEADZ?[]:leadRows().filter(p=>p[0]>=s&&p[0]<=n&&p[1]>=w&&p[1]<=e),p=>{
    const m=L.circleMarker([p[0],p[1]],{pane:'lines',renderer:lineCanvas,radius:5.5,color:p[4]?'#0d3b36':'#3a2f00',weight:1.3,fillColor:p[4]?'#3cc8b4':'#ffd500',fillOpacity:0.95,bubblingMouseEvents:false});
    m.on('click',e=>{ if(adding||pickingHome||asking){ onMapClick(e); return; } leadPopup(p); }); return m; }); }
/* ---------- two more lead layers, drawn only where the map is looking ----------
   data/vanished.json (tools/vanished.py): places the federal names file of 2021 marks "(historical)".
       p = [lat,lon,type,name,GNIS id,state]
   data/mines.json (tools/mines.py): past producers and prospects from the USGS Mineral Resources Data System.
       p = [lat,lon,type,name,MRDS id,commodity,'P' past producer|'S' prospect,last year worked or 0,state]
   Both are fetched only when switched on. There are thousands of points, so they are indexed on a grid and only the
   ones in view are drawn, from zoom XL[k].z. */
const XL={
  vanished:{file:'data/vanished/index.json',z:10,fill:'#ff8a3d',ring:'#5a2600',what:'vanished place',
    src:'From the U.S. Board on Geographic Names file of 2021, which marks it "historical": it no longer exists or no longer serves that purpose. Something may still stand. The position can be 100 m or more out.',
    seed:x=>'Lead from the federal place-names file (GNIS '+x[4]+'), which marks it historical. Not checked yet.'},
  mines:{file:'data/mines/index.json',z:9,fill:'#aeb7c2',ring:'#1f2a36',what:'old mine or quarry',
    src:'From the USGS Mineral Resources Data System, last updated in 2011. The position is often only good to a few hundred metres. Old workings can be flooded, fenced or on private land: do not enter shafts or adits.',
    seed:x=>'Lead from the USGS Mineral Resources Data System (record '+x[4]+'). Not checked yet.'} };
Object.keys(XL).forEach(k=>{ XL[k].k=k; XL[k].data=null; XL[k].idx=null; XL[k].got={}; XL[k].layer=null; XL[k].wait=null; });
const xlOn=k=>!!(U.ui.xl&&U.ui.xl[k]);
const xlShow=(k,x)=>k!=='vanished'||x[2]!==1||!!(U.ui.xl&&U.ui.xl.schools);     /* old school sites are two thirds of the file: off unless asked for */
/* ---------- stone walls found on LiDAR (tools/lidar_walls.py finds them, tools/walls.py builds the layer) ----------
   data/walls.json says which 0.05-degree cells hold walls and how many metres of wall each 0.005-degree box has.
   Zoom 9 to 13: the boxes are shaded, darker for more wall, which shows where the old farms were.
   Zoom 14 and in: the walls themselves, one file for each cell in view, fetched when first needed. */
let WALLS=null, wallsWait=null, wallBoxes=null; const wallCells=new Map();
function wallsLoad(){ if(WALLS||wallsWait) return;
  wallsWait=(AT?AT.fetch('data/walls.json'):fetch('data/walls.json'+VQ)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); }).then(j=>{ WALLS=j; drawWalls(); if(!$('#sheet').hidden) buildSheet(); })
    .catch(()=>{ wallsWait=null; if(U.ui.walls) banner('The stone walls could not load. Check your signal and switch them on again.',true,6000); }); }
function drawWalls(){ if(!map) return;
  if(!lineCanvas){ map.createPane('lines').style.zIndex=380; lineCanvas=L.canvas({pane:'lines',tolerance:7}); }
  const on=!!U.ui.walls; if(on&&!WALLS){ wallsLoad(); return; } if(!WALLS) return;
  if(!map._wlOn){ map._wlOn=true; map.on('moveend',drawWalls); }
  const z=map.getZoom(), fine=on&&z>=14, coarse=on&&z>=9&&z<14;
  if(coarse&&!wallBoxes){ wallBoxes=L.layerGroup(); WALLS.d.forEach(b=>{ const la=b[0]*0.005, lo=b[1]*0.005;
      L.rectangle([[la,lo],[la+0.005,lo+0.005]],{pane:'lines',renderer:lineCanvas,stroke:false,fillColor:'#c2410c',fillOpacity:Math.min(0.6,0.14+b[2]/2200),interactive:false,wallBox:true}).addTo(wallBoxes); }); }
  if(wallBoxes){ if(coarse&&!map.hasLayer(wallBoxes)) wallBoxes.addTo(map); else if(!coarse&&map.hasLayer(wallBoxes)) map.removeLayer(wallBoxes); }
  const want=new Set();
  if(fine){ const b=map.getBounds().pad(0.2); for(let i=Math.floor(b.getSouth()/0.05);i<=Math.floor(b.getNorth()/0.05);i++) for(let j=Math.floor(b.getWest()/0.05);j<=Math.floor(b.getEast()/0.05);j++){ const k=i+'_'+j; if(WALLS.c[k]) want.add(k); } }
  wallCells.forEach((c,k)=>{ if(c.layer&&!want.has(k)&&map.hasLayer(c.layer)) map.removeLayer(c.layer); });
  want.forEach(k=>{ let c=wallCells.get(k);
    if(!c){ c={layer:null}; wallCells.set(k,c); const p='data/walls/'+k+'.json';
      (AT?AT.fetch(p):fetch(p+VQ)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
        .then(j=>{ const o=j.o; c.layer=L.polyline(j.w.map(w=>[[(o[0]+w[0])/1e5,(o[1]+w[1])/1e5],[(o[0]+w[2])/1e5,(o[1]+w[3])/1e5]]),{pane:'lines',renderer:lineCanvas,color:'#ff7a1a',weight:2.2,opacity:0.95,interactive:false,wallCell:k}); drawWalls(); })
        .catch(()=>{ wallCells.delete(k); });
      return; }
    if(c.layer&&!map.hasLayer(c.layer)) c.layer.addTo(map); }); }
/* These two layers hold tens of thousands of points, so they come in pieces: a small index (the kinds of point, and for each
   state how many, a stamp of its file and the box it lies in), then one file per state, fetched the first time the map is
   zoomed in over that state or the reader stands in it (xlNeed). A state's file is named with its stamp, so a copy kept on
   the phone is never a stale one. X.idx sorts the points that have arrived into squares a twentieth of a degree across. */
function xlLoad(k,quiet){ const X=XL[k]; if(X.data||X.wait) return;
  X.wait=(AT?AT.fetch(X.file):fetch(X.file+VQ)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
    .then(j=>{ X.data=j; X.idx={}; X.got={}; if(Array.isArray(j.p)) xlAdd(X,j.p); drawXL(k); if(!$('#sheet').hidden&&sheetMode==='map') buildSheet(); nmLoaded(); })
    .catch(()=>{ X.wait=null; if(!quiet||xlOn(k)) banner('That layer could not load. Check your signal and switch it on again.',true,6000); }); }
function xlAdd(X,rows){ rows.forEach(x=>{ const g=Math.floor(x[0]*20)+','+Math.floor(x[1]*20); (X.idx[g]=X.idx[g]||[]).push(x); }); }
/* fetch every state whose box touches this one (south, west, north, east) and has not come yet; a failure is tried again after half a minute */
function xlNeed(k,S,W,N,E){ const X=XL[k], st=X.data&&X.data.s; if(!st) return;
  Object.keys(st).forEach(key=>{ const o=st[key], b=o&&o.b, g=X.got[key]; if(!b||!o.h||g===true||g==='wait'||(g&&Date.now()-g.t<30000)) return;
    if(b[0]>N||b[2]<S||b[1]>E||b[3]<W) return;
    X.got[key]='wait'; const p='data/'+k+'/'+key+'-'+o.h+'.json';
    (AT?AT.fetch(p):fetch(p+'?v='+o.h)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
      .then(j=>{ X.got[key]=true; xlAdd(X,j.p||[]); drawXL(k); nmLoaded(); })
      .catch(()=>{ X.got[key]={t:Date.now()}; if(xlOn(k)) banner('Part of that layer could not load here. Check your signal.',true,5000); }); }); }
function xlInView(k,b){ const X=XL[k], out=[]; if(!X.idx) return out;
  for(let i=Math.floor(b.getSouth()*20);i<=Math.floor(b.getNorth()*20);i++) for(let j=Math.floor(b.getWest()*20);j<=Math.floor(b.getEast()*20);j++) (X.idx[i+','+j]||[]).forEach(x=>{ if(xlShow(k,x)&&b.contains([x[0],x[1]])) out.push(x); });
  return out; }
function drawXL(k){ const X=XL[k]; if(!map) return;
  const off=()=>{ if(X.layer){ map.removeLayer(X.layer.grp); X.layer=null; } };
  if(!xlOn(k)){ off(); return; }
  if(!X.data){ off(); xlLoad(k); return; }
  if(!map._xlOn){ map._xlOn=true; map.on('moveend',()=>Object.keys(XL).forEach(drawXL)); }
  if(map.getZoom()<X.z){ off(); return; }
  { const b=map.getBounds().pad(0.1); xlNeed(k,b.getSouth(),b.getWest(),b.getNorth(),b.getEast()); }      /* the states in view, if they have not come yet */
  if(!lineCanvas){ map.createPane('lines').style.zIndex=380; lineCanvas=L.canvas({pane:'lines',tolerance:7}); }
  if(!X.layer){ X.layer=viewDots(); X.layer.grp.addTo(map); }                /* a dot already drawn stays; only what came into view is made */
  viewSync(X.layer,xlInView(k,map.getBounds().pad(0.1)).slice(0,1500),x=>{
    const m=L.circleMarker([x[0],x[1]],{pane:'lines',renderer:lineCanvas,radius:5,color:X.ring,weight:1.3,fillColor:X.fill,fillOpacity:0.95,bubblingMouseEvents:false});
    m.on('click',e=>{ if(adding||pickingHome||asking){ onMapClick(e); return; } xlPopup(k,x); }); return m; }); }
function xlLine(k,x){ const t=XL[k].data.t[x[2]];
  return k==='mines'?t+(x[5]?' · '+x[5].toLowerCase():'')+' · '+(x[6]==='S'?'prospect':'past producer')+(x[7]?', last worked '+x[7]:''):t; }
function xlPopup(k,x){ const X=XL[k], pt={lat:x[0],lon:x[1]}, name=x[3]||X.data.t[x[2]];
  const box=el('div',{class:'ctx'},el('b',{text:name}),el('span',{style:'color:#5b6660',text:xlLine(k,x)+' · unchecked lead'}),el('span',{style:'color:#5b6660',text:X.src}));
  if(k==='mines') box.append(ext('https://mrdata.usgs.gov/mrds/show-mrds.php?dep_id='+x[4],'USGS record','btn sm'));
  box.append(el('button',{class:'btn sm',type:'button',onclick:()=>{ map.closePopup(); openForm({lat:x[0],lon:x[1],name:name,story:X.seed(x)}); }},'+ Add to my places'));
  box.append(el('button',{class:'btn sm',type:'button',onclick:()=>whoPopup(pt)},'Whose land is it?'));
  scoutLinks(pt).slice(0,2).forEach(l=>box.append(ext(l[1],l[0],'btn sm')));
  L.popup({maxWidth:270}).setLatLng([x[0],x[1]]).setContent(box).openOn(map); }
function xlSet(k,v){ U.ui.xl=U.ui.xl||{}; U.ui.xl[k]=v; save(); if(k==='schools') drawXL('vanished'); else { drawXL(k); if(v&&map.getZoom()<XL[k].z) banner('Zoom in to see them: they show from about town level.',false,5000); } }
/* ---------- historic pockets: old town centres, and other places where markers and Register listings bunch together ----------
   data/pockets.json (tools/pockets.py) holds every state's pockets and is small:
     k = [lat,lon,radius m,markers,listed places,districts,contributing buildings,name,state,marker spots,type,score,era,settlement kind]
         type 'c' = old town centre, named after its settlement; 'p' = any other pocket. Rows come sorted: centres first, best score first.
     s = per state: counts, and h, a stamp of that state's detail file
   data/pock/<state>.json holds one state's single things and is fetched only when the map is zoomed in there:
     m = markers [lat,lon,HMdb number,title], r = listings [lat,lon,NRIS ref,name,kind,contributing buildings (-1 unknown),year],
     d = district outlines [ref,[[lat,lon]...]]
   A pocket is drawn as one disc; the single markers and listings appear only from zoom 15, and only those in view. */
let POCK=null, pockGrp=null, pockItems=null, pockLab=null, pockMid=null, pockWait=null, pockIdx={}, pockDet={}, pockList={mode:'rich',n:8};
const PKK={b:'building',d:'historic district',s:'site',t:'structure',o:'object'}, PKS={C:'city',t:'town',v:'village',h:'hamlet'};
const pockC=k=>k[10]==='c';
const pockColor=k=>{ const s=k[11]; return !pockC(k)?'#8d86ad':s>=40?'#3b1a9e':s>=25?'#5b3fd6':s>=14?'#7a62e8':'#9d8bf2'; };
function pockPx(k,z){ const real=k[2]/(156543.03392*Math.cos(rad(k[0]))/Math.pow(2,z)); return Math.max(real,pockC(k)?5+Math.min(8,k[11]/6):3.5+Math.min(4,k[11]/9)); }
/* Zoomed out, only the richest show, or a state full of old villages is one purple smear: each disc has a zoom it appears from. */
const POCKZ=8;      /* no disc wider than the 20-mile scale: out there the grouped pins already say where the places are */
const pockFrom=k=>{ const s=k[11]; return pockC(k)?(s>=30?0:s>=22?8:s>=14?9:s>=8?10:11):(s>=25?9:s>=15?10:11); };
/* The discs on the map are only those in or near the view, from the zoom each appears at (viewDots, above, says why: there
   are some four thousand). Plain pockets lie underneath and the richest town centres on top: the rows come best first, so
   they are gone through backwards, and the order is put right whenever a disc joins ones already drawn.
   Close in, a disc would tint the whole screen: its fill fades and the ring stays. */
function pockZoom(){ if(!U.ui.pockets||!pockGrp||!POCK) return; const z=map.getZoom(), f=z>=16?0.03:z>=14?0.12:0.3;
  const b=map.getBounds().pad(0.3), S=b.getSouth(), N=b.getNorth(), W=b.getWest(), E=b.getEast(), only=!U.ui.pockO, want=[];
  if(z>=POCKZ) pockNeed(S,W,N,E);
  for(let i=POCK.k.length-1;i>=0;i--){ const k=POCK.k[i], r=k[2]/70000;                      /* its radius in degrees, generously */
    if(z<POCKZ||k.thin||z<pockFrom(k)||k[0]+r<S||k[0]-r>N||k[1]+r<W||k[1]-r>E||(only&&!pockC(k))) continue; want.push(k); }
  const had=pockGrp.on.size, added=viewSync(pockGrp,want,k=>{ const tc=pockC(k), c=pockColor(k); k.px=k.f=null;
    const m=L.circleMarker([k[0],k[1]],{pane:'lines',renderer:lineCanvas,radius:pockPx(k,z),color:tc?c:'#6d6790',weight:tc?2:1.2,dashArray:tc?null:'3 4',opacity:0.95,fillColor:c,fillOpacity:tc?0.3:0.12,bubblingMouseEvents:false});
    m.on('click',e=>{ if(adding||pickingHome||asking){ onMapClick(e); return; }
      /* a big disc covers half the screen: only a tap near its middle (the dot) opens its box, so a tap on the park lake inside it does not */
      const px=pockPx(k,map.getZoom()); if(px>32&&e.latlng&&map.latLngToContainerPoint([k[0],k[1]]).distanceTo(map.latLngToContainerPoint(e.latlng))>Math.max(26,px*0.3)) return;
      pockPopup(k,L.latLng(k[0],k[1])); }); return m; });
  /* a dot at the middle of each big disc: what to tap */
  if(pockMid){ map.removeLayer(pockMid); pockMid=null; }
  { const g=L.layerGroup(); want.forEach(k=>{ if(pockPx(k,z)<=32) return; const d=L.circleMarker([k[0],k[1]],{pane:'lines',renderer:lineCanvas,radius:5,color:'#ffffff',weight:1.5,fillColor:pockColor(k),fillOpacity:0.99,bubblingMouseEvents:false});
      d.on('click',e=>{ if(adding||pickingHome||asking){ onMapClick(e); return; } pockPopup(k,L.latLng(k[0],k[1])); }); d.addTo(g); }); if(g.getLayers().length) pockMid=g.addTo(map); }
  if(added&&had) want.forEach(k=>pockGrp.mk.get(k).bringToFront());
  want.forEach(k=>{ const c=pockGrp.mk.get(k), px=Math.round(pockPx(k,z)*2)/2; if(k.px!==px){ k.px=px; c.setRadius(px); } const ff=pockC(k)?f:f*0.4; if(k.f!==ff){ k.f=ff; c.setStyle({fillOpacity:ff}); } }); }
function pockLoad(quiet){ if(POCK||pockWait) return;
  pockWait=(AT?AT.fetch('data/pock/index.json'):fetch('data/pock/index.json'+VQ)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
    .then(j=>{ POCK={s:j.s||{},k:[],got:{}}; drawPockets(); if(!$('#sheet').hidden&&sheetMode==='map') buildSheet(); nmLoaded(); })
    .catch(()=>{ pockWait=null; if(!quiet||U.ui.pockets) banner('Historic pockets could not load. Check your signal and turn them on again.',true,6000); }); }
/* The discs come one state at a time (tools/make.py): POCK.s lists each state with the box b its pockets lie in and the
   stamp kh of its file. pockNeed fetches the states a box touches that have not come yet; POCK.k holds what has come,
   town centres first and best score first, as the drawing and the labels expect. Nobody looking at Albany fetches Ohio. */
function pockNeed(S,W,N,E){ if(!POCK) return;
  Object.keys(POCK.s).forEach(key=>{ const o=POCK.s[key], b=o&&o.b, g=POCK.got[key]; if(!b||!o.kh||g===true||g==='wait'||(g&&Date.now()-g.t<30000)) return;
    if(b[0]>N||b[2]<S||b[1]>E||b[3]<W) return;
    POCK.got[key]='wait'; const p='data/pock/'+key+'-k-'+o.kh+'.json';
    (AT?AT.fetch(p):fetch(p+'?v='+o.kh)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
      .then(j=>{ POCK.got[key]=true; POCK.k=POCK.k.concat(j.k||[]).sort((x,y)=>(pockC(y)-pockC(x))||(y[11]-x[11])); pockThin(); pockZoom(); pockDetail(); if(!$('#sheet').hidden&&sheetMode==='map') buildSheet(); nmLoaded(); })
      .catch(()=>{ POCK.got[key]={t:Date.now()}; if(U.ui.pockets) banner('Some town centres could not load here. Check your signal.',true,5000); }); }); }
/* In and round a city the small centres crowd the strong one. A town centre scoring under 15 that has a stronger one within
   3 km is left off the map (k.thin); a weak one with nothing near it stays. The list in Map options and the Near tab keep all. */
function pockThin(){ const g={}, C=POCK.k.filter(pockC); C.forEach(k=>{ const c=Math.floor(k[0]*20)+','+Math.floor(k[1]*20); (g[c]=g[c]||[]).push(k); });
  C.forEach(k=>{ k.thin=false; if(k[11]>=15) return; const a=Math.floor(k[0]*20), b=Math.floor(k[1]*20);
    for(let i=a-1;i<=a+1&&!k.thin;i++) for(let j=b-2;j<=b+2&&!k.thin;j++) (g[i+','+j]||[]).forEach(o=>{ if(o!==k&&o[11]>k[11]&&hav(k[0],k[1],o[0],o[1])<1.864) k.thin=true; }); }); }
/* after "also show other pockets" is switched: draw the discs afresh */
function pockReset(){ if(pockGrp){ map.removeLayer(pockGrp.grp); pockGrp=null; } if(POCK) POCK.k.forEach(k=>{ k.f=null; k.px=null; }); drawPockets(); }
function drawPockets(){
  if(!map) return;
  if(!U.ui.pockets){ if(pockGrp) map.removeLayer(pockGrp.grp); [pockItems,pockLab,pockMid].forEach(g=>{ if(g) map.removeLayer(g); }); pockItems=pockLab=pockMid=null; return; }
  if(!POCK){ pockLoad(); return; }
  if(!lineCanvas){ map.createPane('lines').style.zIndex=380; lineCanvas=L.canvas({pane:'lines',tolerance:7}); }
  if(!pockGrp){ pockGrp=viewDots(); if(!map._pockOn){ map._pockOn=true; map.on('moveend',()=>{ pockZoom(); pockDetail(); }); } }
  pockGrp.grp.addTo(map); pockZoom(); pockDetail(); }
/* names on the best town centres in view, so a disc can be told without tapping it. Best score first; a name that
   would sit on top of one already placed is left out. */
function pockLabels(){
  if(pockLab){ map.removeLayer(pockLab); pockLab=null; }
  const z=map.getZoom(); if(!U.ui.pockets||!POCK||z<POCKZ) return;      /* from the zoom the discs start at (it was zoom 10): zoomed out the street map's own town names are too small to read, and a name is how the right town is found (the owner, November 22, 2026) */
  const b=map.getBounds(), cap=z>=13?22:z>=10?14:18, g=L.layerGroup(), put=[]; let n=0;
  for(const k of POCK.k){ if(!pockC(k)||n>=cap) break; if(k.thin||z<pockFrom(k)||!b.contains([k[0],k[1]])) continue;
    const pt=map.latLngToContainerPoint([k[0],k[1]]), r=Math.round(pockPx(k,z)+2), w=k[7].length*6.6+8, box=[pt.x-w/2,pt.y-r-15,pt.x+w/2,pt.y-r];
    if(put.some(q=>box[0]<q[2]&&box[2]>q[0]&&box[1]<q[3]&&box[3]>q[1])) continue; put.push(box); n++;
    L.marker([k[0],k[1]],{interactive:false,keyboard:false,icon:L.divIcon({className:'pocklab',iconSize:[0,0],html:el('span',{style:'transform:translate(-50%,calc(-100% - '+r+'px))',text:k[7]})})}).addTo(g); }
  pockLab=g.addTo(map); }
/* one state's markers, listings and district outlines: fetched the first time the map is zoomed in there */
function pockFetch(key){ const d=pockDet[key]; if(d&&(d==='wait'||d.m||Date.now()-d.t<30000)) return; pockDet[key]='wait';
  const p='data/pock/'+key+'.json', h=((POCK.s||{})[key]||{}).h;
  (AT?AT.fetch(p):fetch(p+(h?'?v='+h:VQ))).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); })
    .then(j=>{ pockDet[key]=j; const put=(a,t)=>(a||[]).forEach(x=>{ const g=Math.floor(x[0]*50)+','+Math.floor(x[1]*50); (pockIdx[g]=pockIdx[g]||[]).push([t,x]); });
      put(j.m,'m'); put(j.r,'r'); put((j.d||[]).map(d=>[d[1][0][0],d[1][0][1],d]),'d'); pockDetail(); })
    .catch(()=>{ pockDet[key]={t:Date.now()}; banner('The single markers and listings here could not load. Check your signal.',true,5000); }); }
/* the single markers and listings: only when zoomed in, only what is in view */
function pockDetail(){
  pockLabels();
  if(pockItems){ map.removeLayer(pockItems); pockItems=null; }
  if(!U.ui.pockets||!POCK||map.getZoom()<15||(!U.ui.pockM&&U.ui.pockR===false)) return;
  const c=map.getCenter(), need={}; POCK.k.forEach(k=>{ if(!need[k[8]]&&Math.abs(k[0]-c.lat)<0.25&&Math.abs(k[1]-c.lng)<0.35) need[k[8]]=1; }); Object.keys(need).forEach(pockFetch);
  const b=map.getBounds().pad(0.15), g=L.layerGroup(); let n=0;
  for(let i=Math.floor(b.getSouth()*50);i<=Math.floor(b.getNorth()*50);i++) for(let j=Math.floor(b.getWest()*50);j<=Math.floor(b.getEast()*50);j++) (pockIdx[i+','+j]||[]).forEach(q=>{ const x=q[1];
    if(q[0]==='d'||(q[0]==='m'?!U.ui.pockM:U.ui.pockR===false)) return;      /* district outlines are no longer drawn: a box round half a city told nobody anything */
    if(n>700||!b.contains([x[0],x[1]])) return; n++;
    const mk=q[0]==='m'?L.circleMarker([x[0],x[1]],{pane:'lines',renderer:lineCanvas,radius:4.5,color:'#ffffff',weight:1.5,fillColor:'#5b3fd6',fillOpacity:1,bubblingMouseEvents:false})
                       :L.circleMarker([x[0],x[1]],{pane:'lines',renderer:lineCanvas,radius:5.5,color:'#3b1a9e',weight:2,fillColor:'#ffffff',fillOpacity:1,bubblingMouseEvents:false});
    mk.on('click',e=>{ if(adding||pickingHome||asking){ onMapClick(e); return; } pockItemPopup(q[0],x); }); mk.addTo(g); });
  pockItems=g.addTo(map); }
function pockCounts(k){ const a=[]; if(k[3]) a.push(k[3]+' historical marker'+(k[3]>1?'s':'')+(k[9]&&k[9]*1.5<k[3]?' at '+k[9]+' spot'+(k[9]>1?'s':''):'')); if(k[4]) a.push(k[4]+' listed place'+(k[4]>1?'s':'')); if(k[5]) a.push(k[5]+' historic district'+(k[5]>1?'s':'')+(k[6]?' ('+k[6]+' buildings)':'')); return a.join(' · '); }
function pockPopup(k,latlng){
  const tc=pockC(k);
  /* a small box: the name, what it is and its score, the counts, one button (it used to fill a phone's screen) */
  const box=el('div',{class:'ctx'},el('b',{text:k[7]}),
    el('span',{style:'color:#5b6660',text:(tc?'Old town centre'+(PKS[k[13]]?' ('+PKS[k[13]]+')':''):'Pocket of markers and listings')+' · score '+Math.round(k[11])}),
    el('span',{style:'color:#5b6660',text:pockCounts(k)}),
    el('button',{class:'btn sm',type:'button',onclick:()=>{ map.closePopup(); map.setView([k[0],k[1]],Math.max(map.getZoom(),16)); }},'Zoom in'));
  L.popup({maxWidth:250}).setLatLng(latlng||[k[0],k[1]]).setContent(box).openOn(map); }
function pockItemPopup(t,x){
  const pt={lat:x[0],lon:x[1]}, name=x[3]||'Unnamed';
  const box=el('div',{class:'ctx'},el('b',{text:name}));
  if(t==='m'){ box.append(el('span',{style:'color:#5b6660',text:'Historical marker · HMdb.org'}), ext('https://www.hmdb.org/m.asp?m='+x[2],'Read the marker on HMdb.org','btn sm')); }
  else { box.append(el('span',{style:'color:#5b6660',text:'National Register of Historic Places: '+(PKK[x[4]]||'listing')+(x[6]?', listed '+x[6]:'')+(x[5]>1?', '+x[5]+' contributing buildings':'')+'. Position approximate; it may be gone.'}), ext('https://npgallery.nps.gov/AssetDetail/NRIS/'+x[2],'National Park Service record','btn sm')); }
  box.append(el('button',{class:'btn sm',type:'button',onclick:()=>{ map.closePopup(); openForm({lat:x[0],lon:x[1],name:name,story:(t==='m'?'From a historical marker listed on HMdb.org (marker '+x[2]+').':'From a National Register listing (reference '+x[2]+').')+' Not checked yet.'}); }},'+ Add to my places'));
  box.append(el('button',{class:'btn sm',type:'button',onclick:()=>whoPopup(pt)},'Whose land is it?'));
  L.popup({maxWidth:270}).setLatLng([x[0],x[1]]).setContent(box).openOn(map); }
/* for the map options sheet: old town centres within reach of the start place, richest or nearest first, or the other pockets.
   "Nearest" leaves out the thinnest centres when there are plenty, so the list is not all crossroads with one plaque. */
function pockNear(mode){ if(!POCK) return []; let H=homeObj(); if(!homePicked()&&map){ const c=map.getCenter(); H={lat:c.lat,lon:c.lng}; }
  pockNeed(H.lat-0.6,H.lon-0.85,H.lat+0.6,H.lon+0.85);      /* the states within 40 miles; the sheet is built again when one comes */
  let a=POCK.k.filter(k=>(mode==='other')!==pockC(k)).map(k=>({k:k,mi:hav(H.lat,H.lon,k[0],k[1])})).filter(o=>o.mi<=40);
  if(mode==='near'){ const solid=a.filter(o=>o.k[11]>=10); if(solid.length>=8) a=solid; return a.sort((x,y)=>x.mi-y.mi); }
  return a.sort((x,y)=>y.k[11]-x.k[11]); }
function pockLine(o){ const k=o.k, a=[Math.round(o.mi)+' mi'], reg=k[4]+k[6]; if(reg) a.push(reg+' on the Register'); else if(k[5]) a.push('historic district'); if(k[9]) a.push(k[9]+' plaque spot'+(k[9]>1?'s':'')); if(k[12]) a.push(k[12]); return a.join(' · '); }
function leadPopup(p){
  const pt={lat:p[0],lon:p[1]}, kind=LEADS.t[p[2]];
  const box=el('div',{class:'ctx'},el('b',{text:p[3]||kind}),el('span',{style:'color:#5b6660',text:(p[3]?kind+' · ':'')+'unchecked lead from OpenStreetMap'}));
  if(p[4]) box.append(el('span',{style:'color:#5b6660',text:'From the category you switched on in Settings: Native American sites and reservation land. Many such places are sacred, protected by law or closed. Go only where whoever looks after it invites visitors, and leave everything as it lies.'}));
  box.append(el('button',{class:'btn sm',type:'button',onclick:()=>{ map.closePopup(); openForm({lat:p[0],lon:p[1],name:p[3]||'',story:'Lead from OpenStreetMap ('+kind.toLowerCase()+'). Not checked yet.'}); }},'+ Add to my places'));
  box.append(el('button',{class:'btn sm',type:'button',onclick:()=>whoPopup(pt)},'Whose land is it?'));
  scoutLinks(pt).slice(0,2).forEach(l=>box.append(ext(l[1],l[0],'btn sm')));
  L.popup({maxWidth:260}).setLatLng([p[0],p[1]]).setContent(box).openOn(map); }
const ptq=(u,p,fields)=>fetch(u+'?geometry='+p.lon.toFixed(6)+','+p.lat.toFixed(6)+'&geometryType=esriGeometryPoint&inSR=4326&spatialRel=esriSpatialRelIntersects&outFields='+fields+'&returnGeometry=false&f=json').then(r=>r.json());
async function lookup(p,box){
  box.textContent=''; box.append(el('p',{class:'who-wait',text:'Looking up land records…'}));
  const reg=regionOf(p.lat,p.lon); let failed=0;
  const res=await Promise.all([
    ptq(PADU,p,'Unit_Nm,MngNm_Desc,Pub_Access,DesTp_Desc').catch(()=>{ failed++; return null; }),
    reg==='ny'?ptq(PARU,p,'COUNTY_NAME,MUNI_NAME,PARCEL_ADDR,PRINT_KEY,PROP_CLASS,ACRES,PRIMARY_OWNER,NYS_NAME').catch(()=>{ failed++; return null; }):
    reg==='ma'?ptq(MAPU,p,'OWNER1,SITE_ADDR,CITY,USE_CODE,USE_DESC,LOT_SIZE,LOT_UNITS,PROP_ID,FY').catch(()=>{ failed++; return null; }):Promise.resolve(null)]);
  const pad=res[0], par=res[1]; box.textContent='';
  if(failed&&!pad&&!par){ box.append(el('p',{class:'who-wait',text:navigator.onLine===false?'No signal, so the records could not be reached.':'The records service could not be reached from here. The lookup works when the Atlas is opened as a file or from your own web address.'})); return; }
  if(pad&&pad.features&&pad.features.length){
    pad.features.map(f=>f.attributes).sort((a,b)=>(PADRANK[a.Pub_Access]||0)-(PADRANK[b.Pub_Access]||0)).slice(0,2).forEach(a=>{ const c=PADC[a.Pub_Access]||PADC.UK;
      box.append(el('div',{class:'who-row'},el('span',{class:'sw',style:'--c:'+c[1]}),el('div',null,el('b',{text:a.Unit_Nm||'Protected land'}),el('small',{text:[a.MngNm_Desc,a.DesTp_Desc].filter(Boolean).join(' · ')}),el('small',{text:c[0]})))); });
  } else if(pad&&pad.features) box.append(el('p',{class:'who-none',text:'Not on mapped public or protected land. Treat it as private until you know otherwise.'}));
  if(reg==='ma'&&par&&par.features&&par.features.length){ const a=par.features[0].attributes, uc=String(a.USE_CODE||''), more=par.features.length-1;
    const use=a.USE_DESC||MAUSE[parseInt(uc.charAt(0),10)]||'';
    box.append(el('dl',{class:'kv who-kv'},
      el('dt',{text:'Owner'}),el('dd',{text:(a.OWNER1||'Not given')+(more>0?' (and '+more+' more record'+(more>1?'s':'')+' on this lot)':'')}),
      el('dt',{text:'Parcel'}),el('dd',{text:[a.SITE_ADDR,a.CITY].filter(Boolean).join(', ')||'No address'}),
      use?el('dt',{text:'Use'}):null,use?el('dd',{text:use+(uc?' ('+uc+')':'')}):null,
      a.LOT_SIZE?el('dt',{text:'Size'}):null,a.LOT_SIZE?el('dd',{text:(+a.LOT_SIZE).toLocaleString([],{hour12:H12()})+(a.LOT_UNITS==='S'?' sq ft':' acres')}):null,
      a.PROP_ID?el('dt',{text:'Parcel ID'}):null,a.PROP_ID?el('dd',{class:'mono',text:a.PROP_ID}):null));
    box.append(ext('https://www.google.com/search?q='+encodeURIComponent((a.CITY||'')+' MA assessor property record '+(a.SITE_ADDR||a.PROP_ID||'')),'Find the assessor record','btn sm'));
    box.append(el('small',{class:'snote',text:'From the MassGIS parcel file'+(a.FY?', fiscal year '+a.FY:'')+', which can lag a sale. The town assessor has the mailing address for a permission letter.'}));
  } else if(reg==='ma'&&par&&par.features){ box.append(el('p',{class:'who-none',text:'No parcel record at this spot. It may be a road, water, or a gap in the state file; ask the town assessor.'}));
  } else if(par&&par.features&&par.features.length){ const a=par.features[0].attributes, pc=parseInt(a.PROP_CLASS,10)||0;
    const use=PCX[pc]||PCLASS[Math.floor(pc/100)]||'';
    box.append(el('dl',{class:'kv who-kv'},
      el('dt',{text:'Owner'}),el('dd',{text:a.NYS_NAME||a.PRIMARY_OWNER||'Not given'}),
      el('dt',{text:'Parcel'}),el('dd',{text:[a.PARCEL_ADDR,a.MUNI_NAME].filter(Boolean).join(', ')||'No address'}),
      use?el('dt',{text:'Use'}):null,use?el('dd',{text:use+(a.PROP_CLASS?' ('+a.PROP_CLASS+')':'')}):null,
      a.ACRES?el('dt',{text:'Size'}):null,a.ACRES?el('dd',{text:(+a.ACRES).toFixed(a.ACRES<10?1:0)+' acres'}):null,
      a.PRINT_KEY?el('dt',{text:'Tax ID'}):null,a.PRINT_KEY?el('dd',{class:'mono',text:a.PRINT_KEY}):null));
    box.append(ext('https://www.google.com/search?q='+encodeURIComponent((a.COUNTY_NAME||'')+' County NY real property parcel search '+(a.PRINT_KEY||'')),'Find the county record','btn sm'));
    box.append(el('small',{class:'snote',text:'From the state parcel file, which can lag a sale. The county record has the mailing address for a permission letter.'}));
  } else if(par&&par.features){
    let cn=''; try{ const c=await ptq(CNTU,p,'NAME'); cn=c.features&&c.features[0]?c.features[0].attributes.NAME:''; }catch(e){}
    box.append(el('p',{class:'who-none',text:(cn?cn+' County does':'This county does')+' not share parcel owners in the state file. Use the county\'s own parcel viewer or the town assessor.'}));
    if(cn) box.append(ext('https://www.google.com/search?q='+encodeURIComponent(cn+' County NY parcel viewer real property'),'Find '+cn+' County\'s parcel viewer','btn sm'));
  } else if(reg!=='ny'&&reg!=='ma') box.append(el('p',{class:'who-none',text:'Owner lookup covers New York and Massachusetts. For '+STATE[reg]+', ask the town assessor or use the state parcel viewer.'}));
  else if(failed) box.append(el('p',{class:'who-none',text:'The parcel service did not answer. Try again in a moment.'}));
}
function whoPopup(p){ const box=el('div',{class:'ctx who'}); const pop=L.popup({maxWidth:280,minWidth:220}).setLatLng([p.lat,p.lon]).setContent(box).openOn(map);
  lookup(p,box).then(()=>{ try{ pop.update(); }catch(e){} }); }
/* permission letter, after the sample in the field manual */
function letterText(s){ const me=U.me||{}, f=(k,d)=>(me[k]&&me[k].trim())||d;
  return 'Dear [owner\'s name],\n\nMy name is '+f('name','[your name]')+'. I produce '+f('chan','[channel name]')+', a history-focused YouTube channel ('+f('link','[channel link]')+') documenting lost buildings and old industries. I am researching '+s.name+(s.town?' in '+s.town:'')+', which I understand you own. I would like permission for a one-time daytime visit of about two hours with one partner to photograph and film what remains.\n\n'+
    'We will: not disclose the address or how to reach it; not move, take or alter anything; stay out of any areas you specify; carry signed proof of permission; and sign a release holding you harmless. I am happy to share all photos for your use, credit you or keep you anonymous, and let you review the video before release.\n\n'+
    'I can be reached at '+f('contact','[phone or email]')+'. Thank you for considering it.\n\n'+f('name','[your name]'); }
function letterBox(s){
  if(!U.me) U.me={};
  const out=el('textarea',{id:'letter-out',style:'min-height:230px;margin-top:8px','aria-label':'Permission request'}); out.value=letterText(s);
  const inp=(k,label,ph)=>{ const i=el('input',{type:'text',placeholder:ph}); i.value=U.me[k]||''; i.addEventListener('input',()=>{ U.me[k]=i.value; save(); out.value=letterText(s); }); return el('label',{class:'field',style:'margin-top:6px'},el('span',{text:label}),i); };
  const cp=el('button',{class:'btn sm',type:'button'},'Copy letter'); cp.addEventListener('click',()=>copy(out.value,cp));
  return el('details',{class:'letter'},el('summary',{text:'Write a permission request'}),
    el('p',{class:'snote',text:'Your details are saved in this browser and reused on every place. Edit the letter freely before copying.'}),
    inp('name','Your name','Name'),inp('chan','Channel name','Channel'),inp('link','Channel link','https://youtube.com/@…'),inp('contact','Phone or email','How the owner can reach you'),out,
    el('div',{class:'row',style:'margin-top:8px'},cp,el('button',{class:'btn sm',type:'button',onclick:()=>{ U.status[s.id]='asked'; save(); syncMarkers(); const m=document.getElementById('my-status'); if(m) m.value='asked'; banner('Marked as "Asked the owner".',false,3000); }},'Mark as asked')),
    el('p',{class:'snote',text:'Rural owners often do not use email: post it, then follow up once by mail and once by phone. Carry the signed reply and the owner\'s number on site. From your field manual; not legal advice.'})); }

/* where am I: fixes are filtered so the dot glides instead of jumping, and it stays put (grey) when tracking is off */
let geo={id:null,dot:null,ll:null,first:true,f:null,anim:0,shown:null,live:false}, dragging=false;
const saveNow=()=>{ try{ localStorage.setItem(LS,JSON.stringify(U)); }catch(e){ storeOK=false; } };
let lastSlow=0; const saveSlow=()=>{ if(Date.now()-lastSlow>8000){ lastSlow=Date.now(); saveNow(); } };
function dotIcon(live){ return L.divIcon({className:'gpsdot'+(live?'':' stale'),html:'',iconSize:[18,18],iconAnchor:[9,9]}); }
function placeDot(p,live){ if(!map) return;
  if(!geo.dot){ geo.dot=L.marker(p,{icon:dotIcon(live),interactive:false,keyboard:false,zIndexOffset:900}).addTo(map); geo.shown=p.slice(); geo.live=live; return; }
  if(geo.live!==live){ geo.dot.setIcon(dotIcon(live)); geo.live=live; }
  cancelAnimationFrame(geo.anim); const from=geo.shown||p, t0=performance.now();
  if(document.hidden||hav(from[0],from[1],p[0],p[1])>0.25){ geo.shown=p.slice(); geo.dot.setLatLng(p); return; }
  const step=now=>{ const k=Math.min(1,(now-t0)/700), e=k*(2-k), q=[from[0]+(p[0]-from[0])*e,from[1]+(p[1]-from[1])*e]; geo.shown=q; geo.dot.setLatLng(q); if(k<1) geo.anim=requestAnimationFrame(step); };
  geo.anim=requestAnimationFrame(step); }
/* one-number Kalman filter: trusts a fix by its stated accuracy, and loosens up when you are really moving */
function gpsFilter(c,t){
  const acc=Math.max(3,c.accuracy||50), f=geo.f;
  if(!f){ geo.f={lat:c.latitude,lon:c.longitude,v:acc*acc,t:t,bad:0}; return [c.latitude,c.longitude]; }
  const dts=Math.max(0,Math.min(60,(t-f.t)/1000));
  if(acc>80&&f.bad<4&&dts<20){ f.bad++; return null; }
  f.bad=0;
  const innov=hav(f.lat,f.lon,c.latitude,c.longitude)*1609.34;
  let q=(c.speed!=null&&c.speed>=0)?c.speed:0; if(innov>2.5*acc) q=Math.max(q,innov/Math.max(1,dts)); q=Math.max(1.5,Math.min(45,q));
  f.v+=dts*q*q; f.t=t;
  const k=f.v/(f.v+acc*acc);
  f.lat+=k*(c.latitude-f.lat); f.lon+=k*(c.longitude-f.lon); f.v=(1-k)*f.v;
  return [f.lat,f.lon]; }
function locate(){
  const mark=on=>{ const b=$('#lb-loc'); if(b) b.setAttribute('aria-pressed',String(on)); if(!on) geo.acc=null; setTimeout(()=>nmDraw(true),0); };
  if(geo.id!==null){
    if(rec){ if(geo.ll){ geo.fol=true; geo.auto=true; map.setView(geo.ll,Math.max(map.getZoom(),16)); } banner('Location stays on while a field log is recording.',false,4000); return; }
    /* the map had let go of the dot (you moved it away): this tap takes hold again. A tap while it is holding switches location off. */
    if(geo.fol===false&&geo.ll){ geo.fol=true; geo.auto=true; map.panTo(geo.ll,{animate:true,duration:0.5}); banner('Back on your dot, and following it. Tap Me once more to switch location off.',false,5000); return; }
    navigator.geolocation.clearWatch(geo.id); geo.id=null; geo.f=null; geo.ll=null; mark(false); nearMoved();
    if(U.last){ placeDot(U.last.ll,false); saveNow(); banner('Location off. The grey dot marks where you last were.',false,4000); }
    return; }
  const fail=msg=>{ if(geo.id!==null){ try{ navigator.geolocation.clearWatch(geo.id); }catch(e){} } geo.id=null; geo.f=null; geo.ll=null; mark(false); nearMoved(); if(geo.dot&&U.last) placeDot(U.last.ll,false); banner(msg,true,12000); if(rec&&!NATIVE) stopLog(); };
  if(!navigator.geolocation){ fail('This browser has no location service.'); return; }
  geo.first=true; geo.f=null; mark(true); banner('Finding you…',false,6000);
  if(!map._folOn){ map._folOn=true; map.on('moveend',()=>{ if(geo.id!==null&&geo.ll&&geo.fol&&!geo.auto&&!map.getBounds().pad(-0.12).contains(geo.ll)) geo.fol=false; geo.auto=false; }); }
  try{ geo.id=navigator.geolocation.watchPosition(g=>{ const c=g.coords, t=g.timestamp||Date.now(), p=gpsFilter(c,t); if(!p) return;
      const was=geo.ll; geo.ll=p; U.last={ll:[+p[0].toFixed(6),+p[1].toFixed(6)],t:Date.now()}; saveSlow(); placeDot(p,true); nearMoved(); recPoint(p,c.accuracy||50,t); geo.acc=c.accuracy||50; nmFix(p,geo.acc);
      /* follow: while the map has hold of the dot (geo.fol) and the dot walks off the screen, bring the map along. The map
         lets go the moment you move it so that the dot is at the edge or off it, by a drag or by tapping a place, and stays
         let go until you tap Me: before November 20, 2026 the next fix dragged the map back while you were looking elsewhere. */
      if(pref('follow')&&geo.fol&&!geo.first&&was&&!dragging){ if(!map.getBounds().pad(-0.12).contains(p)){ geo.auto=true; map.panTo(p,{animate:true,duration:0.6}); } }
      if(geo.first){ geo.first=false; geo.fol=true; geo.auto=true; nearHome(p,true); banner('You are the blue dot, good to about '+accFmt(c.accuracy)+'. Tap Me again to stop.',false,6000); map.setView(p,geo.wide?10:Math.max(map.getZoom(),16)); geo.wide=false; }
    },e=>{ if(e&&e.code===1){ fail(LOCAL||HOSTED?'Location was refused. Allow it for this page in your browser settings, then tap again.':'This online copy is not allowed to use your location. It works when the Atlas is opened as a file or from your own web address.'); return; }
      if(geo.f) return;   /* a passing timeout after we already had a fix: keep listening */
      fail('Could not get a GPS fix. Step into the open and try again.'); },
    {enableHighAccuracy:true,maximumAge:2000,timeout:25000}); }catch(e){ fail('Location is not available here.'); }
}

/* ---------- near me ----------
   The Near tab: everything within a few miles of where you stand, nearest first, each with an arrow and a distance,
   and an alert (a buzz on a phone) when you walk close to one. It reads the places, the OpenStreetMap leads, the
   vanished places, the old mines and quarries, and the old town centres (listed, never buzzed).
   Settings live in U.ui.nm: r = list radius in miles, al = alert distance in metres (0 = off), k = which kinds are in.
   A target is {id,k,la,lo,n,t,o}: id is stable ('p:'+place id, 'l:'+position, 'v:'+GNIS id, 'm:'+USGS id, 'c:'+position).
   In the Android app the page cannot run with the screen off, so while a field log records the list of targets is handed
   to the recorder (FieldLog.targets -> TrackService), which does the buzzing itself. */
const NMK={p:['Places','#d6338a'],l:['Leads','#c9a700'],v:['Vanished','#ff8a3d'],m:['Mines','#8c97a3'],c:['Towns','#6d5bd0']};
const NMR=[[1,'1 mi','1.5 km'],[3,'3 mi','5 km'],[5,'5 mi','8 km'],[10,'10 mi','16 km']], NMA=[[0,'Off','Off'],[50,'160 ft','50 m'],[100,'330 ft','100 m'],[200,'660 ft','200 m']];
const nmLab=(T,v)=>{ const c=T.find(c=>c[0]===v); return c?(KM()?c[2]:c[1]):(T===NMA?v+' m':v+' mi'); };
const NM={org:'me',ver:0,cand:null,in:new Set(),goal:null,hd:null,drawn:0,dt:0,touch:0,push:null,line:null,ring:null,more:false,cmp:false};
function nmSet(){ const o=U.ui.nm||{}; return {r:+o.r||3,al:o.al!=null?+o.al:100,k:Object.assign({p:1,l:1,v:1,m:1,c:1},o.k||{})}; }
function nmSave(ch){ const S=nmSet(); Object.assign(S,ch); U.ui.nm=S; save(); NM.ver++; NM.cand=null; NM.more=false; nmEnsure(true); nmPush(true); nmDraw(true); }
const brg=(a,b,c,d)=>{ const y=Math.sin(rad(d-b))*Math.cos(rad(c)), x=Math.cos(rad(a))*Math.sin(rad(c))-Math.sin(rad(a))*Math.cos(rad(c))*Math.cos(rad(d-b)); return (Math.atan2(y,x)*180/Math.PI+360)%360; };
const dirTxt=b=>['N','NE','E','SE','S','SW','W','NW'][Math.round(b/45)%8];
/* how good a fix is, in the reader's own units (it said metres to a reader who had chosen miles and feet) */
const accFmt=m=>KM()?Math.round(m)+' m':Math.max(5,Math.round(m*3.28084/5)*5)+' ft';
const nmDist=mi=>{ if(KM()){ const m=mi*1609.344; return m<950?Math.max(10,Math.round(m/10)*10)+' m':(m/1000).toFixed(m<20000?1:0)+' km'; } const f=mi*5280; return f<1000?Math.max(10,Math.round(f/10)*10)+' ft':mi.toFixed(mi<1?2:mi<10?1:0)+' mi'; };
/* fetch whichever lead files the chosen kinds need; each tells nmLoaded() when it arrives */
function leadsLoad(quiet){ if(LEADS) return; const n=document.getElementById('d-leads');
  if(n){ try{ LEADS=JSON.parse(n.textContent); }catch(e){ LEADS={t:[],p:[]}; } leadsMore(); return; }
  if(!leadsLoad.wait) leadsLoad.wait=(AT?AT.fetch('data/leads.json'):fetch('data/leads.json'+VQ)).then(r=>r.json()).then(j=>{ LEADS=j; leadsMore(); drawLeads(); nmLoaded(); }).catch(()=>{ leadsLoad.wait=null; if(!quiet||U.ui.leads) banner('Leads could not load. Check your signal and tap Leads again.',true,6000); }); }
function nmEnsure(force){ const t=Date.now(); if(!force&&t-(NM.ens||0)<60000) return; NM.ens=t; const S=nmSet(); if(S.k.l) leadsLoad(true); if(S.k.v) xlLoad('vanished',true); if(S.k.m) xlLoad('mines',true); if(S.k.c) pockLoad(true); }
function nmLoaded(){ NM.ver++; NM.cand=null; clearTimeout(NM.lt); NM.lt=setTimeout(()=>nmPush(false),1200); nmDraw(true); }
/* every target of the chosen kinds within rmi miles of c */
function nmCollect(c,rmi){ const S=nmSet(), out=[], add=(id,k,la,lo,n,t,o)=>{ if(hav(c[0],c[1],la,lo)<=rmi) out.push({id:id,k:k,la:la,lo:lo,n:n,t:t,o:o}); };
  if(S.k.p) sites().forEach(s=>{ if(pref('hideGone')&&nothingToSee(s)) return; const q=pos(s), my=U.status[s.id]; add('p:'+s.id,'p',q.lat,q.lon,s.name,[s.cat==='lidar'?'LiDAR find, not verified':STS[s.st],s.town,my?MY[my]:''].filter(Boolean).join(' · '),s); });
  if(S.k.l&&LEADS) leadRows().forEach(p=>add('l:'+p[0]+','+p[1],'l',p[0],p[1],p[3]||LEADS.t[p[2]],(p[3]?LEADS.t[p[2]]+' · ':'')+'unchecked lead',p));
  [['v','vanished'],['m','mines']].forEach(q=>{ const X=XL[q[1]]; if(!S.k[q[0]]||!X.idx) return; const dla=rmi/69+0.002, dlo=rmi/(69*Math.cos(rad(c[0])))+0.002;
    xlNeed(q[1],c[0]-dla,c[1]-dlo,c[0]+dla,c[1]+dlo);      /* the state the reader stands in, and a neighbour within reach; when it comes, nmLoaded() counts again */
    for(let i=Math.floor((c[0]-dla)*20);i<=Math.floor((c[0]+dla)*20);i++) for(let j=Math.floor((c[1]-dlo)*20);j<=Math.floor((c[1]+dlo)*20);j++) (X.idx[i+','+j]||[]).forEach(x=>{ if(xlShow(q[1],x)) add(q[0]+':'+x[4],q[0],x[0],x[1],x[3]||X.data.t[x[2]],xlLine(q[1],x)+' · unchecked lead',x); }); });
  if(S.k.c&&POCK){ const dla=rmi/69+0.02, dlo=rmi/(69*Math.cos(rad(c[0])))+0.02; pockNeed(c[0]-dla,c[1]-dlo,c[0]+dla,c[1]+dlo); }
  if(S.k.c&&POCK) POCK.k.forEach(k=>{ if(pockC(k)) add('c:'+k[0]+','+k[1],'c',k[0],k[1],k[7],'Old town centre'+(k[12]?' · '+k[12]:''),k); });
  return out; }
/* the candidates round p, kept until you have moved a quarter of a mile or something changed */
function nmCands(p){ const S=nmSet(), c=NM.cand; if(c&&c.v===NM.ver&&c.r===S.r&&hav(p[0],p[1],c.c[0],c.c[1])<0.25) return c.a;
  NM.cand={v:NM.ver,r:S.r,c:p.slice(),a:nmCollect(p,S.r+0.3)}; return NM.cand.a; }
/* where the list is measured from: you, the place you last were, or the middle of the map */
function nmOrigin(){ if(NM.org==='map'&&map){ const c=map.getCenter(); return {p:[c.lat,c.lng],how:'map'}; }
  if(geo.ll) return {p:geo.ll,how:'live'}; if(U.last&&U.last.ll) return {p:U.last.ll,how:'last'}; return null; }
function nmOpen(t){ if(!map) return; const z=Math.max(map.getZoom(),15);
  if(t.k==='p'){ select(t.o,true); return; }
  map.setView([t.la,t.lo],z); if(t.k==='l') leadPopup(t.o); else if(t.k==='c') pockPopup(t.o,L.latLng(t.la,t.lo)); else xlPopup(t.k==='v'?'vanished':'mines',t.o); }
/* "point me there": a big arrow and distance for one target, and a dashed line to it on the map */
function nmGoal(t,fit){ NM.goal=t||null; nmGoalDraw();
  if(t&&fit&&map){ const o=nmOrigin(); if(o&&hav(o.p[0],o.p[1],t.la,t.lo)<60) map.fitBounds(L.latLngBounds([o.p,[t.la,t.lo]]).pad(0.25),{maxZoom:17}); else map.setView([t.la,t.lo],Math.max(map.getZoom(),15)); }
  nmDraw(true); }
function nmGoalDraw(){ if(!map) return; const t=NM.goal, o=t&&nmOrigin();
  const drop=k=>{ if(NM[k]){ map.removeLayer(NM[k]); NM[k]=null; } };
  if(!t){ ['line','lineBg','ring'].forEach(drop); return; }
  /* each is drawn twice, white underneath, as the field-log track is: one colour alone is lost on some aerial or other */
  /* the ring is a marker like the pins, not a shape in the drawing layer: a shape there is stretched with the map while two
     fingers zoom, so from far out the 13-pixel ring grew into a huge blue circle that slid about the screen (the owner, November 21, 2026) */
  if(!NM.ring) NM.ring=L.marker([t.la,t.lo],{interactive:false,keyboard:false,zIndexOffset:-50,icon:L.divIcon({className:'nmring',html:'',iconSize:[26,26],iconAnchor:[13,13]})}).addTo(map);
  else NM.ring.setLatLng([t.la,t.lo]);
  if(NM.ring._icon) NM.ring._icon.style.setProperty('--trk',pref('trk'));
  if(o&&o.how!=='map'){ const ll=[o.p,[t.la,t.lo]];
    if(!NM.line){ NM.lineBg=L.polyline(ll,{color:'#fff',opacity:0.7,weight:5.5,interactive:false}).addTo(map); NM.line=L.polyline(ll,{color:pref('trk'),weight:2.5,dashArray:'7 7',interactive:false}).addTo(map); }
    else { NM.lineBg.setLatLngs(ll); NM.line.setLatLngs(ll); } }
  else { drop('line'); drop('lineBg'); } }
const nmArrow=(b,big)=>{ const s=el('span',{class:'nmarrow'+(big?' big':''),'data-b':String(Math.round(b)),'aria-hidden':'true'}); s.innerHTML='<svg viewBox="0 0 24 24" width="'+(big?54:22)+'" height="'+(big?54:22)+'"><path d="M12 2.5 18.5 20 12 16.2 5.5 20z" fill="currentColor"/></svg>'; nmRot(s); return s; };
const nmTurn=b=>Math.round(NM.hd==null?b:(b-NM.hd+360)%360);
/* Turn one arrow to where it should point. The angle is kept running on (361, 362 ... not 1, 2) and each change goes the short way round:
   a jump from 3 to 359 degrees would otherwise be animated as a spin through nearly a whole turn. */
function nmRot(n){ const t=nmTurn(+n.getAttribute('data-b')), was=n.hasAttribute('data-r')?+n.getAttribute('data-r'):null; let r=t;
  if(was!=null&&isFinite(was)){ let d=(t-was)%360; if(d>180) d-=360; if(d<-180) d+=360; r=was+d; }
  n.setAttribute('data-r',String(r)); n.style.transform='rotate('+r+'deg)'; }
function nmSpin(){ document.querySelectorAll('#v-near .nmarrow').forEach(nmRot); }
/* the phone's compass, while the Near tab is showing: arrows then point from the way the phone is held */
function nmHeading(e){ let h=null;
  if(typeof e.webkitCompassHeading==='number') h=e.webkitCompassHeading;
  else if(e.absolute&&e.alpha!=null){ const x=rad(e.beta||0), y=rad(e.gamma||0), z=rad(e.alpha);
    /* east and north parts of two arrows fixed to the phone: out of its top edge (right when it lies flattish), and out of its back (right when it is held upright) */
    const te=-Math.sin(z)*Math.cos(x), tn=Math.cos(z)*Math.cos(x), be=-Math.cos(z)*Math.sin(y)-Math.sin(z)*Math.sin(x)*Math.cos(y), bn=-Math.sin(z)*Math.sin(y)+Math.cos(z)*Math.sin(x)*Math.cos(y);
    const top=te*te+tn*tn>=be*be+bn*bn; h=Math.atan2(top?te:be,top?tn:bn)*180/Math.PI; if(!isFinite(h)) return; }
  if(h==null) return; h=(h+((screen.orientation&&screen.orientation.angle)||0)+360)%360;
  const was=NM.hd; if(was!=null){ let d=h-was; if(d>180) d-=360; if(d<-180) d+=360; if(Math.abs(d)<2) return; h=(was+d*0.5+360)%360; }
  NM.hd=h; if(was==null) nmDraw(true); else if(!nmHeading.raf) nmHeading.raf=requestAnimationFrame(()=>{ nmHeading.raf=0; nmSpin(); }); }
function nmCompass(on){ if(on===NM.cmp) return; NM.cmp=on; const f=on?'addEventListener':'removeEventListener';
  window[f]('deviceorientationabsolute',nmHeading); window[f]('deviceorientation',nmHeading); if(!on) NM.hd=null; }
function nmAgo(t){ const m=Math.round((Date.now()-t)/60000); return m<2?'just now':m<90?m+' min ago':m<2880?Math.round(m/60)+' h ago':Math.round(m/1440)+' days ago'; }
function renderNear(){ const v=$('#v-near'); if(!v) return;
  if(!v.firstChild){   /* the controls are built once; nmDraw() fills in what changes */
    const S=nmSet(), rs=el('select',{id:'near-r','aria-label':'How far to look'},NMR.map(c=>el('option',{value:String(c[0]),text:'Within '+(KM()?c[2]:c[1])}))), as=el('select',{id:'near-al','aria-label':'Alert me when this close'},NMA.map(c=>el('option',{value:String(c[0]),text:c[0]?'Alert at '+(KM()?c[2]:c[1]):'No alert'})));
    rs.value=String(S.r); as.value=String(S.al); rs.addEventListener('change',()=>nmSave({r:+rs.value})); as.addEventListener('change',()=>nmSave({al:+as.value}));
    v.append(el('div',{class:'pad nmtop'},el('div',{id:'near-st'}),el('div',{class:'nmrow'},rs,as,el('button',{class:'btn sm',id:'near-set',type:'button','aria-label':'Near me settings',title:'Near me settings',onclick:()=>openSettings('Near me')},$('#sheet-set svg')?$('#sheet-set svg').cloneNode(true):'Settings')),el('div',{class:'presets',id:'near-k'}),el('p',{class:'nmnote',id:'near-note'})),el('div',{id:'near-goal',hidden:''}),el('ul',{id:'near-list'}));
    ['pointerdown','touchstart'].forEach(k=>v.addEventListener(k,()=>{ NM.touch=Date.now(); },{passive:true})); }
  nmDraw(true); }
function nmDraw(now){ if(view!=='near') return; const v=$('#v-near'); if(!v||!v.firstChild) return; const t=Date.now();
  if(!now&&(t-NM.drawn<1500||t-NM.touch<700)){ clearTimeout(NM.dt); NM.dt=setTimeout(nmDraw,800); return; }
  NM.drawn=t; const S=nmSet(), o=nmOrigin(), st=$('#near-st'), ul=$('#near-list'), top=v.scrollTop; NM.how=o?o.how:null; st.textContent=''; ul.textContent='';
  const btn=(txt,fn,cls)=>el('button',{class:'btn sm'+(cls?' '+cls:''),type:'button',onclick:fn},txt);
  const useMap=btn(NM.org==='map'?'Use where I am':'Use map centre',()=>{ NM.org=NM.org==='map'?'me':'map'; NM.cand=null; if(NM.org==='me'&&geo.id===null&&map) locate(); nmDraw(true); });
  const find=()=>btn('Find me',()=>{ if(map) locate(); nmDraw(true); },'pri');
  if(!o) st.append(...[el('b',{text:geo.id!==null?'Finding you…':'Near me needs to know where you are.'}),geo.id!==null?null:find(),useMap].filter(Boolean));
  else st.append(...[el('b',{text:o.how==='live'?'From where you are'+(geo.acc?', good to '+accFmt(geo.acc):''):o.how==='map'?'From the middle of the map':geo.id!==null?'Finding you… Showing where you last were':'From where you last were, '+nmAgo(U.last.t)}),o.how==='last'&&geo.id===null?find():null,useMap].filter(Boolean));
  const kb=$('#near-k'); kb.textContent=''; let all=[];
  if(o){ all=nmCands(o.p).map(x=>{ x.mi=hav(o.p[0],o.p[1],x.la,x.lo); x.b=brg(o.p[0],o.p[1],x.la,x.lo); return x; }).filter(x=>x.mi<=S.r).sort((a,b)=>a.mi-b.mi); }
  const wait={l:!LEADS,v:!XL.vanished.data,m:!XL.mines.data,c:!POCK};
  Object.keys(NMK).forEach(k=>{ const n=all.filter(x=>x.k===k).length; kb.append(el('button',{class:'chip',type:'button','aria-pressed':String(!!S.k[k]),title:k==='c'?'Old town centres are listed but never set off the alert':k==='v'?'Old school sites are left out unless they are switched on under More, Vanished places':'',onclick:()=>{ const kk=Object.assign({},nmSet().k); kk[k]=kk[k]?0:1; nmSave({k:kk}); }},el('span',{class:'sw',style:'--c:'+NMK[k][1]}),NMK[k][0]+(S.k[k]&&o?(wait[k]?' …':' '+n):''))); });
  $('#near-note').textContent=(NM.hd!=null?'Compass on: arrows point the way to walk. ':'Arrows: up is north. ')+(S.al?(navigator.vibrate?'Buzzes':'A notice shows')+' within '+nmLab(NMA,S.al)+' of a place or lead'+(NATIVE?' (screen off: only while a log records).':'.'):'');
  const g=$('#near-goal'), G=NM.goal; g.textContent=''; g.hidden=!G;
  if(G){ const far=o?hav(o.p[0],o.p[1],G.la,G.lo):null, b=o?brg(o.p[0],o.p[1],G.la,G.lo):0;
    g.append(...[o?nmArrow(b,true):null,el('div',null,el('b',{class:'nmbig',text:o?nmDist(far)+' '+dirTxt(b):'Waiting for your position'}),el('span',{text:G.n}),el('small',{text:G.t})),
      el('div',{class:'nmgo'},btn('Details',()=>nmOpen(G)),G.k==='c'?null:el('button',{class:'btn sm'+(nmMuted(G.id)?' on':''),id:'near-mute',type:'button','aria-pressed':String(nmMuted(G.id)),title:'A silenced place stays in this list but never sets off the alert. For the one beside your own house.',onclick:()=>{ const on=!nmMuted(G.id); nmMute(G.id,on); banner(on?'Silenced: '+G.n+' will not buzz again. Undo it here or in Settings.':G.n+' can buzz again.',false,5000); }},nmMuted(G.id)?'Silenced: undo':'Never buzz here'),btn('Stop',()=>nmGoal(null)))].filter(Boolean)); nmGoalDraw(); }
  if(o&&!all.length) ul.append(el('li',{class:'empty pad',text:Object.keys(wait).some(k=>S.k[k]&&wait[k])?'Loading the lead lists…':'Nothing on file within '+nmLab(NMR,S.r)+'. Try a wider circle, or switch on more kinds above.'}));
  const cap=NM.more?400:60, frag=document.createDocumentFragment();
  all.slice(0,cap).forEach(x=>frag.append(el('li',null,el('button',{class:'item pad nmitem'+(G&&G.id===x.id?' cur':''),type:'button','data-id':x.id,onclick:()=>nmGoal(x,true)},
    nmArrow(x.b),el('span',null,el('b',{text:x.n}),el('small',null,el('span',{class:'sw',style:'--c:'+NMK[x.k][1]}),x.t+(nmMuted(x.id)?' · silenced':''))),el('span',{class:'mins'},nmDist(x.mi),el('i',{text:dirTxt(x.b)}))))));
  ul.append(frag); if(all.length>cap) ul.append(el('li',{class:'pad',style:'padding-block:10px'},btn('Show all '+all.length,()=>{ NM.more=true; nmDraw(true); })));
  v.scrollTop=top; }
/* every GPS fix comes through here: refresh the list, and alert when something has come within range */
/* may this target buzz? Town centres never; places with nothing to see and vanished places only when Settings say so */
/* one target silenced for good (the place beside your own house): U.mute holds its Near id. It stays in the list. */
const nmMuted=id=>Array.isArray(U.mute)&&U.mute.indexOf(id)>=0;
function nmMute(id,on){ U.mute=(Array.isArray(U.mute)?U.mute:[]).filter(x=>x!==id); if(on) U.mute.push(id); saveNow(); NM.ver++; NM.in.delete(id); nmPush(true); if(view==='near') nmDraw(true); }
const nmBuzzes=x=>!nmMuted(x.id)&&x.k!=='c'&&!(x.k==='p'&&pref('quietGone')&&nothingToSee(x.o))&&!(x.k==='v'&&!pref('buzzVanished'));
function nmFix(p,acc){ nmDraw(NM.org==='me'&&NM.how!=='live'); if(NM.goal) nmGoalDraw(); const S=nmSet(); if(!S.al) return; nmEnsure(); if(NATIVE&&rec) nmPush(false); if(acc>35) return;
  let hit=null, more=0; nmCands(p).forEach(x=>{ if(!nmBuzzes(x)) return; const m=hav(p[0],p[1],x.la,x.lo)*1609.344;
    if(m<=S.al){ if(!NM.in.has(x.id)){ NM.in.add(x.id); if(!hit||m<hit.m){ if(hit) more++; hit={x:x,m:m}; } else more++; } } else if(m>S.al*2+30) NM.in.delete(x.id); });
  if(!hit) return; const x=hit.x;
  if(!(NATIVE&&rec)){ try{ if(navigator.vibrate) navigator.vibrate([260,140,260]); }catch(e){} }   /* while a log records in the app, the recorder buzzes */
  banner('Close by: '+x.n+', about '+nmDist(hit.m/1609.344)+' '+dirTxt(brg(p[0],p[1],x.la,x.lo))+(more?', and '+more+' more':'')+'. Tap to point me there.',false,20000);
  $('#banner').onclick=()=>{ $('#banner').hidden=true; showView('near'); nmGoal(x,true); }; }
/* in the Android app: hand the recorder everything within 25 miles, so it can buzz with the screen off */
function nmPush(force){ if(!NATIVE) return; const S=nmSet(), p=geo.ll||(U.last&&U.last.ll);
  if(!S.al||!p){ if(force||NM.push){ NM.push=null; AT.call('targets',{r:0,list:[]}).catch(()=>{}); } return; }
  if(!force&&NM.push&&NM.push.v===NM.ver&&hav(p[0],p[1],NM.push.c[0],NM.push.c[1])<8) return;
  const list=nmCollect(p,25).filter(nmBuzzes).map(x=>{ x.mi=hav(p[0],p[1],x.la,x.lo); return x; }).sort((a,b)=>a.mi-b.mi).slice(0,4000).map(x=>[+(+x.la).toFixed(5),+(+x.lo).toFixed(5),x.id,String(x.n||'').slice(0,60)]);
  NM.push={c:p.slice(),v:NM.ver,n:list.length}; AT.call('targets',{r:S.al,list:list}).catch(()=>{}); }

/* field log: a GPS track with timed notes, kept in this browser */
let rec=null, recLine=null, recMarks=[], shownLog=null, shownLayers=[], wake=null, recTick=0;

const logById=id=>(U.logs||[]).find(l=>l.id===id);
/* Deleting a walk takes with it the pins its pictures made that nobody has touched: with the walk gone they have no pictures and
   nothing to say (the owner, December 5, 2026: a false start, deleted, left a "Photo spot" behind that read as a third pin).
   A pin he named, moved, noted, marked, starred or put on a trip is his by then, and stays. */
function logPins(l){ const mine=(U.custom||[]).filter(x=>x.from&&x.from.ph&&x.from.log===l.id), trip=U.trip||[], gone=mine.filter(x=>x.auto&&!U.moved[x.id]&&!(U.notes||{})[x.id]&&!(U.status||{})[x.id]&&!(U.visits||{})[x.id]&&!isFav(x.id)&&trip.indexOf(x.id)<0);
  return {mine:mine,gone:gone}; }
function dropLog(l){ const P=logPins(l), ids=new Set(P.gone.map(x=>x.id)), kept=P.mine.length-P.gone.length;
  /* A pin the reader kept (named, moved, marked, sent) stays, and so do its pictures: they were filed under the walk, so they move to the
     holder for photos without a walk and the pin points there (the owner, December 6, 2026: a church pin he had kept lost its photo). */
  let moved=0; { const stay=P.mine.filter(x=>!ids.has(x.id)); if(stay.length){ const h=looseLog(), sid=new Set(stay.map(x=>x.id));
      (l.media||[]).forEach(m=>{ if(m.pp&&sid.has(m.pp)){ const c=Object.assign({},m,{w:1}); if(c.la==null){ const at=mPos(l,m); if(at){ c.la=at[0]; c.lo=at[1]; } } h.media.push(c); moved++; } });
      stay.forEach(x=>{ x.from={log:LOOSE,ph:1}; }); } }
  dlog('log','deleted: '+l.name+'; '+P.gone.length+' untouched photo pin'+(P.gone.length===1?'':'s')+' went with it, '+kept+' named or moved one'+(kept===1?' stays':'s stay')+(moved?', '+moved+' picture'+(moved===1?'':'s')+' kept with '+(kept===1?'it':'them'):''));
  if(shownLog===l.id) hideLog(); if(ids.size){ U.custom=U.custom.filter(x=>!ids.has(x.id)); if(sel&&ids.has(sel.id)){ sel=null; drawSel(); } }
  U.logs=U.logs.filter(x=>x!==l); saveNow(); if(NATIVE) AT.call('remove',{logId:l.id}).catch(()=>{}); if(ids.size) refresh(); return P.gone.length; }
const trackMi=pts=>{ let m=0; for(let i=1;i<pts.length;i++) m+=hav(pts[i-1][0],pts[i-1][1],pts[i][0],pts[i][1]); return m; };
const hms=s=>{ s=Math.max(0,Math.round(s)); const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60; return (h?h+':'+String(m).padStart(2,'0'):String(m))+':'+String(x).padStart(2,'0'); };
const logSummary=l=>fmtMi(trackMi(ptsOf(l)),2)+' · '+hms((l.t1||Math.round(Date.now()/1000))-l.t0)+' · '+l.notes.length+(l.notes.length===1?' note':' notes');
async function keepAwake(){ try{ if(navigator.wakeLock&&!document.hidden) wake=await navigator.wakeLock.request('screen'); }catch(e){ wake=null; } }
function dropAwake(){ try{ if(wake) wake.release(); }catch(e){} wake=null; }
document.addEventListener('visibilitychange',()=>{ if(document.hidden) saveNow(); else if(rec){ if(NATIVE) natSync().then(()=>syncRec()); else keepAwake(); } });
window.addEventListener('pagehide',saveNow);
/* In the Android app the phone records the track itself, screen off or not, and saves points to a file.
   This page only reads them: natSync() collects any points it has not seen yet. */
let natBusy=null, natTick=0;
function natSync(){ if(!NATIVE||!rec) return Promise.resolve(0); if(natBusy) return natBusy; const l=rec;
  natBusy=AT.call('points',{logId:l.id,from:l.nat||0}).then(r=>{ const a=(r&&r.points)||[];
      a.forEach(p=>{ l.pts.push([p[0],p[1],p[2]]); if(recLine&&rec===l) recLine.addLatLng([p[0],p[1]]); });
      if(a.length){ l.nat=(l.nat||0)+a.length; saveSlow(); } return a.length; })
    .then(n=>AT.call('marks',{logId:l.id,from:l.nmk||0}).then(r=>{ const a=(r&&r.marks)||[];   /* pins dropped with the notification's "Mark here" button */
      a.forEach(k=>{ const q=k[0]!=null?[k[0],k[1]]:trackPos(l,k[2]), nn={t:k[2],x:'Mark '+(l.notes.filter(x=>x.mk).length+1),mk:1}; if(q){ nn.la=+(+q[0]).toFixed(5); nn.lo=+(+q[1]).toFixed(5); } l.notes.push(nn); });
      if(a.length){ l.nmk=(l.nmk||0)+a.length; l.notes.sort((x,y)=>x.t-y.t); saveNow(); if(rec===l){ drawRec(); syncRec(); } if(view==='log') renderLog(); } return n; },()=>n))
    .catch(()=>0).then(n=>{ natBusy=null; return n; });
  return natBusy; }
function natWatch(){ clearInterval(natTick); natTick=setInterval(()=>{ if(!rec){ clearInterval(natTick); return; } if(!document.hidden) natSync(); },2500); }
function startLog(s){
  if(rec) return;
  if(!map||(!NATIVE&&!navigator.geolocation)){ banner('A field log needs the map and your location, which are not available here.',true,8000); return; }
  if(!Array.isArray(U.logs)) U.logs=[];
  const log={id:'log'+Date.now().toString(36),name:(s?s.name:'Field log')+' · '+new Date().toLocaleDateString(undefined,{month:'short',day:'numeric'}),site:s?s.id:null,t0:Math.round(Date.now()/1000),t1:null,pts:[],notes:[]};
  U.logs.unshift(log); U.rec=log.id; rec=log; saveNow(); hideLog(); dlog('log','started: '+log.name+(NATIVE?' (the phone records)':' (this page records)'));
  if(NATIVE){ log.nat=0; drawRec(); syncRec(); if(view==='log') renderLog();
    AT.call('start',{logId:log.id,title:log.name}).then(st=>{ if(rec!==log) return; natWatch(); nmEnsure(true); nmPush(true);
        banner(st&&st.gps===false?'Location is switched off on this phone. Turn it on and the log will start filling in.':'Recording. It keeps going in the background. To drop a pin without leaving the camera, pull down the notifications and tap Mark here.',!!(st&&st.gps===false),8000);
        if(geo.id===null) locate(); if(view==='log') renderLog(); },
      e=>{ if(rec===log){ rec=null; delete U.rec; clearRec(); syncRec(); } U.logs=U.logs.filter(x=>x!==log); saveNow(); if(view==='log') renderLog();
        banner('Recording could not start. '+((e&&e.message)||'Permission was refused.'),true,12000); });
    return; }
  if(geo.id===null) locate(); else banner('Recording. Keep this page open and the screen on.',false,6000);
  keepAwake(); drawRec(); syncRec(); if(view==='log') renderLog(); }
function recPoint(p,acc,t){ if(!rec||NATIVE||acc>35) return; const pts=rec.pts,last=pts[pts.length-1];
  if(last&&hav(last[0],last[1],p[0],p[1])*1609.34<STEP()) return;
  pts.push([+p[0].toFixed(5),+p[1].toFixed(5),Math.round(t/1000)]); if(recLine) recLine.addLatLng([p[0],p[1]]); saveSlow(); }
function addNote(text){ if(!rec) return; const lp=rec.pts[rec.pts.length-1], p=geo.f?[geo.f.lat,geo.f.lon]:(NATIVE&&lp?[lp[0],lp[1]]:null), n={t:Math.round(Date.now()/1000),x:(text||'').trim()||'Mark'};
  if(p){ n.la=+p[0].toFixed(5); n.lo=+p[1].toFixed(5); } rec.notes.push(n); saveNow(); drawRec(); syncRec(); if(view==='log') renderLog();
  banner('Note saved at '+hms(n.t-rec.t0)+(p?'.':'. No GPS fix yet, so it has a time but no position.'),false,3000); }
function stopLog(){ if(!rec) return;
  if(NATIVE&&!stopLog.flushed){ /* stop the phone's recorder first, then collect the last points it saved */
    AT.call('stop').catch(()=>{}).then(natSync).then(()=>{ stopLog.flushed=true; try{ stopLog(); }finally{ stopLog.flushed=false; } }); return; }
  clearInterval(natTick); const l=rec; l.t1=Math.round(Date.now()/1000); rec=null; delete U.rec; dropAwake(); clearRec(); syncRec();
  { let gap=0; for(let i=1;i<l.pts.length;i++) gap=Math.max(gap,l.pts[i][2]-l.pts[i-1][2]); dlog('log','stopped: '+l.name+', '+l.pts.length+' points in '+hms(l.t1-l.t0)+', longest wait between two '+gap+' s, '+l.notes.length+' notes'); if(NATIVE){ AT.call('status').then(st=>dlog('phone',JSON.stringify(st).slice(0,380)),()=>{}); AT.call('fixes',{logId:l.id}).then(r=>dlog('fixes',l.name+': '+fixWords(fixSum(r&&r.text))),()=>{}); } }
  if(!l.pts.length&&!l.notes.length){ U.logs=U.logs.filter(x=>x!==l); saveNow(); banner('Nothing was recorded, so the log was discarded.',false,5000); if(view==='log') renderLog(); return; }
  saveNow(); banner('Field log saved: '+logSummary(l)+'.',false,6000); showLog(l,true); showView('log');
  if(NATIVE) (pref('autoPhotos')?scanMedia(l,false).catch(()=>{}):Promise.resolve()).then(()=>pref('autoBackup')?backupFile():null).catch(()=>{}); }
function noteMark(n,l){ const num=l.notes.indexOf(n)+1; const m=L.marker([n.la,n.lo],{keyboard:false,icon:L.divIcon({className:'notepin',html:String(num),iconSize:[22,22],iconAnchor:[11,11]})}); m._note=n;
  m.bindPopup(el('div',{class:'ctx'},el('b',{text:num+'. '+n.x}),el('span',{style:'color:#5b6660',text:hms(n.t-l.t0)+' in · '+new Date(n.t*1000).toLocaleTimeString([],{hour12:H12(),hour:'numeric',minute:'2-digit'})})),{maxWidth:240}); m.on('popupopen',()=>{ const c=m.getPopup().getContent(), ph=photosOf(l,n); c.querySelectorAll('.phs,.nacts').forEach(x=>x.remove()); if(ph.length) c.append(mediaStrip(l,ph.slice(0,6)));
    const redo=()=>{ saveNow(); map.closePopup(); if(rec===l){ drawRec(); syncRec(); } else if(shownLog===l.id) showLog(l,false); if(view==='log') renderLog(); };
    const rn=el('button',{class:'btn sm',type:'button'},'Rename'); rn.addEventListener('click',()=>{ const i=el('input',{type:'text','aria-label':'Note text',style:'width:100%'}); i.value=n.x; let done=false; const ok=()=>{ if(done) return; done=true; const t=i.value.trim(); if(t&&t!==n.x){ n.x=t; delete n.mk; redo(); } else map.closePopup(); };
      i.addEventListener('keydown',e=>{ if(e.key==='Enter') ok(); }); i.addEventListener('blur',ok); c.querySelector('b').replaceWith(i); i.focus(); i.select(); });
    const dl=el('button',{class:'btn sm',type:'button'},'Delete'); let armed=false; dl.addEventListener('click',()=>{ if(!armed){ armed=true; dl.textContent='Really delete?'; return; } l.notes=l.notes.filter(x=>x!==n); (l.media||[]).forEach(x=>{ if(x.nt===n.t&&!l.notes.some(y=>y.t===n.t)) delete x.nt; }); redo(); });
    const pl=n.pl&&byId(n.pl), ap=el('button',{class:'btn sm',type:'button'},pl?'Open its place':'+ Add to my places'); ap.addEventListener('click',()=>{ map.closePopup(); if(pl){ select(pl,true); return; } openForm({lat:n.la,lon:n.lo,name:n.x,story:'Found on a field log on '+new Date(n.t*1000).toLocaleDateString(undefined,{month:'long',day:'numeric',year:'numeric'})+'.',from:{log:l.id,t:n.t}}); });
    const sp=spotLink(n.x,n.la,n.lo,'Noted on a walk on '+new Date(n.t*1000).toLocaleDateString(undefined,{month:'long',day:'numeric',year:'numeric'})+'.','Send to the public Atlas');
    c.append(el('div',{class:'nacts'},rn,dl,rec===l?null:ap,rec===l?null:sp),rec===l?null:WHICH()); m.getPopup().update(); }); return m; }
function clearRec(){ if(recLine){ map.removeLayer(recLine); recLine=null; } recMarks.forEach(m=>map.removeLayer(m)); recMarks=[]; }
function drawRec(){ if(!map||!rec) return; clearRec();
  recLine=L.polyline(rec.pts.map(p=>[p[0],p[1]]),{color:pref('trk'),weight:4,opacity:0.9,interactive:false}).addTo(map);
  rec.notes.forEach(n=>{ if(n.la!=null) recMarks.push(noteMark(n,rec).addTo(map)); }); }
/* tapping a note in the Log tab: show that log if it is not on the map, go to the note's pin and open it */
function goNote(l,n,row){
  if(!map) return; if(n.la==null){ banner('That note was written before the phone had a location, so it has no pin.',false,5000); return; }
  if(rec!==l&&shownLog!==l.id){ showLog(l,false); if(view==='log') renderLog(); }
  const m=(rec===l?recMarks:shownLayers).find(x=>x._note===n);
  map.setView([n.la,n.lo],Math.max(map.getZoom(),18)); if(m){ if(goNote.top&&goNote.top!==m) goNote.top.setZIndexOffset(0); goNote.top=m; m.setZIndexOffset(1000); m.openPopup(); }
  goNote.at=l.id+':'+l.notes.indexOf(n); document.querySelectorAll('.lognotes li.on').forEach(x=>x.classList.remove('on'));
  const r=row&&row.isConnected?row:document.querySelector('.lognotes li[data-k="'+goNote.at+'"]'); if(r) r.classList.add('on'); }
/* ---- photos and video taken during a log (Android app only) ----
   The app asks the phone which photos and videos the camera saved during the log. Nothing is copied: a log keeps a short
   reference per item in l.media = [{k:'i'|'v', id, n:name, t:seconds, d:video length, la, lo, nt:time of the note it belongs to, fx:set by hand}].
   A photo's place is where the track was at the second it was taken. It joins the next note written within pref('near')
   metres of that place (photo first, then the note), else the note before it; otherwise it stays on the track by itself.
   A video is a stretch of time, so it is the part of the track walked while it ran. */

/* ---- a steadier track (the owner, November 28, 2026, after a walk through a large building: indoors the track "looks kind of bad") ----
   A finished log is drawn tidied; the points as saved are never changed (Settings, "Show tracks as recorded", shows them).
   1. A spike: a jump no walker could make from the last good point, that is back near it within three minutes, is left out.
      A jump that keeps going (a drive) is kept.
   2. A stay: every point within 40 m of the first for four minutes or more. Stays close together in time or joined by a slow way
      are one, and it runs on until the walk takes up again at walking pace. Its points become one, where the time was spent
      (the time-weighted middle), so the line comes in, holds still and goes out. GPS cannot say where indoors you were. */
function cleanTrack(P){ const n=P.length, none={pts:P,stays:[],cut:0}; if(n<8) return none;
  const D=(a,b)=>hav(a[0],a[1],b[0],b[1])*1609.34, sp=[];
  for(let i=1;i<n;i++){ const dt=P[i][2]-P[i-1][2]; if(dt>0&&dt<=8) sp.push(D(P[i-1],P[i])/dt); } sp.sort((a,b)=>a-b);
  const pace=sp.length?sp[sp.length>>1]:1.3, vmax=Math.max(2.5,2.2*pace), slow=Math.max(0.35,0.55*pace), G=[P[0]];      /* slow: well under this walker's own pace */
  for(let i=1;i<n;i++){ const a=G[G.length-1], p=P[i], d=D(a,p);
    if(d>25&&d/Math.max(1,p[2]-a[2])>vmax){ let far=d, back=-1;
      for(let j=i+1;j<n&&P[j][2]-a[2]<=180;j++){ const e=D(a,P[j]); if(e>far) far=e; if(e<=Math.max(40,0.35*far)){ back=j; break; } }
      if(back>0){ i=back-1; continue; } }
    G.push(p); }
  const m=G.length, S=[]; for(let i=0;i<m;){ let j=i+1; while(j<m&&D(G[i],G[j])<=40) j++; if(G[j-1][2]-G[i][2]>=240){ S.push([i,j-1]); i=j; } else i++; }
  if(!S.length) return m===n?none:{pts:G,stays:[],cut:n-m};
  const J=[]; S.forEach(x=>{ const a=J[J.length-1]; if(a&&D(G[a[0]],G[x[0]])<=200){ const dt=G[x[0]][2]-G[a[1]][2]; let path=0; for(let k=a[1];k<x[0];k++) path+=D(G[k],G[k+1]); if(dt<=300||path/Math.max(1,dt)<=slow){ a[1]=x[1]; return; } } J.push([x[0],x[1]]); });
  const out=[], stays=[]; let k=0;
  J.forEach(x=>{ const a=Math.max(x[0],k), b=x[1]; if(a>=b) return; const w=[]; let tot=0;
    for(let q=a;q<=b;q++){ const t=Math.max(1,((q<b?G[q+1][2]:G[q][2])-(q>a?G[q-1][2]:G[q][2]))/2); w.push([G[q][0],G[q][1],t]); tot+=t; }
    const med=ix=>{ const v=w.slice().sort((r,u)=>r[ix]-u[ix]); let acc=0; for(let q=0;q<v.length;q++){ acc+=v[q][2]; if(acc>=tot/2) return v[q][ix]; } return v[v.length-1][ix]; };
    const c=[+med(0).toFixed(6),+med(1).toFixed(6)]; let e=b;
    while(e+1<m&&D(G[b],G[e+1])<=150){      /* not far from where the stay was last seen: a long slow stroll away is not part of it */ const dt=G[e+1][2]-G[e][2]; if(dt>=45||D(G[e],G[e+1])/Math.max(1,dt)<slow) e++; else break; }
    for(let q=k;q<a;q++) out.push(G[q]); out.push([c[0],c[1],G[a][2]],[c[0],c[1],G[e][2]]); stays.push({la:c[0],lo:c[1],t0:G[a][2],t1:G[e][2]}); k=e+1; });
  for(let q=k;q<m;q++) out.push(G[q]); return {pts:out,stays:stays,cut:n-out.length}; }
const TIDY=new WeakMap();
function tidyOf(l){ const p=l.pts||[]; if(pref('rawTrack')||l===rec||p.length<8) return {pts:p,stays:[],cut:0};
  let c=TIDY.get(l); const key=p.length+':'+p[p.length-1][2]; if(!c||c.key!==key){ c=cleanTrack(p); c.key=key; TIDY.set(l,c); } return c; }
const ptsOf=l=>tidyOf(l).pts, staysOf=l=>tidyOf(l).stays;
const stayAt=(l,t)=>staysOf(l).find(x=>t>=x.t0&&t<=x.t1)||null;
/* where a photo or video is drawn: at the stay it was taken in, else where it was saved */
function mPos(l,m){ const x=stayAt(l,m.t); return x?[x.la,x.lo]:(m.la!=null?[m.la,m.lo]:null); }
try{ window.__atlasTrack={clean:cleanTrack,pos:(l,t)=>trackPos(l,t),pins:id=>photoPins(logById(id)),log:id=>logById(id),been:id=>beenNear(logById(id)).map(o=>({id:o.s.id,n:o.n})),show:(id,fit)=>showLog(logById(id),!!fit),drop:id=>dropLog(logById(id)),passed:id=>beenPassed(logById(id)).map(o=>o.s.id),open:id=>{ logOpen=id; logAll=true; logMore=null; renderLog(); },hide:()=>hideLog(),unpin:id=>{ const s=byId(id); if(!s||!s.mine) return false; dropPin(s); if(sel&&sel.id===id){ sel=null; drawSel(); showView('list'); } refresh(); return true; },media:(id,mid)=>{ const l=logById(id); goMedia(l,(l.media||[]).find(m=>m.id===mid)); }}; }catch(e){}
function trackPos(l,t){ const p=ptsOf(l), n=p.length-1; if(n<0) return null; const end=l.t1||p[n][2];
  if(t<=p[0][2]) return t>=l.t0-90?[p[0][0],p[0][1]]:null; if(t>=p[n][2]) return t<=end+90?[p[n][0],p[n][1]]:null;
  let a=0,b=n; while(b-a>1){ const m=(a+b)>>1; if(p[m][2]<=t) a=m; else b=m; }
  const f=p[b][2]>p[a][2]?(t-p[a][2])/(p[b][2]-p[a][2]):0; return [+(p[a][0]+(p[b][0]-p[a][0])*f).toFixed(6),+(p[a][1]+(p[b][1]-p[a][1])*f).toFixed(6)]; }
const vids=l=>(l.media||[]).filter(m=>m.k==='v'), photosOf=(l,n)=>(l.media||[]).filter(m=>m.k==='i'&&m.nt===n.t), loosePhotos=l=>(l.media||[]).filter(m=>m.k==='i'&&!l.notes.some(n=>n.t===m.nt));
function clipAt(l,t){ const v=vids(l); for(let i=0;i<v.length;i++) if(t>=v[i].t&&t<=v[i].t+v[i].d) return {n:i+1,at:t-v[i].t,v:v[i]}; return null; }
function noteFor(l,m){ if(m.la==null) return null; const ns=l.notes.filter(n=>n.la!=null), near=n=>n&&hav(m.la,m.lo,n.la,n.lo)*1609.34<=(+pref('near')||25);
  const next=ns.find(n=>n.t>=m.t), prev=ns.filter(n=>n.t<m.t).pop(); return near(next)?next.t:near(prev)?prev.t:null; }
const isShot=r=>/screenshot|screen ?record/i.test(r.bucket||'')||/^screen[ _-]?(shot|record)/i.test(r.name||'');
function placeMedia(l,raw){ const t0=l.t0, t1=l.t1||Math.round(Date.now()/1000), old={}, out=[]; (l.media||[]).forEach(m=>{ old[m.k+m.id]=m; });
  { const shots=raw.filter(isShot).length; dlog('media',l.name+': the phone listed '+raw.length+' photo'+(raw.length===1?'':'s')+' and videos in the walk\'s hours'+(shots?', '+shots+' of them screenshots, left out':'')+'; '+(l.media||[]).length+' were on the walk before'); }
  const inWalk=(a,b)=>a<=t1+60&&b>=t0-60;
  raw.forEach(r=>{ if(isShot(r)) return;      /* a screenshot is not a picture of the walk, whatever folder the phone keeps it in */
     const tk=Math.round((r.taken||0)/1000);
    if(r.kind==='video'){ const d=Math.round((r.duration||0)/1000); let end=r.modified||0, start=end-d;   /* the file was last written when filming stopped */
      if(!end||!inWalk(start,end)){ if(tk&&inWalk(tk-d,tk)){ end=tk; start=tk-d; } else if(tk&&inWalk(tk,tk+d)){ start=tk; end=tk+d; } else return; }
      const p=trackPos(l,Math.min(Math.max(start,t0),t1)); out.push({k:'v',id:r.id,n:r.name||'video',t:start,d:d,la:p?p[0]:null,lo:p?p[1]:null}); }
    else { const t=tk&&inWalk(tk,tk)?tk:(r.modified&&inWalk(r.modified,r.modified)?r.modified:0); if(!t) return;
      const p=trackPos(l,t), m={k:'i',id:r.id,n:r.name||'photo',t:t,la:p?p[0]:null,lo:p?p[1]:null}, was=old['i'+r.id]; if(was&&was.pp) m.pp=was.pp;      /* the pin it is on (photoPins) */
      if(was&&was.fx){ m.fx=1; if(was.nt!=null) m.nt=was.nt; } else { const nt=noteFor(l,m); if(nt!=null) m.nt=nt; }
      out.push(m); } });
  out.sort((a,b)=>a.t-b.t); l.media=out; return out; }
function scanMedia(l,ask){ if(!NATIVE) return Promise.reject(new Error('Photos can only be matched in the Android app.'));
  return AT.call('media',{from:l.t0-60,to:(l.t1||Math.round(Date.now()/1000))+60,ask:!!ask}).then(r=>{ placeMedia(l,(r&&r.items)||[]); photoPins(l); l.mscan=Math.round(Date.now()/1000); l.macc=(r&&r.access)||'all'; saveNow();
    if(shownLog===l.id) showLog(l,false); if(view==='log') renderLog(); return l.media; }); }
const thumbs=new Map();
function thumb(m,size){ if(m.th) return Promise.resolve(m.th); if(m.x||!NATIVE) return Promise.reject(new Error('no preview')); const k=m.k+m.id+':'+size; if(!thumbs.has(k)) thumbs.set(k,AT.call('thumb',{id:m.id,kind:m.k==='v'?'video':'image',size:size}).then(r=>r.data,e=>{ thumbs.delete(k); throw e; })); return thumbs.get(k); }
function thumbBtn(l,m){ const b=el('button',{class:'ph'+(m.k==='v'?' vid':''),type:'button','aria-label':(m.k==='v'?'Video ':'Photo ')+m.n});
  thumb(m,256).then(d=>{ b.append(el('img',{src:d,alt:''})); },()=>{ b.classList.add('gone'); });
  b.addEventListener('click',e=>{ e.stopPropagation(); goMedia(l,m); }); return b; }
/* ---- pictures make pins (the owner, November 28, 2026) ----
   The loose photos of a finished log (the ones no note claimed) are grouped in the order they were taken: one group while they stay
   within PHOTO_NEAR metres of the group's first picture (25; it was 12 from December 1 to 5, 2026, and the owner went back: "it's easy to move them now"; on a real walk three pairs 18 to 23 m apart had belonged together), or within one stay, and a new group after a "Next place" mark (l.cuts). Each group gets
   a place of the reader's own: where the first picture was taken (the camera's spot, so prec 'area' and mv, "move me", until it is
   moved or confirmed), Standing until said otherwise, auto until it has been named. A photo remembers its pin in m.pp, so looking
   again for photos never regroups what the reader has split or joined. Videos make no pins. */
const PHOTO_NEAR=25;
const pinPhotos=(l,id)=>(l.media||[]).filter(m=>m.k==='i'&&m.pp===id).sort((a,b)=>a.t-b.t);
const pinsOf=l=>U.custom.filter(x=>x.from&&x.from.ph&&x.from.log===l.id);
/* ---- a place from a photo (the owner, December 5, 2026: "if it's like I forget to record or I just snap a quick one at the side of the street") ----
   The Android app only. The phone lists its newest photos, the reader taps one, and it becomes a pin of the reader's own where the photo says
   it was taken; a photo that says nothing gets its pin in the middle of the map, to be moved. The photos are kept in one holder that has
   the shape of a log (id 'loose'), so the pin's page, its thumbnail and a backup work as they do for a walk's pins. It is never listed as a
   walk, offers no "Been here?", and is left out of a debug report's walks. One photo, one pin: picking it again opens its pin. */
const LOOSE='loose', PICK_N=48;
function looseLog(){ if(!Array.isArray(U.logs)) U.logs=[]; let l=logById(LOOSE);
  if(!l){ const t=Math.round(Date.now()/1000); l={id:LOOSE,name:'Photos without a walk',loose:1,site:null,t0:t,t1:t,pts:[],notes:[],media:[]}; U.logs.push(l); } return l; }
const photoWhen=t=>new Date(t*1000).toLocaleString([],{hour12:H12(),month:'short',day:'numeric',hour:'numeric',minute:'2-digit'});
/* photoPick(pin): the same picker, for a pin that is already there. A tap puts the photo on that pin and makes no new one; a tap on a photo
   already on it takes it off (the owner, December 6, 2026: a pin he had named lost its photo with its walk, and nothing could put one back). */
function photoPick(to){ if(!(to&&to.mine)) to=null; looseTidy(); sheetMode='pick'; $('#sheet-t').textContent=to?'Add a photo':'Pick a photo'; { const g=$('#sheet-set'); g.setAttribute('aria-label','Back to map options'); g.classList.add('back'); }
  const lb=$('#sheet-b'); lb.textContent=''; lb.classList.remove('guide'); lb.scrollTop=0;
  const say=el('p',{class:'pickp',text:'Reading the phone’s photos…'}), grid=el('div',{class:'phs pickgrid'}); lb.append(say,grid);
  AT.call('recent',{limit:PICK_N*2}).then(r=>{ if(sheetMode!=='pick'||!say.isConnected) return;
    const items=((r&&r.items)||[]).filter(x=>x.kind==='image'&&!isShot(x)).slice(0,PICK_N), used=new Set(looseLog().media.filter(m=>!to||m.pp===to.id).map(m=>m.id));
    dlog('photo','picker: the phone listed '+((r&&r.items)||[]).length+', '+items.length+' shown'+(r&&r.access==='some'?', Android shows only some photos':''));
    if(!items.length){ say.textContent='The phone listed no photos.'+(r&&r.access==='some'?' Android is showing the Atlas only the photos you chose for it.':''); return; }
    say.textContent=(to?'Tap a photo to put it on “'+to.name+'”. Tap one that is already on it to take it off.':'Tap a photo. It becomes a pin of your own where it was taken; one with no location in it gets its pin in the middle of the map, to be moved.')+(r&&r.access==='some'?' Android is showing the Atlas only the photos you chose for it.':'');
    items.forEach(x=>{ const t=Math.round((x.taken||(x.modified||0)*1000)/1000), b=el('button',{class:'ph pickph'+(used.has(x.id)?' used':''),type:'button','data-id':String(x.id),'aria-label':'Photo '+(x.name||'')+(t?', '+photoWhen(t):'')+(used.has(x.id)?(to?', on this pin':', already a pin'):'')});
      thumb({k:'i',id:x.id},256).then(d=>{ b.append(el('img',{src:d,alt:''})); },()=>{ b.append(el('span',{class:'pickn',text:x.name||'photo'})); });
      b.addEventListener('click',()=>{ if(grid.classList.contains('busy')) return; grid.classList.add('busy'); (to?photoAdd(to,x):photoPlace(x)).then(()=>{ grid.classList.remove('busy'); },()=>{ grid.classList.remove('busy'); }); }); grid.append(b); }); },
    e=>{ if(!say.isConnected) return; const why=(e&&e.message)||'The phone’s photos could not be read.'; dlog('photo','picker failed: '+why); say.textContent=why; });
}
/* A pin of the reader's own steps aside, kept but not shown, where the public Atlas has a place sent in by a reader (twins()). A photo
   taken at such a place therefore made a pin nobody could see or open: the owner's photo of the tiles in the park "did nothing", three
   times (December 6, 2026). So no pin is made there: the public place is opened, with a line saying why. */
/* Photos put on a pin by hand live in the holder for photos without a walk, marked with the pin (pp) like any other: a walk's own list is
   read again from the phone by the walk's hours and would drop them. A pin whose pictures come from a walk shows these under them. */
function photoAdd(s,x){ const l=looseLog(), nm=x.name||'photo', on=l.media.find(m=>m.id===x.id&&m.pp===s.id);
  if(on) l.media=l.media.filter(m=>m!==on);      /* only this pin's copy: the same photo may be on another pin, which keeps it */
  else l.media.push({k:'i',id:x.id,n:nm,t:Math.round((x.taken||(x.modified||0)*1000||Date.now())/1000),pp:s.id,h:1});
  saveNow(); looseTidy(); dlog('photo',nm+(on?': taken off pin ':': added to pin ')+s.id+' by hand');
  closeSheet(); refresh(); const y=byId(s.id); if(y) select(y,null);
  banner(on?'Photo taken off “'+s.name+'”.':'Photo added to “'+s.name+'”.',false,4000); return Promise.resolve(y); }
function photoAdded(s,fl){ const l=logById(LOOSE); if(!l||l===fl) return null; const ph=pinPhotos(l,s.id); if(!ph.length) return null;
  const strip=el('div',{class:'phs'}); ph.forEach(m=>strip.append(thumbBtn(l,m)));
  return el('div',{id:'phadd'},el('p',{class:'snote',style:'display:block;margin-top:8px',text:'Added from the phone: '+ph.length+' picture'+(ph.length===1?'':'s')+'. Tap '+(ph.length===1?'it':'one')+' to open it.'}),strip); }
/* "Send to the Atlas" on the card of a walk's photo that sits on a pin (the owner, December 7, 2026: "my field log from that location
   needs to have a picture to submit photos right from the photo menu. Because right now I have to go and scroll ... through all my
   photos and find it"). The phone hands the photo over at the size a sent photo has, the card closes, and the page of its pin (or
   of the public place its pin stepped aside for) opens with the photo already in the "Add your photo" box: the tick, the name, the
   sending and the trying again are that box's own. What the phone hands over is a picture drawn afresh, with nothing of the file's. */
function mvSend(m,to){ const b=el('button',{class:'btn sm',id:'mv-send',type:'button',title:'Send this photo to the public Atlas, for '+to.name},'Send to the Atlas');
  b.addEventListener('click',()=>{ if(b.disabled) return; b.disabled=true; b.textContent='Getting it ready\u2026';
    AT.call('thumb',{id:m.id,kind:'image',size:PH.max}).then(r=>fetch(r.data)).then(r=>r.blob()).then(blob=>{ try{ blob.mid=m.id; if(m.la!=null&&m.lo!=null){ blob.la=m.la; blob.lo=m.lo; } }catch(e){}      /* so the card can say afterwards that this one was sent */
      dlog('photo',m.n+': to be sent to the public Atlas from its card, for '+to.id); closeMedia(); select(to,null);
      let n=0; const go=()=>{ const h=$('#sendph-at'); if(h){ phBox(to,[blob]); try{ h.scrollIntoView({block:'center'}); }catch(e){} } else if(++n<40) setTimeout(go,50); }; setTimeout(go,30); })
    .catch(e=>{ b.disabled=false; b.textContent='Send to the Atlas'; dlog('photo',m.n+': the phone did not hand it over ('+((e&&e.message)||e)+')'); banner('The phone could not hand that photo over.',true,6000); }); });
  return b; }
function photoTwin(o,nm,m){ const b=(U.keep||{})[o.id]?null:nearPub(o,!!(U.sent||{})[o.id]); if(!b) return null;      /* asked beside any place from a tip, whatever the pin's age: it is a question, and hides nothing */
  /* The reader is asked (the owner, the same day: "I'd like ... an option to make a new pin anyways, because it is a slightly different
     spot"). Nothing is kept while the question stands: the pin and its photo are taken out, and put back only if the reader says so,
     marked to be shown beside the public place (U.keep, as "Show my copy" does). */
  dropPin(o); const far=Math.round(hav(o.lat,o.lon,b.lat,b.lon)*1609.344);
  dlog('photo',nm+': the Atlas already has a place there ('+b.id+', '+far+' m away); asked');
  sheetMode='pick'; $('#sheet').hidden=false; const lb=$('#sheet-b'); lb.textContent=''; lb.scrollTop=0; $('#sheet-t').textContent='The Atlas has a place here';
  lb.append(el('p',{class:'pickp',text:'The Atlas already has a place where that photo was taken: “'+b.name+'”, about '+far+' m from where the photo says you stood.'}),
    el('div',{class:'row'},
      el('button',{class:'btn pri',type:'button',id:'twin-open',onclick:()=>{ dlog('photo',nm+': opened '+b.id+', no pin made'); closeSheet(); refresh(); select(b,true); }},'Open that place'),
      el('button',{class:'btn',type:'button',id:'twin-make',onclick:()=>{ const l=looseLog(); if(!U.keep) U.keep={}; U.keep[o.id]=1; U.custom.push(o); if(m){ m.pp=o.id; l.media=l.media.filter(q=>q.id!==m.id); l.media.push(m); }
        saveNow(); dlog('photo',nm+': pin '+o.id+' made anyway, beside '+b.id); closeSheet(); refresh(); const y=byId(o.id); if(y) select(y,true); }},'Make my own pin here anyway')));
  return b; }
/* pins this way that lost their photo and that the reader never touched: left behind by the fault above */
function looseTidy(){ const l=logById(LOOSE); if(!l) return 0; const has=new Set((l.media||[]).map(m=>m.pp)), gone=logPins(l).gone.filter(x=>!has.has(x.id));
  gone.forEach(x=>dropPin(x)); if(gone.length){ dlog('photo',gone.length+' leftover hidden photo pin'+(gone.length===1?'':'s')+' cleared'); refresh(); } return gone.length; }
function photoPlace(x){ const l=looseLog(), had=l.media.find(m=>m.id===x.id), old=had&&had.pp&&(U.custom||[]).find(q=>q.id===had.pp), nm=x.name||'photo';
  const show=o=>{ closeSheet(); refresh(); const y=byId(o.id); if(y) select(y,true); return y; };
  if(old){ const b=photoTwin(old,nm,had); if(b) return Promise.resolve(b); dlog('photo',nm+': already on pin '+old.id+', opened'); show(old); return Promise.resolve(old); }
  return AT.call('photoPlace',{id:x.id}).catch(e=>({none:true,why:(e&&e.message)||'the phone did not answer'})).then(p=>{
    const got=!!p&&!p.none&&isFinite(p.la)&&isFinite(p.lo)&&p.la!=null&&p.lo!=null, t=Math.round((x.taken||(x.modified||0)*1000||Date.now())/1000);
    const m={k:'i',id:x.id,n:nm,t:t}; if(got){ m.la=+(+p.la).toFixed(6); m.lo=+(+p.lo).toFixed(6); }
    if(had) l.media=l.media.filter(q=>q!==had);
    const o=photoPinNew(l,m); o.name='Photo spot · '+photoWhen(t);
    if(!got){ const c=map?map.getCenter():{lat:H.lat,lng:H.lon}; o.lat=+c.lat.toFixed(6); o.lon=+c.lng.toFixed(6); }
    m.pp=o.id; l.media.push(m);
    { const b=got&&photoTwin(o,nm,m); if(b){ saveNow(); return b; } }
    saveNow();
    dlog('photo',nm+': pin '+o.id+(got?' where the photo says it was taken':' in the middle of the map, '+((p&&p.why)||'the photo carries no place')));
    show(o);
    banner(got?'Pin made where the photo was taken. Move it onto the building.':'No location in that photo'+(p&&/Android did not/.test(p.why||'')?' that Android would let the Atlas read':'')+', so its pin is in the middle of the map. Move it onto the building.',false,8000);
    return o; }); }
/* taking away a place of the reader's own. A pin made from one of the phone's photos takes its photo out of the holder with it: there is no
   walk left to show that photo on, and the photo itself stays on the phone. */
function dropPin(s){ U.custom=U.custom.filter(x=>x.id!==s.id); if(Array.isArray(U.fav)) U.fav=U.fav.filter(i=>i!==s.id); delete U.status[s.id]; delete U.notes[s.id]; delete U.moved[s.id]; U.trip=U.trip.filter(i=>i!==s.id);
  const l=logById(LOOSE), n=l?(l.media||[]).length:0; if(l){ l.media=(l.media||[]).filter(m=>m.pp!==s.id); if(l.media.length<n) dlog('photo','pin '+s.id+' deleted, its photo'+(n-l.media.length===1?'':'s')+' taken out with it'); }      /* the photos it was made from, and any put on it by hand */
  save(); }
function photoPinNew(l,m0){ const at=mPos(l,m0)||[0,0], tm=new Date(m0.t*1000).toLocaleTimeString([],{hour12:H12(),hour:'numeric',minute:'2-digit'});
  const o={id:'my-'+Date.now().toString(36)+Math.random().toString(36).slice(2,6),mine:true,auto:1,mv:1,name:'Photo spot \u00b7 '+tm,name2:'',town:'',years:'',reg:'',cat:'landmark',st:'standing',prec:'area',acc:'view',eff:'walk',conf:'lead',lat:at[0],lon:at[1],tags:[],story:'',look:'',hook:'',accn:'',links:[],now:false,from:{log:l.id,ph:1}};
  U.custom.push(o); return o; }
function photoPins(l){ if(!l||l.imp||l===rec||!pref('photoPins')) return 0; const live=new Set(U.custom.map(x=>x.id)), cuts=l.cuts||[]; let made=0, g=null, n=0;
  loosePhotos(l).slice().sort((a,b)=>a.t-b.t).forEach(m=>{ if(m.pp&&live.has(m.pp)){ g=null; return; } const at=mPos(l,m); if(!at) return; const stay=stayAt(l,m.t);
    /* one stay, OR within PHOTO_NEAR metres of the group's first picture. It used to be one or the other by whether THIS picture was in a stay, so a
       picture taken standing and the next taken at the same spot after a loop never joined (the owner's walk, November 29, 2026). */
    const far=g?Math.round(hav(g.at[0],g.at[1],at[0],at[1])*1609.34):null, cut=!!g&&cuts.some(c=>c>g.t&&c<=m.t), oneStay=!!g&&!!stay&&g.stay===stay;
    const same=g&&!cut&&(oneStay||far<=PHOTO_NEAR);
    dlog('pins',m.n+(same?' joins the pin before: '+(oneStay?'taken at the same stop':far+' m from its first picture, within '+PHOTO_NEAR+' m'):' gets a new pin: '+(!g?'the first picture, or the one before already had a pin':cut?'the reader split the pin here':far+' m from the first picture of the pin before, over '+PHOTO_NEAR+' m'+(stay?', and not at the same stop':''))));
    if(!same){ g={id:photoPinNew(l,m).id,at:at,stay:stay}; made++; } m.pp=g.id; g.t=m.t; n++; });
  if(n) dlog('pins',l.name+': '+n+' picture'+(n===1?'':'s')+' without a note made '+made+' pin'+(made===1?'':'s')+(n>0&&!made?' (they joined pins that were there)':''));
  if(made){ save(); refresh(); } return made; }
/* ---- "Been here?" is an offer, never automatic (the owner, December 1, 2026) ----
   A walk's pictures taken within BEEN_NEAR metres of a place on the Atlas are noticed, and the place's page and the walk's card
   offer to mark it Visited. Nothing is marked until the reader taps: a picture from across the street is not a visit to some
   other building on the same block. Places already Visited or Filmed, and the reader's own pins, are not offered. */
const BEEN_NEAR=60;
function beenNear(l){ const out=new Map(); if(!l||l===rec) return [];
  const P=(l.media||[]).filter(m=>m.k==='i').map(m=>mPos(l,m)).filter(Boolean); if(!P.length) return [];
  const la0=Math.min(...P.map(p=>p[0]))-0.001, la1=Math.max(...P.map(p=>p[0]))+0.001, lo0=Math.min(...P.map(p=>p[1]))-0.002, lo1=Math.max(...P.map(p=>p[1]))+0.002;
  sites().forEach(s=>{ if(s.mine) return; const my=U.status[s.id]; if(my==='visited'||my==='filmed') return; const q=pos(s); if(q.lat<la0||q.lat>la1||q.lon<lo0||q.lon>lo1) return;
    const n=P.filter(p=>hav(q.lat,q.lon,p[0],p[1])*1609.34<=BEEN_NEAR).length; if(n) out.set(s.id,{s:s,n:n}); });
  return [...out.values()].sort((a,b)=>b.n-a.n); }
function beenYes(s){ dlog('been',s.id+' marked Visited from the offer'); U.status[s.id]='visited'; save(); syncMarkers(); banner('Marked Visited: '+s.name+'.',false,3000);
  if(shownLog){ const l=logById(shownLog); if(l) showLog(l,false); } }   /* the walk on the map is drawn again, so this place's ring goes */
/* how close a walk's track came to a place, in metres, when within BEEN_NEAR; null otherwise */
function beenPass(l,s){ if(!l||l===rec||!l.pts||!l.pts.length) return null; const q=pos(s); let best=Infinity;
  for(const p of l.pts){ if(Math.abs(p[0]-q.lat)>0.0008||Math.abs(p[1]-q.lon)>0.0012) continue; const m=hav(q.lat,q.lon,p[0],p[1])*1609.34; if(m<best) best=m; }
  return best<=BEEN_NEAR?best:null; }
/* The places a finished walk passed (its track within BEEN_NEAR, or a picture taken near) that the filters show and that are not marked
   Visited or Filmed. With the walk on the map each gets an amber ring (showLog), so nobody has to open every pin to find the offer
   (the owner, December 5, 2026: "highlight the pins that you've been near ... I had to actually tap on it to check"). */
function beenPassed(l){ if(!l||l===rec||!l.pts||!l.pts.length) return []; let a=90,b=-90,c=180,d=-180; l.pts.forEach(p=>{ if(p[0]<a) a=p[0]; if(p[0]>b) b=p[0]; if(p[1]<c) c=p[1]; if(p[1]>d) d=p[1]; });
  const near=new Set(beenNear(l).map(o=>o.s.id)), out=[];
  (visible||[]).forEach(s=>{ if(s.mine) return; const my=U.status[s.id]; if(my==='visited'||my==='filmed') return; const q=pos(s); if(q.lat<a-0.0008||q.lat>b+0.0008||q.lon<c-0.0012||q.lon>d+0.0012) return;
    const by=beenPass(l,s); if(by!=null||near.has(s.id)) out.push({s:s,m:by}); });
  return out; }
const beenDay=l=>{ const d=new Date(l.t0*1000); return d.toLocaleDateString('en-US',d.getFullYear()===new Date().getFullYear()?{month:'long',day:'numeric'}:{month:'long',day:'numeric',year:'numeric'}); };
/* On a place's page: the newest walk that took a picture near it or passed close to it, named with its day (the owner, December 5, 2026:
   his walk went 25 m from a pin, its nearest picture was 150 m off, and the offer named a walk three weeks old, the only one with a picture
   near). A walk's own card still lists only places with a picture (beenNear), or a walk through a town would list the town. */
function beenOffer(s){ if(s.mine) return null; const my=U.status[s.id]; if(my==='visited'||my==='filmed') return null;
  const yes=()=>el('button',{class:'btn sm',id:'been-yes',type:'button',onclick:()=>{ beenYes(s); renderDetail(s); }},'Yes, mark it Visited');
  for(const l of (U.logs||[]).filter(x=>!x.loose).sort((a,b)=>(b.t0||0)-(a.t0||0))){ const o=beenNear(l).find(x=>x.s.id===s.id), by=o?null:beenPass(l,s); if(!o&&by==null) continue;
    return el('p',{class:'snote been',id:'been-offer',style:'display:block'},(o?'You took '+o.n+' picture'+(o.n===1?'':'s')+' near here on the walk "'+l.name+'" ('+beenDay(l)+').':'Your walk "'+l.name+'" ('+beenDay(l)+') passed about '+nmDist(by/1609.344)+' from here.')+' Been here? ',yes()); }
  return null; }
function photoPinBox(s,l){ const ph=pinPhotos(l,s.id), box=el('div',{id:'phpin'}), again=x=>{ saveNow(); HAY.delete(s.id); refresh(); const y=byId((x||s).id); if(y) select(y,null); else deselect(); };
  if(s.mv&&!U.moved[s.id]) box.append(el('div',{class:'phmove'},el('p',{class:'snote',style:'display:block',text:l.loose&&ph[0]&&ph[0].la==null?'The photo did not say where it was taken, so this pin is only where the map was looking. Move it onto the building.':'This pin is where you stood to take the picture'+(ph.length>1?'s':'')+'. Move it onto the building.'}),
    el('div',{class:'row'},map?el('button',{class:'btn sm pri',id:'ph-move',type:'button',onclick:()=>{ const m=markers.get(s.id); if(m){ m.dragging.enable(); banner('Drag the pin onto the building, then let go.',false,6000); } }},'Move the pin'):null,
      el('button',{class:'btn sm',id:'ph-here',type:'button',onclick:()=>{ s.mv=0; s.prec='exact'; again(); }},'It is right here'))));
  if(s.auto){ const nm=el('input',{type:'text',id:'ph-name',placeholder:'Name, if you know it',maxLength:80,autocomplete:'off','aria-label':'Name of this place'}), q=el('div',{id:'ph-quick',class:'row',style:'margin-top:6px'});
    /* Odd find too (the owner, November 29, 2026: "a good way to list like statues outside a building"): it is a kind, not a state,
       so it files the pin under curiosities and leaves it Standing, as the same tap does on a new place (quickAdd). More details
       has its own line under the four, so the row a cold thumb aims at holds only the answers. */
    QWHAT.forEach(w=>q.append(el('button',{class:'btn sm',type:'button','data-st':w[0],onclick:()=>{ if(nm.value.trim()) s.name=nm.value.trim(); if(w[0]==='curio'){ s.cat='curio'; s.st='standing'; } else s.st=w[0]; s.auto=0; again(); banner('Saved: '+s.name+'.',false,3000); }},w[1])));
    box.append(el('p',{class:'snote',style:'display:block;margin-top:8px',text:'What is it? A name and one tap are enough.'}),nm,q,
      el('div',{class:'row',style:'margin-top:6px'},el('button',{class:'btn sm',id:'ph-more',type:'button',onclick:()=>openForm(s)},'More details'))); }
  const strip=el('div',{class:'phs'}); ph.forEach((m,i)=>{ if(i) strip.append(el('button',{class:'phsplit',type:'button','data-i':String(i),title:'Split here: this picture and the ones after it get a pin of their own','aria-label':'Split here',onclick:()=>{ const o=photoPinNew(l,m); handLog('split',l,ph.slice(i),ph[0],m,s.id,o.id); ph.slice(i).forEach(x=>{ x.pp=o.id; }); again(); banner('Split: the later picture'+(ph.length-i>1?'s have':' has')+' a pin of '+(ph.length-i>1?'their':'its')+' own.',false,4000); }},'\u2702',el('span',{class:'phsplit-w',text:'Split'}))); strip.append(thumbBtn(l,m)); });
  box.append(el('p',{class:'snote',style:'display:block;margin-top:8px',text:l.loose?(ph.some(m=>m.w)?'Kept from a walk you deleted. Tap a picture to open it.':'Made from a photo added from the phone, not from a walk. Tap it to open the photo.'):ph.length+' picture'+(ph.length===1?'':'s')+' from your field log "'+l.name+'".'+(ph.length>1?' The scissors between two pictures split neighbours onto their own pin.':'')}),strip);
  if(l.loose) return box;      /* no walk to show and no pin before it to join */
  const t0=ph.length?ph[0].t:0, before=pinsOf(l).filter(x=>x.id!==s.id).map(x=>({x:x,t:(pinPhotos(l,x.id)[0]||{}).t||0})).filter(o=>o.t&&o.t<t0).sort((a,b)=>b.t-a.t)[0];
  box.append(el('div',{class:'row',style:'margin-top:6px'},before?el('button',{class:'btn sm',id:'ph-join',type:'button',title:'These pictures go onto the pin made just before this one, and this pin is taken away',onclick:()=>{ handLog('joined',l,ph,pinPhotos(l,before.x.id)[0],ph[0],s.id,before.x.id); ph.forEach(x=>{ x.pp=before.x.id; }); U.custom=U.custom.filter(x=>x.id!==s.id); delete U.moved[s.id]; again(before.x); banner('Joined with '+before.x.name+'.',false,4000); }},'Join with the pin before'):null,
    map?el('button',{class:'btn sm',type:'button',onclick:()=>{ showLog(l,true); }},'Show the walk on the map'):null));
  return box; }
/* A split or a join the reader makes by hand is the best record of what the grouping rule got wrong (the owner, December 5, 2026:
   pictures "jumping to the next one"): the diary says which pictures, from which pin to which, and the metres the rule had seen. */
function handLog(what,l,moved,a,b,from,to){ const pa=a&&mPos(l,a), pb=b&&mPos(l,b), far=pa&&pb?Math.round(hav(pa[0],pa[1],pb[0],pb[1])*1609.34):null;
  dlog('hand',what+': '+moved.map(x=>x.n).slice(0,6).join(', ')+(moved.length>6?' and '+(moved.length-6)+' more':'')+' from pin '+from+' to pin '+to+(far==null?'':'; '+far+' m between '+(what==='split'?'the pin\u2019s first picture and the first one split off':'the first pictures of the two pins'))+', limit '+PHOTO_NEAR+' m'); }
function mediaStrip(l,list){ const d=el('div',{class:'phs'}); list.forEach(m=>d.append(thumbBtn(l,m))); return d; }
/* ---- the viewer: one photo or video of a walk, and arrows through the rest ----
   A card that takes the list's place beside or under the map, not a bubble hung on each picture's spot (the owner, December 5,
   2026: flicking through "was kind of jumping around. I had to like move my finger to tap the square"). The map stays whole
   and shows where each one was shot. The arrows are the card's last row and the card fills the panel, so they never move,
   whatever the picture's shape or the lines above it; at either end an arrow is greyed out, not taken away. With the map on
   Full, where the panel is a strip, the card sits over the bottom of the map instead. A ring on the map marks where this one was shot. A tap on the picture shows it over the whole screen
   (mediaFull; December 1, 2026), where the arrows stay put as well. */
let mview=null;      /* {el, ring, l, m} while the viewer is open */
function closeMedia(){ const f=document.getElementById('mfull'); if(f) f.remove(); if(!mview) return; try{ mview.el.remove(); }catch(e){} if(mview.ring&&map) map.removeLayer(mview.ring); mview=null; }
function mediaNav(all,ix,to,close){ const b=(c,lab,ch,on,fn)=>{ const x=el('button',{class:c,type:'button','aria-label':lab,onclick:fn},ch); if(!on) x.disabled=true; return x; };
  return el('div',{class:'mbar'},b('mnav prev','The one before','‹',ix>0,()=>to(-1)),el('span',{class:'mcount',text:(ix+1)+' of '+all.length}),b('mnav next','The next one','›',ix<all.length-1,()=>to(1)),b('mclose','Close','✕',true,close)); }
function mediaSwipe(node,to,tap){ let x0=null,y0=0; node.addEventListener('pointerdown',e=>{ if(e.target.closest('button,select,label')) return; x0=e.clientX; y0=e.clientY; });
  node.addEventListener('pointerup',e=>{ if(x0==null) return; const dx=e.clientX-x0, dy=e.clientY-y0; x0=null; if(Math.abs(dx)>=45) to(dx<0?1:-1); else if(tap&&Math.abs(dx)<10&&Math.abs(dy)<10) tap(); }); node.addEventListener('pointercancel',()=>{ x0=null; }); }
/* the picture over the whole screen, inside the app. A tap on it, or the cross, comes back to the card. */
function mediaFull(l,m){ const old=document.getElementById('mfull'); if(old) old.remove(); else dlog('viewer','full screen '+m.n);
  const all=(l.media||[]).slice().sort((a,b)=>a.t-b.t), ix=all.indexOf(m), im=el('img',{alt:'',draggable:'false'}), f=el('div',{id:'mfull'},im);
  thumb(m,640).then(d=>{ if(!im.getAttribute('src')) im.src=d; },()=>{}); thumb(m,1600).then(d=>{ im.src=d; },()=>{});
  f.append(mediaNav(all,ix,d=>{ const n=all[ix+d]; if(n) goMedia(l,n); },()=>f.remove()));
  mediaSwipe(f,d=>{ const n=all[ix+d]; if(n) goMedia(l,n); },()=>f.remove()); document.body.appendChild(f); }
function goMedia(l,m){ if(l.loose){ AT.call('openMedia',{id:m.id,kind:m.k==='v'?'video':'image'}).catch(e=>banner((e&&e.message)||'Could not open it.',true,6000)); return; }      /* a photo with no walk: the phone shows it */
  if(!map) return; if(rec!==l&&shownLog!==l.id){ showLog(l,false); if(view==='log') renderLog(); }
  const wasFull=!!document.getElementById('mfull'); closeMedia();
  const tm=new Date(m.t*1000).toLocaleTimeString([],{hour12:H12(),hour:'numeric',minute:'2-digit',second:'2-digit'}), box=el('div',{class:'ctx mpop'});
  /* everything shot on the walk in the order it was shot, with where each one was (the owner, November 28, 2026: "arrows on top of the
     photos", and a swipe) */
  const all=(l.media||[]).slice().sort((a,b)=>a.t-b.t), ix=all.indexOf(m), to=d=>{ const n=all[ix+d]; if(n) goMedia(l,n); };
  const side=document.getElementById('side'), app=document.getElementById('app'), onmap=!side||(app&&app.classList.contains('mapbig'))||side.offsetHeight<260;
  const ph=Math.max(96,Math.min(240,Math.round(map.getSize().y*0.32)));      /* over the map the picture's box is one height all through a walk, so the card does not jump either */
  const im=el('img',{alt:'',draggable:'false'}), sw=el('div',Object.assign({class:'mswipe'},onmap?{style:'height:'+ph+'px'}:{}),im); box.append(sw); thumb(m,640).then(d=>{ im.src=d; },()=>{ im.remove(); sw.classList.add('noimg'); });
  mediaSwipe(sw,to,()=>{ if(im.isConnected) mediaFull(l,m); });
  if(m.k==='v'){ const n=vids(l).indexOf(m)+1; box.append(el('b',{text:'Video '+n+' · '+hms(m.d)+' long'}),el('span',{class:'mx',text:m.n}),el('span',{class:'mx',text:'Starts '+hms(m.t-l.t0)+' into the log · '+tm}));
    const inside=l.notes.filter(x=>x.t>=m.t&&x.t<=m.t+m.d); if(inside.length) box.append(el('span',{class:'mx',text:'Notes in it: '+inside.map(x=>hms(x.t-m.t)+' '+x.x).join(' · ')})); }
  else { const c=clipAt(l,m.t); box.append(el('b',{text:'Photo · '+tm}),el('span',{class:'mx',text:m.n+' · '+hms(m.t-l.t0)+' into the log'+(c?' · video '+c.n+' at '+hms(c.at):'')})); }
  const row=el('div',{class:'row'});
  if(NATIVE&&!m.x) row.append(el('button',{class:'btn sm',type:'button',onclick:()=>AT.call('openMedia',{id:m.id,kind:m.k==='v'?'video':'image'}).catch(e=>banner((e&&e.message)||'Could not open it.',true,6000))},m.k==='v'?'Play the video':'Open the photo'));
  /* a picture that sits on a pin: the way to its pin, whose card has the name, the move and the menu (the owner's walk, December 1,
     2026: "I didn't get the menu I was expecting"). One with no pin, and not a note's: the offer to make it one. */
  if(m.k==='i'){ const s=m.pp&&byId(m.pp), tw=m.pp&&!s&&twins().get(m.pp), pub=tw&&BASE.find(q=>q.id===tw);
    if(s) row.append(el('button',{class:'btn sm',id:'mv-pin',type:'button',onclick:()=>{ closeMedia(); select(s,null); }},s.auto?'Its pin':'Its pin: '+String(s.name).slice(0,28)));
    else if(pub) row.append(el('button',{class:'btn sm',id:'mv-twin',type:'button',title:'Your own pin for this photo stepped aside when the public Atlas got the place. Its page can show your copy again.',onclick:()=>{ closeMedia(); select(pub,null); }},'The Atlas has this place: '+String(pub.name).slice(0,24)));      /* its pin is there, stepped aside for the public place: never the offer to make another */
    else if(l!==rec&&!l.imp&&mPos(l,m)&&!l.notes.some(n=>n.t===m.nt)) row.append(el('button',{class:'btn sm',id:'mv-mkpin',type:'button',onclick:()=>{ const o=photoPinNew(l,m); dlog('hand','pin made by hand for '+m.n+', which had none'); m.pp=o.id; saveNow(); refresh(); closeMedia(); if(shownLog===l.id) showLog(l,false); const y=byId(o.id); if(y) select(y,null); }},'Make a pin here'));
    { const to=s||pub, was=(U.sentMv||{})[m.id];      /* sent already: the card says so and what came of it, and offers no second send */
      if(was) row.append(el('span',{id:'mv-sent',class:'mvsent'},'Sent to the Atlas '+sentDay(was.d)+(was.h?' \u00b7 '+phSaidOne(was.h):'')));
      else if(to&&NATIVE&&!m.x&&SHARE.photo&&navigator.onLine!==false) row.append(mvSend(m,to)); } }
  if(row.childNodes.length) box.append(row);
  if(m.k==='i'&&l.notes.length){ const sl=el('select',{'aria-label':'Attach this photo to a note'},el('option',{value:''},'Not attached to a note')); l.notes.forEach((x,i)=>sl.append(el('option',{value:String(x.t)},(i+1)+'. '+x.x)));
    sl.value=l.notes.some(x=>x.t===m.nt)?String(m.nt):''; sl.addEventListener('change',()=>{ if(sl.value) m.nt=+sl.value; else delete m.nt; m.fx=1; saveNow(); closeMedia(); if(shownLog===l.id) showLog(l,false); if(view==='log') renderLog(); });
    box.append(el('label',{class:'mx'},'Belongs to ',sl)); }
  const v=el('div',{id:'mview',class:onmap?'onmap':'inside'},box,mediaNav(all,ix,to,closeMedia)); (onmap?map.getContainer():side).appendChild(v);
  dlog('viewer',(ix+1)+' of '+all.length+' '+m.n+(onmap?', card over the map':', card in the panel')+(m.pp&&byId(m.pp)?', on a pin':'')+(mPos(l,m)?'':', no place known for it'));
  try{ L.DomEvent.disableClickPropagation(v); L.DomEvent.disableScrollPropagation(v); }catch(e){}
  const at=mPos(l,m)||map.getCenter(), sz=map.getSize(), cover=onmap?v.offsetHeight:0, free=sz.y-cover;      /* over the map, the map shows above the card: the spot is kept in that strip */
  let ring=null; if(mPos(l,m)) ring=L.marker(at,{interactive:false,keyboard:false,zIndexOffset:500,icon:L.divIcon({className:'mhere',html:'',iconSize:[34,34],iconAnchor:[17,17]})}).addTo(map);
  mview={el:v,ring:ring,l:l,m:m};
  const seg=(m.k==='v'&&!stayAt(l,m.t))?ptsOf(l).filter(p=>p[2]>=m.t&&p[2]<=m.t+m.d).map(p=>[p[0],p[1]]):[];
  if(seg.length>1) map.fitBounds(L.latLngBounds(seg),{paddingTopLeft:[24,24],paddingBottomRight:[24,cover+24],maxZoom:18,animate:false});      /* a video filmed walking: the whole stretch, clear of the card */
  else if(mPos(l,m)){ if(map.getZoom()<15) map.setView(at,17,{animate:false});
    const p=map.latLngToContainerPoint(at);      /* flicking through must not throw the map about: it moves only to bring the spot into view */
    if(p.x<24||p.x>sz.x-24||p.y<24||p.y>free-24) map.panBy([p.x-sz.x/2,p.y-Math.max(40,free/2)],{animate:false}); }
  if(wasFull) mediaFull(l,m); }
function hideLog(keep){ shownLayers.forEach(x=>map&&map.removeLayer(x)); shownLayers=[]; shownLog=null; if(!keep) closeMedia(); }
function showLog(l,fit){ hideLog(true); if(mview&&mview.l!==l) closeMedia(); if(!map) return; shownLog=l.id; const ll2=ptsOf(l).map(p=>[p[0],p[1]]);
  if(ll2.length>1) shownLayers.push(L.polyline(ll2,{color:'#ffffff',weight:6,opacity:0.8,interactive:false}).addTo(map),L.polyline(ll2,{color:pref('trk'),weight:3.5,opacity:0.95,interactive:false}).addTo(map));
  /* an amber ring round each place the walk passed that is not marked Visited: a tap goes through it to the pin, whose page makes the offer */
  { const P=beenPassed(l); P.forEach(o=>{ const q=pos(o.s); shownLayers.push(L.circleMarker([q.lat,q.lon],{radius:17,color:'#f59e0b',weight:3,dashArray:'5 4',fill:false,className:'beenring',interactive:false}).addTo(map)); });
    if(P.length) dlog('been',l.name+': '+P.length+' place'+(P.length===1?'':'s')+' ringed as passed and not marked Visited: '+P.slice(0,8).map(o=>o.s.id).join(', ')+(P.length>8?' and more':'')); }
  /* a stay: one dot, and under it one label a thumb can hit: how long, and how much was shot there. It opens the viewer at the first of
     them. Nothing shot during a stay is set out on the map: a grid of dots and badges round the building said nothing and could not be tapped. */
  staysOf(l).forEach(x=>{ const mins=Math.round((x.t1-x.t0)/60), here=(l.media||[]).filter(m=>stayAt(l,m.t)===x).sort((a,b)=>a.t-b.t), np=here.filter(m=>m.k==='i').length, nv=here.length-np;
    shownLayers.push(L.circleMarker([x.la,x.lo],{radius:8,color:pref('trk'),weight:3.5,fillColor:'#ffffff',fillOpacity:1,interactive:false}).addTo(map));
    if(mins<5&&!here.length) return; const txt=['here '+fmtMin(mins),np?np+' photo'+(np===1?'':'s'):'',nv?nv+' video'+(nv===1?'':'s'):''].filter(Boolean).join(' \u00b7 ');
    const k=L.marker([x.la,x.lo],{interactive:!!here.length,keyboard:false,zIndexOffset:here.length?300:-300,icon:L.divIcon({className:'staylab'+(here.length?' tap':''),html:'<span>'+txt+'</span>',iconSize:[0,0],iconAnchor:[0,0]})}); if(here.length) k.on('click',()=>goMedia(l,here[0])); shownLayers.push(k.addTo(map)); });
  vids(l).forEach((m,i)=>{ const x0=stayAt(l,m.t); if(x0&&x0===stayAt(l,m.t+m.d)) return;      /* filmed during a stay: it is counted on the stay's label */
    const seg=ptsOf(l).filter(p=>p[2]>=m.t&&p[2]<=m.t+m.d).map(p=>[p[0],p[1]]), a=trackPos(l,Math.max(m.t,l.t0)), b=trackPos(l,Math.min(m.t+m.d,l.t1||m.t+m.d)); if(a) seg.unshift(a); if(b) seg.push(b);
    if(seg.length>1) shownLayers.push(L.polyline(seg,{color:'#f5a524',weight:13,opacity:0.75,interactive:false}).addTo(map).bringToBack());   /* the stretch walked while filming */
    /* no numbered badge: he starts and stops filming often, and the badges buried the map. The video is in the viewer and in the log's list. */ });
  loosePhotos(l).forEach(m=>{ if(stayAt(l,m.t)||m.la==null) return; const pin=m.pp&&byId(m.pp); if(pin&&!spotHid(pin)) return;      /* it sits on a pin, and the pin is the thing to tap: no dot of its own (December 5, 2026) */
    const k=L.marker([m.la,m.lo],{keyboard:false,zIndexOffset:-200,icon:L.divIcon({className:'phpin',html:'',iconSize:[28,28],iconAnchor:[14,14]})}); k.on('click',()=>goMedia(l,m)); shownLayers.push(k.addTo(map)); });      /* out on the track a photo keeps its dot where it was taken, a thumb wide */
  l.notes.forEach(n=>{ if(n.la!=null){ shownLayers.push(noteMark(n,l).addTo(map)); ll2.push([n.la,n.lo]); } });
  if(fit&&ll2.length) map.fitBounds(L.latLngBounds(ll2).pad(0.25),{maxZoom:18}); }
function syncRec(){ const bar=$('#recbar'); if(!bar) return; clearInterval(recTick);
  if(!rec){ bar.hidden=true; $('#rec-form').hidden=true; return; }
  bar.hidden=false; const upd=()=>{ const lv=document.getElementById('log-live'); if(rec&&lv) lv.textContent=logSummary(rec); if(rec) $('#rec-t').textContent=hms(Date.now()/1000-rec.t0)+' · '+fmtMi(trackMi(rec.pts),2)+(rec.notes.length?' · '+rec.notes.length+(rec.notes.length===1?' note':' notes'):''); };
  upd(); recTick=setInterval(upd,1000); }
function gpx(l){ const esc=s=>String(s).replace(/[<>&"]/g,c=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;'})[c]), iso=t=>new Date(t*1000).toISOString();
  return '<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Lost &amp; Hidden Atlas" xmlns="http://www.topografix.com/GPX/1/1">\n<metadata><name>'+esc(l.name)+'</name><time>'+iso(l.t0)+'</time></metadata>\n'+
    l.notes.filter(n=>n.la!=null).map(n=>'<wpt lat="'+n.la+'" lon="'+n.lo+'"><time>'+iso(n.t)+'</time><name>'+esc(n.x)+'</name></wpt>\n').join('')+
    '<trk><name>'+esc(l.name)+'</name><trkseg>\n'+ptsOf(l).map(p=>'<trkpt lat="'+p[0]+'" lon="'+p[1]+'"><time>'+iso(p[2])+'</time></trkpt>\n').join('')+'</trkseg></trk>\n</gpx>\n'; }
function notesText(l){ const tm=t=>new Date(t*1000).toLocaleTimeString([],{hour12:H12(),hour:'numeric',minute:'2-digit',second:'2-digit'});
  return l.name+'\nStarted '+new Date(l.t0*1000).toLocaleString([],{hour12:H12()})+' · '+logSummary(l)+'\n\n'+(l.notes.length?l.notes.map(n=>hms(n.t-l.t0)+'  '+tm(n.t)+'  '+n.x+(n.la!=null?'  ('+n.la+', '+n.lo+')':'')+(c=>c?'  [video '+c.n+' at '+hms(c.at)+']':'')(clipAt(l,n.t))+(p=>p.length?'  [photos: '+p.map(m=>m.n).join(', ')+']':'')(photosOf(l,n))).join('\n'):'No notes.')+'\n'+
    (vids(l).length?'\nVideos\n'+vids(l).map((m,i)=>(i+1)+'  '+m.n+'  starts '+hms(m.t-l.t0)+' into the log ('+tm(m.t)+'), '+hms(m.d)+' long').join('\n')+'\n':'')+
    (loosePhotos(l).length?'\nPhotos not attached to a note\n'+loosePhotos(l).map(m=>hms(m.t-l.t0)+'  '+tm(m.t)+'  '+m.n+(m.la!=null?'  ('+m.la+', '+m.lo+')':'')+(c=>c?'  [video '+c.n+' at '+hms(c.at)+']':'')(clipAt(l,m.t))).join('\n')+'\n':''); }
/* A walk as one file another person can open in the Atlas: track, notes, where each video ran, and small previews of the photos. */
/* For sharing: the walk with its first and last stretch cut off (Settings, "Trim the ends"), so a file does not show where it began. null = too short to trim. */
function trimmed(l){ const cut=+pref('trim')||0, p=ptsOf(l); if(p!==l.pts) l=Object.assign({},l,{pts:p}); if(!cut||l.imp||p.length<2) return l;
  let a=-1,b=-1,d=0; for(let i=1;i<p.length;i++){ d+=hav(p[i-1][0],p[i-1][1],p[i][0],p[i][1])*1609.34; if(d>=cut){ a=i; break; } }
  d=0; for(let i=p.length-2;i>=0;i--){ d+=hav(p[i+1][0],p[i+1][1],p[i][0],p[i][1])*1609.34; if(d>=cut){ b=i; break; } }
  if(a<0||b<0||b-a<2) return null; const ta=p[a][2], tb=p[b][2];
  return Object.assign({},l,{pts:p.slice(a,b+1),t0:ta,t1:tb,notes:l.notes.filter(n=>n.t>=ta&&n.t<=tb),media:(l.media||[]).filter(m=>m.t>=ta&&m.t+(m.d||0)<=tb)}); }
const TOOSHORT='This walk is shorter than the ends you asked to trim, so nothing was shared. Change "Trim the ends" in Settings to share it.';
function walkFile(l){ const o={atlas:'walk',v:1,name:l.name,t0:l.t0,t1:l.t1,pts:l.pts,notes:l.notes.map(n=>{ const c={t:n.t,x:n.x}; if(n.la!=null){ c.la=n.la; c.lo=n.lo; } return c; }),media:[]};
  return Promise.all((l.media||[]).map((m,i)=>{ const c={k:m.k,n:m.n,t:m.t}; if(m.la!=null){ c.la=m.la; c.lo=m.lo; } if(m.d!=null) c.d=m.d; if(m.nt!=null) c.nt=m.nt;
    return i<80&&pref('previews')?thumb(m,400).then(d=>{ c.th=d; return c; },()=>c):c; })).then(ms=>{ o.media=ms; return JSON.stringify(o); }); }
function readWalk(text,fileName){ const num=x=>typeof x==='number'&&isFinite(x), id='log'+Date.now().toString(36);
  if(/^\s*</.test(text)){ /* a GPX file from any app */
    const d=new DOMParser().parseFromString(text,'application/xml'); if(d.querySelector('parsererror')) throw new Error('That GPX file could not be read.');
    const sec=e=>{ const t=e.querySelector('time'), v=t?Date.parse(t.textContent):NaN; return isFinite(v)?Math.round(v/1000):null; }, ll=e=>[+(+e.getAttribute('lat')).toFixed(6),+(+e.getAttribute('lon')).toFixed(6)];
    let pts=[...d.querySelectorAll('trkpt,rtept')].map(e=>{ const p=ll(e); return [p[0],p[1],sec(e)]; }).filter(p=>num(p[0])&&num(p[1]));
    const base=(pts.find(p=>p[2]!=null)||[0,0,Math.round(Date.now()/1000)])[2]; pts=pts.map((p,i)=>[p[0],p[1],p[2]!=null?p[2]:base+i*2]);
    const notes=[...d.querySelectorAll('wpt')].map((e,i)=>{ const p=ll(e), nm=e.querySelector('name'); return {t:sec(e)!=null?sec(e):base+i,x:(nm&&nm.textContent.trim())||'Waypoint '+(i+1),la:+p[0].toFixed(5),lo:+p[1].toFixed(5)}; }).filter(n=>num(n.la)&&num(n.lo)).sort((a,b)=>a.t-b.t);
    if(!pts.length&&!notes.length) throw new Error('That GPX file has no track or waypoints in it.');
    const nm=d.querySelector('metadata > name, trk > name'); return {id:id,name:((nm&&nm.textContent.trim())||fileName.replace(/\.gpx$/i,'')||'GPX track')+' (opened)',site:null,t0:pts.length?pts[0][2]:notes[0].t,t1:pts.length?pts[pts.length-1][2]:notes[notes.length-1].t,pts:pts,notes:notes,imp:1}; }
  let j; try{ j=JSON.parse(text); }catch(e){ throw new Error('That file is not a shared walk or a GPX track.'); }
  if(j&&'status' in j&&'logs' in j) throw new Error('That is a full Atlas backup. Restore it under Guide, "Your data and backups".');
  if(!j||j.atlas!=='walk'||!Array.isArray(j.pts)||!Array.isArray(j.notes)) throw new Error('That file is not a shared walk or a GPX track.');
  const pts=j.pts.filter(p=>Array.isArray(p)&&num(p[0])&&num(p[1])&&num(p[2])).slice(0,60000).map(p=>[p[0],p[1],p[2]]);
  const notes=j.notes.filter(n=>n&&num(n.t)&&typeof n.x==='string').slice(0,2000).map(n=>{ const c={t:n.t,x:n.x.slice(0,300)}; if(num(n.la)&&num(n.lo)){ c.la=n.la; c.lo=n.lo; } return c; });
  const media=(Array.isArray(j.media)?j.media:[]).filter(m=>m&&(m.k==='i'||m.k==='v')&&num(m.t)).slice(0,500).map((m,i)=>{ const c={k:m.k,id:'x'+i,x:1,n:String(m.n||'').slice(0,120),t:m.t}; if(num(m.la)&&num(m.lo)){ c.la=m.la; c.lo=m.lo; } if(num(m.d)) c.d=m.d; else if(m.k==='v') c.d=0; if(num(m.nt)) c.nt=m.nt; if(typeof m.th==='string'&&/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+\/=]+$/.test(m.th)&&m.th.length<400000) c.th=m.th; return c; });
  if(!pts.length&&!notes.length) throw new Error('That walk is empty.');
  return {id:id,name:String(j.name||'Shared walk').slice(0,120)+' (shared)',site:null,t0:num(j.t0)?j.t0:(pts[0]||notes[0])[2]||notes[0].t,t1:num(j.t1)?j.t1:null,pts:pts,notes:notes,media:media,imp:1}; }
function openWalk(file){ const r=new FileReader(); r.onerror=()=>banner('That file could not be read.',true,6000);
  r.onload=()=>{ let l; try{ l=readWalk(String(r.result),file.name||''); }catch(e){ banner((e&&e.message)||'That file could not be opened.',true,9000); return; }
    if(!Array.isArray(U.logs)) U.logs=[]; U.logs.unshift(l);
    try{ localStorage.setItem(LS,JSON.stringify(U)); }catch(e){ if(l.media&&l.media.some(m=>m.th)){ l.media.forEach(m=>{ delete m.th; }); try{ localStorage.setItem(LS,JSON.stringify(U)); banner('Opened, but without photo previews: there was not enough room to keep them.',true,9000); }catch(e2){ U.logs.shift(); banner('There is not enough storage left to keep that walk.',true,9000); return; } } else { U.logs.shift(); banner('There is not enough storage left to keep that walk.',true,9000); return; } }
    showView('log'); showLog(l,true); renderLog(); banner('Opened "'+l.name+'": '+logSummary(l)+'.',false,6000); };
  r.readAsText(file); }
/* For editing footage: where each note and photo falls inside each video. */
function editSheet(l){ const tc=x=>{ x=Math.max(0,Math.round(x)); return [Math.floor(x/3600),Math.floor(x%3600/60),x%60].map(v=>String(v).padStart(2,'0')).join(':'); }, tm=t=>new Date(t*1000).toLocaleTimeString([],{hour12:H12(),hour:'numeric',minute:'2-digit',second:'2-digit'});
  const out=[l.name,'Edit sheet: the time inside each video where a note was written or a photo was taken.',''], used=new Set();
  vids(l).forEach((m,i)=>{ out.push('VIDEO '+(i+1)+'   '+m.n+'   started '+tm(m.t)+'   length '+tc(m.d));
    const rows=l.notes.filter(n=>n.t>=m.t&&n.t<=m.t+m.d).map(n=>[n.t,'NOTE ',n.x,n]).concat((l.media||[]).filter(p=>p.k==='i'&&p.t>=m.t&&p.t<=m.t+m.d).map(p=>[p.t,'PHOTO',p.n+((nn=>nn?'  (with "'+nn.x+'")':'')(l.notes.find(n=>n.t===p.nt))),p])).sort((a,b)=>a[0]-b[0]);
    rows.forEach(r=>{ used.add(r[3]); out.push('  '+tc(r[0]-m.t)+'   '+r[1]+'  '+r[2]); }); if(!rows.length) out.push('  (no notes or photos during this video)'); out.push(''); });
  const rest=l.notes.filter(n=>!used.has(n)).map(n=>[n.t,'NOTE ',n.x]).concat((l.media||[]).filter(p=>p.k==='i'&&!used.has(p)).map(p=>[p.t,'PHOTO',p.n])).sort((a,b)=>a[0]-b[0]);
  if(rest.length){ out.push('NOT DURING ANY VIDEO   (time into the walk, clock time)'); rest.forEach(r=>out.push('  '+tc(r[0]-l.t0)+'   '+tm(r[0])+'   '+r[1]+'  '+r[2])); out.push(''); }
  return out.join('\n'); }
/* ---------- episode kit ----------
   From one finished field log, everything needed to cut and publish a video about it:
     stops     the Atlas places the walk came to, in the order reached (kitStops)
     parts     the walk cut into "walking" and "at a stop", with the clips, photos and notes that fall in each (kitParts)
     chapters  draft YouTube chapters: where each stop starts if the clips are joined end to end, uncut (kitChapters)
     words     a description with what each place is, how to visit and the sources from its place record (kitDescription)
     picture   a 1920 x 1080 route map on the public-domain USGS base map (kitMap)
   Nothing is uploaded. The picture and the distance use the trimmed walk (Settings, "Trim the ends"), so they do not show where the car was. */
let kitOpen=null;
const KITSITE='https://mrroot3r.github.io/Lost-and-Hidden-Atlas/';
function kitStops(l){ const p=l.pts, out=[]; if(p.length<2) return out;
  let a=90,b=-90,c=180,d=-180; p.forEach(q=>{ if(q[0]<a)a=q[0]; if(q[0]>b)b=q[0]; if(q[1]<c)c=q[1]; if(q[1]>d)d=q[1]; });
  sites().forEach(s=>{ const q=pos(s); if(q.lat<a-0.006||q.lat>b+0.006||q.lon<c-0.008||q.lon>d+0.008) return;
    /* a visit starts when the track comes within reach of the pin and ends when it has gone half as far again; the longest visit is the stop */
    const reach=Math.min(250,Math.max(60,(PREC[s.prec]||PREC.site)[2])); let ins=false, v=null, best=null, near=1e9;
    p.forEach(k=>{ const m=hav(q.lat,q.lon,k[0],k[1])*1609.344; if(m<near) near=m;
      if(!ins&&m<=reach){ ins=true; v={t0:k[2],t1:k[2]}; if(!best) best=v; } else if(ins){ if(m>reach*1.5) ins=false; else { v.t1=k[2]; if(v.t1-v.t0>best.t1-best.t0) best=v; } } });
    if(best) out.push({s:s,t0:best.t0,t1:best.t1,m:Math.round(near),la:q.lat,lo:q.lon}); });
  return out.sort((x,y)=>x.t0-y.t0); }
function kitParts(l,stops){ const end=l.t1||(l.pts.length?l.pts[l.pts.length-1][2]:l.t0), parts=[]; let t=l.t0;
  stops.forEach((st,i)=>{ const nx=stops[i+1], a=Math.max(st.t0,t), b=Math.max(a,nx?Math.min(st.t1,nx.t0):st.t1);
    if(a>t) parts.push({k:'walk',t0:t,t1:a,name:'On the way to '+st.s.name}); parts.push({k:'stop',t0:a,t1:b,st:st,n:i+1,name:st.s.name}); t=b; });
  if(end>t||!parts.length) parts.push({k:'walk',t0:t,t1:Math.max(end,t),name:stops.length?'After '+stops[stops.length-1].s.name:'The walk'});
  const last=parts[parts.length-1], inP=(P,x)=>x>=P.t0&&(x<P.t1||(P===last&&x<=P.t1+120));
  parts.forEach(P=>{ P.notes=l.notes.filter(n=>inP(P,n.t)); P.photos=(l.media||[]).filter(m=>m.k==='i'&&inP(P,m.t));
    P.clips=vids(l).map((m,i)=>({n:i+1,v:m,a:Math.max(m.t,P.t0),b:Math.min(m.t+m.d,P.t1)})).filter(c=>c.b>c.a); });
  return parts; }
/* seconds into the footage, if every clip is laid end to end in the order it was shot; a moment between clips counts as the start of the next one */
function kitRun(l,t){ let run=0; const v=vids(l); for(let i=0;i<v.length;i++){ if(t<v[i].t) return run; if(t<=v[i].t+v[i].d) return run+(t-v[i].t); run+=v[i].d; } return null; }
function kitChapters(l,parts){ const v=vids(l), out=[]; if(!v.length) return out; const total=v.reduce((s,m)=>s+m.d,0);
  const add=(sec,name)=>{ if(sec==null||sec>total-10) return; const p=out[out.length-1]; if(p&&sec-p[0]<10) return; out.push([Math.round(sec),name]); };
  out.push([0,parts.length&&parts[0].k==='stop'&&parts[0].clips.length&&kitRun(l,parts[0].clips[0].a)<10?parts[0].name:'Setting out']);
  const stops=parts.filter(P=>P.k==='stop'&&P.clips.length);
  stops.forEach(P=>add(kitRun(l,P.clips[0].a),P.name));
  if(out.length<3){   /* too few stops to make chapters: use the notes as well */
    const all=out.concat(l.notes.filter(n=>clipAt(l,n.t)).map(n=>[Math.round(kitRun(l,n.t)),n.x])).sort((x,y)=>x[0]-y[0]); out.length=0;
    all.forEach(x=>{ const p=out[out.length-1]; if(x[0]>total-10&&out.length) return; if(p&&x[0]-p[0]<10) return; out.push(x); }); }
  return out; }
const kitChapText=ch=>ch.map(c=>hms(c[0])+' '+c[1]).join('\n');
function kitDescription(l,stops,ch){ const tl=trimmed(l)||l, out=[], first=x=>{ x=String(x||'').trim(); const m=/^.*?[.!?](?=\s|$)/.exec(x); return m?m[0]:x; };
  out.push(l.name.replace(/\s*·\s*[A-Z][a-z]{2} \d{1,2}$/,''),'');
  if(stops.length){ out.push(stops.length===1?'In this video:':'In this video, in the order we reached them:');
    stops.forEach(o=>{ const s=o.s; out.push('• '+s.name+(s.town?', '+s.town:'')+(s.years?' ('+s.years+')':'')+((s.hook||s.story)?': '+(s.hook||first(s.story)):'')); }); out.push(''); }
  if(ch.length>=3){ out.push('Chapters',kitChapText(ch),''); }
  out.push('On foot: '+fmtMi(trackMi(tl.pts),1)+' in '+fmtMin(Math.max(1,Math.round(((tl.t1||tl.t0)-tl.t0)/60)))+'.');
  const acc=stops.filter(o=>o.s.accn||ACC[o.s.acc]); if(acc.length){ out.push('','Before you go'); acc.forEach(o=>out.push(('• '+o.s.name+': '+(ACC[o.s.acc]||'')+(o.s.accn?(ACC[o.s.acc]?'. ':'')+first(o.s.accn):'')).replace(/[.\s]*$/,'.')+(o.s.hrs?' Hours: '+o.s.hrs.replace(/[.\s]*$/,'.'):''))); }
  const src=stops.filter(o=>Array.isArray(o.s.links)&&o.s.links.length); if(src.length){ out.push('','Sources and further reading'); src.forEach(o=>{ out.push(o.s.name+':'); o.s.links.forEach(k=>out.push('  '+k[0]+' '+k[1])); }); }
  if(String(pref('kitSign')||'').trim()) out.push('',String(pref('kitSign')).trim());
  out.push('','Route recorded with the Lost & Hidden Atlas: '+KITSITE+(stops.length?'#'+stops[0].s.id:''),'Route map: base map from USGS The National Map.');
  return out.join('\n'); }
/* the whole kit as one text file: clips, photos and notes grouped by place, then the chapters and the description */
function kitText(l){ const stops=kitStops(l), parts=kitParts(l,stops), ch=kitChapters(l,parts), tm=t=>new Date(t*1000).toLocaleTimeString([],{hour12:H12(),hour:'numeric',minute:'2-digit'});
  const out=['EPISODE KIT: '+l.name,new Date(l.t0*1000).toLocaleDateString([],{dateStyle:'long'})+' · '+logSummary(l),'','BY PLACE, IN THE ORDER WALKED','Times are h:mm:ss into the walk unless they say "in the clip".',''];
  parts.forEach(P=>{ if(P.k==='walk'&&!P.notes.length&&!P.photos.length&&!P.clips.length) return;
    out.push((P.k==='stop'?P.n+'. '+P.name.toUpperCase()+(P.st.s.town?', '+P.st.s.town:''):P.name.toUpperCase())+'   '+hms(P.t0-l.t0)+' to '+hms(P.t1-l.t0)+' ('+tm(P.t0)+')'+(P.k==='stop'?'   '+Math.max(1,Math.round((P.t1-P.t0)/60))+' min there, pin '+P.st.m+' m from the track':''));
    P.clips.forEach(c=>out.push('   VIDEO '+c.n+'  '+c.v.n+'   '+(c.a<=c.v.t&&c.b>=c.v.t+c.v.d?'all of it ('+hms(c.v.d)+')':hms(c.a-c.v.t)+' to '+hms(c.b-c.v.t)+' in the clip')));
    if(P.photos.length) out.push('   PHOTOS  '+P.photos.map(m=>m.n).join(', '));
    P.notes.forEach(n=>{ const c=clipAt(l,n.t); out.push('   NOTE  '+hms(n.t-l.t0)+'  '+n.x+(c?'   (video '+c.n+' at '+hms(c.at)+')':'')); }); out.push(''); });
  if(!stops.length) out.push('This walk did not come within reach of any place on the Atlas, so nothing is grouped by place.','');
  out.push('YOUTUBE CHAPTERS (DRAFT)',ch.length>=3?kitChapText(ch):vids(l).length?'Fewer than three chapters could be made from this walk; YouTube needs at least three.':'No video is matched to this walk yet, so there are no chapter times. Use "Find photos and video" in the app first.',
    ch.length>=3?'These assume every clip is joined end to end in the order shot, with nothing cut. Shift them to match your edit. YouTube needs the first at 0:00, at least three, each 10 seconds or longer.':'','','DESCRIPTION','',kitDescription(l,stops,ch));
  return out.join('\n'); }
/* ---- the route map picture ---- */
const KITMAP={topo:['Topo','https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}'],air:['Aerial','https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/tile/{z}/{y}/{x}']};
async function kitMap(l,style){ const tl=trimmed(l); if(!tl) throw new Error(TOOSHORT); const pts=tl.pts; if(pts.length<2) throw new Error('This walk has no track to draw.');
  const stops=kitStops(l), Wd=1920, Ht=1080, fl=714, fr=Wd-110, ft=110, fb=Ht-110, ox=(fl+fr)/2, oy=(ft+fb)/2, wx=(lo,z)=>(lo+180)/360*256*Math.pow(2,z), wy=(la,z)=>{ const s=Math.sin(rad(la)); return (0.5-Math.log((1+s)/(1-s))/(4*Math.PI))*256*Math.pow(2,z); };
  let a=90,b=-90,c=180,d=-180; const grow=(la,lo)=>{ if(la<a)a=la; if(la>b)b=la; if(lo<c)c=lo; if(lo>d)d=lo; }; pts.forEach(q=>grow(q[0],q[1])); stops.forEach(o=>grow(o.la,o.lo));
  /* the zoom that fits the walk in the frame, in fractions; tiles come from the whole zoom at or below it (the base map stops at 16) and are stretched */
  const w0=Math.max(1e-9,wx(d,0)-wx(c,0)), h0=Math.max(1e-9,wy(a,0)-wy(b,0)), zf=Math.min(17.5,Math.log2(Math.min((fr-fl)/w0,(fb-ft)/h0))), zt=Math.max(1,Math.min(16,Math.floor(zf+0.35))), k=Math.pow(2,zf-zt);
  const cx=(wx(c,zt)+wx(d,zt))/2, cy=(wy(a,zt)+wy(b,zt))/2, X=lo=>(wx(lo,zt)-cx)*k+ox, Y=la=>(wy(la,zt)-cy)*k+oy;
  const cv=document.createElement('canvas'); cv.width=Wd; cv.height=Ht; const g=cv.getContext('2d'); g.fillStyle='#e9e6dc'; g.fillRect(0,0,Wd,Ht);
  const x0=Math.floor((cx-ox/k)/256), x1=Math.floor((cx+(Wd-ox)/k)/256), y0=Math.floor((cy-oy/k)/256), y1=Math.floor((cy+(Ht-oy)/k)/256), n=Math.pow(2,zt), jobs=[]; let miss=0;
  for(let tx=x0;tx<=x1;tx++) for(let ty=y0;ty<=y1;ty++){ if(ty<0||ty>=n) continue; const u=KITMAP[style][1].replace('{z}',zt).replace('{y}',ty).replace('{x}',((tx%n)+n)%n);
    jobs.push(fetch(u).then(r=>{ if(!r.ok) throw 0; return r.blob(); }).then(bl=>createImageBitmap(bl)).then(im=>{ g.drawImage(im,Math.round((tx*256-cx)*k+ox),Math.round((ty*256-cy)*k+oy),Math.ceil(256*k)+1,Math.ceil(256*k)+1); }).catch(()=>{ miss++; })); }
  await Promise.all(jobs);
  if(style==='air'){ g.fillStyle='rgba(0,0,0,.18)'; g.fillRect(0,0,Wd,Ht); } else { g.fillStyle='rgba(255,255,255,.22)'; g.fillRect(0,0,Wd,Ht); }
  const path=()=>{ g.beginPath(); pts.forEach((q,i)=>{ const x=X(q[1]), y=Y(q[0]); if(i) g.lineTo(x,y); else g.moveTo(x,y); }); };
  g.lineJoin='round'; g.lineCap='round'; path(); g.strokeStyle='#fff'; g.lineWidth=13; g.stroke(); path(); g.strokeStyle=pref('trk'); g.lineWidth=7; g.stroke();
  const font=(px,wt)=>{ g.font=(wt||700)+' '+px+'px system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif'; };
  [pts[0],pts[pts.length-1]].forEach(q=>{ g.beginPath(); g.arc(X(q[1]),Y(q[0]),9,0,7); g.fillStyle='#fff'; g.fill(); g.lineWidth=4; g.strokeStyle='#111'; g.stroke(); });
  stops.forEach((o,i)=>{ const x=X(o.lo), y=Y(o.la); g.beginPath(); g.arc(x,y,25,0,7); g.fillStyle='#111'; g.fill(); g.lineWidth=5; g.strokeStyle='#fff'; g.stroke(); font(28); g.fillStyle='#fff'; g.textAlign='center'; g.textBaseline='middle'; g.fillText(String(i+1),x,y+1); });
  /* the panel: title, distance and time, numbered stops */
  g.textAlign='left'; g.textBaseline='alphabetic'; const title=l.name.replace(/\s*·\s*[A-Z][a-z]{2} \d{1,2}$/,''), fit=(t,px,wt,max)=>{ font(px,wt); if(g.measureText(t).width<=max) return t; while(t.length>4&&g.measureText(t+'…').width>max) t=t.slice(0,-1); return t.trim()+'…'; };
  const rows=stops.slice(0,9), pw=620, ph=118+rows.length*46+(stops.length>9?40:0)+(rows.length?14:0), px0=44, py0=44;
  g.fillStyle='rgba(255,255,255,.93)'; g.beginPath(); if(g.roundRect) g.roundRect(px0,py0,pw,ph,18); else g.rect(px0,py0,pw,ph); g.fill();
  g.fillStyle='#111'; g.fillText(fit(title,40,800,pw-56),px0+28,py0+58); font(27,500); g.fillStyle='#333'; g.fillText(fmtMi(trackMi(pts),1)+' on foot · '+fmtMin(Math.max(1,Math.round(((tl.t1||tl.t0)-tl.t0)/60))),px0+28,py0+98);
  rows.forEach((o,i)=>{ const y=py0+150+i*46; g.beginPath(); g.arc(px0+46,y-10,17,0,7); g.fillStyle='#111'; g.fill(); font(20); g.fillStyle='#fff'; g.textAlign='center'; g.fillText(String(i+1),px0+46,y-3); g.textAlign='left'; g.fillStyle='#111'; g.fillText(fit(o.s.name,28,600,pw-112),px0+76,y); });
  if(stops.length>9){ font(24,500); g.fillStyle='#333'; g.fillText('and '+(stops.length-9)+' more',px0+76,py0+150+9*46); }
  /* scale bar, north, credit */
  const mpp=156543.03392*Math.cos(rad((a+b)/2))/Math.pow(2,zf);   /* metres to one pixel of the picture */
  const bars=KM()?[[20,'20 m'],[50,'50 m'],[100,'100 m'],[200,'200 m'],[500,'500 m'],[1000,'1 km'],[2000,'2 km'],[5000,'5 km'],[10000,'10 km'],[20000,'20 km']]:[[30.48,'100 ft'],[60.96,'200 ft'],[152.4,'500 ft'],[304.8,'1,000 ft'],[402.336,'¼ mi'],[804.672,'½ mi'],[1609.344,'1 mi'],[3218.688,'2 mi'],[8046.72,'5 mi'],[16093.44,'10 mi']];
  const bar=bars.filter(o=>o[0]/mpp<=300).pop()||bars[0], len=bar[0]/mpp, lab=bar[1], sx=44, sy=Ht-52;
  g.fillStyle='rgba(255,255,255,.93)'; g.fillRect(sx-12,sy-44,len+24,66); g.strokeStyle='#111'; g.lineWidth=5; g.beginPath(); g.moveTo(sx,sy-10); g.lineTo(sx,sy+4); g.lineTo(sx+len,sy+4); g.lineTo(sx+len,sy-10); g.stroke(); font(24,600); g.fillStyle='#111'; g.fillText(lab,sx+8,sy-12);
  g.fillStyle='rgba(255,255,255,.93)'; g.beginPath(); g.arc(Wd-84,92,44,0,7); g.fill(); g.fillStyle='#111'; g.beginPath(); g.moveTo(Wd-84,58); g.lineTo(Wd-68,104); g.lineTo(Wd-84,94); g.lineTo(Wd-100,104); g.closePath(); g.fill(); font(22); g.textAlign='center'; g.fillText('N',Wd-84,128);
  const cr='Base map: USGS The National Map'; font(21,500); g.textAlign='right'; const cw=g.measureText(cr).width; g.fillStyle='rgba(255,255,255,.88)'; g.fillRect(Wd-cw-36,Ht-44,cw+36,44); g.fillStyle='#222'; g.fillText(cr,Wd-18,Ht-15);
  return {canvas:cv,miss:miss,tiles:jobs.length,stops:stops.length}; }
async function sendBlob(name,blob,btn){
  if(NATIVE){ const b64=await new Promise((res,rej)=>{ const r=new FileReader(); r.onload=()=>res(String(r.result).split(',')[1]||''); r.onerror=()=>rej(r.error); r.readAsDataURL(blob); }); await AT.call('share',{name:name,base64:b64,mime:blob.type}); return; }
  try{ const f=new File([blob],name,{type:blob.type}); if(navigator.canShare&&navigator.canShare({files:[f]})&&/Android|iPhone|iPad/.test(navigator.userAgent)){ await navigator.share({files:[f],title:name}); return; } }catch(e){ if(e&&e.name==='AbortError') return; }
  const a=el('a',{href:URL.createObjectURL(blob),download:name}); document.body.append(a); a.click(); a.remove(); }
function kitPanel(l,fn){ const stops=kitStops(l), parts=kitParts(l,stops), ch=kitChapters(l,parts), nv=vids(l).length, box=el('div',{class:'kit'});
  stops.forEach(o=>{ if(o&&o.s) need(o.s).catch(()=>{}); });      /* the description quotes each stop's write-up and sources: have them in by the time Copy is tapped */
  const plural=(n,w)=>n+' '+w+(n===1?'':'s'), B=(t,f)=>{ const b=el('button',{class:'btn sm',type:'button'},t); b.addEventListener('click',()=>f(b)); return b; };
  box.append(el('h4',{text:'Episode kit'}),el('p',{class:'snote',text:stops.length?'The walk came to '+plural(stops.length,'place')+' on the Atlas. Clips, photos and notes are grouped under each.':'This walk did not come within reach of any place on the Atlas, so there is nothing to group by place. The route map and the notes still work.'}));
  if(stops.length){ const ol=el('ol',{class:'kitstops'}); parts.filter(P=>P.k==='stop').forEach(P=>{ const li=el('li',{role:'button',tabindex:'0'},el('b',{text:P.name}),el('small',{text:['reached '+hms(P.t0-l.t0),Math.max(1,Math.round((P.t1-P.t0)/60))+' min',P.clips.length?plural(P.clips.length,'clip'):'',P.photos.length?plural(P.photos.length,'photo'):'',P.notes.length?plural(P.notes.length,'note'):''].filter(Boolean).join(' · ')}));
      li.addEventListener('click',()=>select(P.st.s,true)); ol.append(li); }); box.append(ol); }
  const chBox=el('pre',{class:'kitpre',text:ch.length>=3?kitChapText(ch):nv?'Fewer than three chapters could be made; YouTube needs at least three. Add a note at each thing you film and they become chapters.':NATIVE?'No video is matched to this walk yet. Tap "Find photos and video" above, then open the kit again.':'Chapter times come from the videos the Android app matches to a walk. This walk has none.'});
  box.append(el('h5',{text:'YouTube chapters (draft)'}),chBox,ch.length>=3?el('p',{class:'snote',text:'These assume the clips are joined end to end in the order shot, with nothing cut. Shift them to match your edit.'}):null);
  const pic=el('div',{class:'kitpic'}), sty=el('select',{'aria-label':'Base map for the picture'},Object.keys(KITMAP).map(k=>el('option',{value:k,text:KITMAP[k][0]})));
  if(KITMAP[pref('kitBase')]) sty.value=pref('kitBase'); sty.addEventListener('change',()=>setPref('kitBase',sty.value));
  const draw=async b=>{ const was=b.textContent; b.disabled=true; b.textContent='Drawing…'; pic.textContent='';
    try{ const r=await kitMap(l,sty.value), blob=await new Promise(res=>r.canvas.toBlob(res,'image/png')); const im=el('img',{alt:'Route map of this walk',src:URL.createObjectURL(blob)}); pic.append(im,el('div',{class:'row',style:'margin-top:6px'},B(NATIVE?'Share the picture':'Save the picture',bb=>sendBlob(fn+'-route-map.png',blob,bb).catch(()=>banner('The picture could not be shared.',true,6000))),el('span',{class:'snote',text:'1920 × 1080'+(r.miss?' · '+r.miss+' of '+r.tiles+' map tiles did not load, so parts are blank. Try again with a signal.':'')})));
    }catch(e){ pic.append(el('p',{class:'pn',text:(e&&e.message)||'The picture could not be drawn.'})); }
    b.disabled=false; b.textContent=was; };
  box.append(el('div',{class:'row',style:'margin-top:8px'},ch.length>=3?B('Copy chapters',b=>copy(kitChapText(ch),b)):null,B('Copy description',b=>copy(kitDescription(l,stops,ch),b)),B(NATIVE?'Share the whole kit':'Save the whole kit',b=>sendFile(fn+'-episode-kit.txt',kitText(l),'text/plain',b))),
    el('h5',{text:'Route map picture'}),el('div',{class:'row'},sty,B('Draw the route map',draw)),el('p',{class:'snote',text:'A 1920 × 1080 picture for the video, on the public-domain USGS base map. The ends of the walk are trimmed as set in Settings.'}),pic);
  return box; }
/* In the app: keep a copy of everything in the phone's Downloads, where it survives the app being removed. */
let lastBackup=0;
function backupFile(){ if(!NATIVE) return Promise.reject(new Error('Only in the Android app.')); return AT.call('saveBackup',{name:'atlas-backup.json',text:JSON.stringify(U)}).then(r=>{ lastBackup=Date.now(); return r; }); }
async function sendFile(name,text,type,btn){
  if(NATIVE){ try{ await AT.call('share',{name:name,text:text,mime:type}); }catch(e){ copy(text,btn); banner('Sharing failed, so the text was copied instead.',true,5000); } return; }
  const blob=new Blob([text],{type:type});
  try{ const f=new File([blob],name,{type:type}); if(navigator.canShare&&navigator.canShare({files:[f]})){ await navigator.share({files:[f],title:name}); return; } }catch(e){ if(e&&e.name==='AbortError') return; }
  try{ const a=el('a',{href:URL.createObjectURL(blob),download:name}); document.body.append(a); a.click(); a.remove(); }catch(e){ copy(text,btn); } }
/* The Log tab is drawn again after every button on it and when its own tab is tapped: it keeps its place (the owner, December 5, 2026:
   "If you tap log while it's already selected, it's going to scroll slightly. It should definitely not do that"). */
let logOpen, logMore=null, logAll=false; const LOGCAP=8;      /* the Log tab: which walk is open (undefined: not chosen yet, so the newest), whose More is out, whether all are listed */
let logTips=null, logTipsKey='';      /* the phone's last answer about what stands in a recording's way (drawn in the Log tab) */
function renderLog(){ const v=$('#v-log'), y=v?v.scrollTop:0; renderLog0(); if(v&&y) v.scrollTop=y; }
function renderLog0(){
  const v=$('#v-log'); if(!v) return; v.textContent=''; if(!Array.isArray(U.logs)) U.logs=[];
  const top=el('div',{class:'sec pad logtop'},el('h3',{text:'Field log'}));
  if(rec){ top.append(el('p',null,el('b',{text:'Recording: '}),rec.name),el('p',{class:'mono',id:'log-live',style:'font-size:13px',text:logSummary(rec)}),
      el('div',{class:'row'},el('button',{class:'btn pri',type:'button',onclick:()=>{ $('#rec-note').click(); }},'+ Note here'),el('button',{class:'btn',type:'button',onclick:stopLog},'Stop and save'))); }
  else { top.append(el('p',{text:'Records your walk and the notes you drop along the way.'}),
      el('div',{class:'row'},el('button',{class:'btn pri',type:'button',onclick:()=>startLog(null)},'Start a field log'),sel?el('button',{class:'btn',type:'button',onclick:()=>startLog(sel)},'Start at '+sel.name):null)); }
  if(NATIVE){ top.append(el('p',{class:'snote',style:'margin-top:8px',text:'It keeps recording with the screen off or the app in the background.'}));
    /* what stands in a recording's way, by the phone's own word. Drawn at once from its last answer, and again only when the answer changes:
       drawn afresh from nothing at every redraw, these lines vanished and came back a moment later and the page under them hopped. */
    const tips=el('div',{id:'log-tips'}); top.append(tips);
    const draw=st=>{ tips.textContent=''; if(!st) return;
      if(st.gps===false) tips.append(el('p',{class:'pn',text:'Location is switched off on this phone, so nothing can be recorded until it is on.'}));
      const row=el('div',{class:'row',style:'margin-top:8px'});
      if(st.battery===false) row.append(el('button',{class:'btn sm',type:'button',onclick:()=>AT.call('battery')},'Stop Android pausing it'));
      if(st.background===false) row.append(el('button',{class:'btn sm',type:'button',onclick:()=>AT.call('appSettings')},'Allow location all the time'));
      if(row.children.length) tips.append(row);
      if(st.battery===false||st.background===false) tips.append(el('p',{class:'snote',style:'margin-top:6px',text:(st.battery===false?'Android shutting the app down to save battery is the usual reason a recording ends early. ':'')+(st.background===false?'"All the time" is optional: it lets Android restart a recording by itself.':'')})); };
    draw(logTips); AT.call('status').then(st=>{ const k=[st.gps,st.battery,st.background].join(); if(k!==logTipsKey){ logTipsKey=k; logTips=st; draw(st); } }).catch(()=>{}); }
  else top.append(el('p',{class:'snote',style:'margin-top:8px',text:'It records only while this page is open and the screen is on.'}));
  const pick=el('input',{type:'file',id:'walk-file',hidden:true,onchange:e=>{ const f=e.target.files[0]; e.target.value=''; if(f) openWalk(f); }});
  /* opening somebody's shared walk is rare: it sits under the walks, not over them */
  const opener=el('p',{class:'pad logopen'},el('button',{class:'btn sm',type:'button',onclick:()=>pick.click()},'Open a shared walk or GPX file'),pick);
  v.append(top);
  const done=U.logs.filter(l=>l!==rec&&!l.loose);
  if(!done.length){ v.append(el('p',{class:'pad',style:'color:var(--mute);padding-block:12px',text:rec?'':'No saved logs yet.'}),opener); return; }
  /* One line a walk, and the open one a card (the owner, December 5, 2026: "the clutter is crazy ... making a really long scroll list ... Less is
     more"). Every walk used to show eight buttons all the time: four walks, 99 buttons, and he had 27 walks. Now only the open walk has buttons,
     the ones used least sit behind "More", and LOGCAP walks are listed until the rest are asked for. The newest walk starts open. */
  if(logOpen===undefined) logOpen=done[0].id; if(logOpen&&!done.some(l=>l.id===logOpen)) logOpen='';
  const list=logAll?done:done.slice(0,Math.max(LOGCAP,done.findIndex(l=>l.id===logOpen)+1)), nowS=Math.round(Date.now()/1000), many=(n,w)=>n+' '+w+(n===1?'':'s');
  const when=l=>{ const d=new Date(l.t0*1000), o={hour12:H12(),month:'short',day:'numeric',hour:'numeric',minute:'2-digit'}; if(d.getFullYear()!==new Date().getFullYear()) o.year='numeric'; return d.toLocaleString([],o); };
  const holds=l=>{ const nv=vids(l).length, np=(l.media||[]).length-nv; return [fmtMi(trackMi(ptsOf(l)),2),hms((l.t1||nowS)-l.t0),l.notes.length?many(l.notes.length,'note'):'',np?many(np,'photo'):'',nv?many(nv,'video'):''].filter(Boolean).join(' \u00b7 '); };
  list.forEach(l=>{
    if(l.id!==logOpen){ v.append(el('button',{class:'logrow pad',type:'button','data-id':l.id,'aria-expanded':'false',onclick:()=>{ logOpen=l.id; logMore=null; renderLog(); }},
        el('b',{text:l.name}),el('span',{class:'sub2',text:when(l)+' \u00b7 '+holds(l)+(shownLog===l.id?' \u00b7 on the map':'')}))); return; }
    const shown=shownLog===l.id, fn=l.name.replace(/[^\w]+/g,'-').replace(/^-|-$/g,'').toLowerCase()||'field-log';
    const title=el('b',{text:l.name}), head=el('button',{class:'loghead',type:'button','aria-expanded':'true',title:'Shut this walk',onclick:()=>{ logOpen=''; logMore=null; renderLog(); }},title,el('span',{class:'sub2',text:when(l)+' \u00b7 '+holds(l)}));
    const ren=el('button',{class:'btn sm',type:'button',onclick:()=>{ const i=el('input',{type:'text','aria-label':'Log name'}); i.value=l.name; const ok=()=>{ l.name=i.value.trim()||l.name; saveNow(); renderLog(); }; i.addEventListener('keydown',e=>{ if(e.key==='Enter') ok(); }); i.addEventListener('blur',ok); head.replaceWith(i); i.focus(); }},'Rename');
    const cp=el('button',{class:'btn sm',type:'button'},'Copy notes'); cp.addEventListener('click',()=>copy(notesText(l),cp));
    const gx=el('button',{class:'btn sm',type:'button'},NATIVE?'Share route (GPX)':'GPX track'); gx.addEventListener('click',()=>{ const tl=trimmed(l); if(!tl){ banner(TOOSHORT,true,10000); return; } sendFile(fn+'.gpx',gpx(tl),'application/gpx+xml',gx); });
    const sw=el('button',{class:'btn sm',type:'button'},'Share this walk'); sw.addEventListener('click',()=>{ const tl=trimmed(l); if(!tl){ banner(TOOSHORT,true,10000); return; } sw.disabled=true; sw.textContent='Packing…'; walkFile(tl).then(t=>sendFile(fn+'.atlas.json',t,'application/json',sw)).catch(()=>banner('The walk could not be packed.',true,6000)).then(()=>{ sw.disabled=false; sw.textContent='Share this walk'; }); });
    const es=vids(l).length?el('button',{class:'btn sm',type:'button'},'Edit sheet'):null; if(es) es.addEventListener('click',()=>sendFile(fn+'-edit-sheet.txt',editSheet(l),'text/plain',es));
    const ek=l.pts.length>1?el('button',{class:'btn sm'+(kitOpen===l.id?' on':''),type:'button','aria-expanded':String(kitOpen===l.id),onclick:()=>{ kitOpen=kitOpen===l.id?null:l.id; renderLog(); }},'Episode kit'):null;
    const del=el('button',{class:'btn sm',type:'button'},'Delete'); let armed=false; del.addEventListener('click',()=>{ if(!armed){ armed=true; const n=logPins(l).gone.length; del.textContent='Really delete?'+(n?' Its '+n+' unnamed photo pin'+(n===1?'':'s')+' go too':''); setTimeout(()=>{ armed=false; del.textContent='Delete'; },4000); return; } dropLog(l); renderLog(); });
    const site=l.site&&byId(l.site), med=l.media||[], vd=vids(l), lp=loosePhotos(l), plural=many;
    let fb=null; if(NATIVE&&!l.imp){ fb=el('button',{class:'btn sm',type:'button'},l.mscan?'Look again for photos':'Find photos and video');
      fb.addEventListener('click',()=>{ fb.disabled=true; fb.textContent='Looking…'; scanMedia(l,true).then(m=>{ banner(m.length?'Found '+plural(m.filter(x=>x.k==='i').length,'photo')+' and '+plural(vids(l).length,'video')+' from this walk.':'No photos or videos from this walk were found on the phone.',false,6000); },
        e=>{ banner((e&&e.message)||'The phone\'s photos could not be read.',true,10000); renderLog(); }); }); }
    const moreOn=logMore===l.id, more=el('button',{class:'btn sm logmore'+(moreOn?' on':''),type:'button','aria-expanded':String(moreOn),onclick:()=>{ logMore=moreOn?null:l.id; renderLog(); }},'More');
    const box=el('div',{class:'sec pad logitem','data-id':l.id},head,
      el('div',{class:'row',style:'margin-top:8px'},map?el('button',{class:'btn sm'+(shown?' on':''),type:'button',onclick:()=>{ if(shown) hideLog(); else showLog(l,true); renderLog(); }},shown?'Hide on map':'Show on map'):null,map&&med.length?el('button',{class:'btn sm',type:'button',onclick:()=>{ goMedia(l,med.slice().sort((a,b)=>a.t-b.t)[0]); }},'Photos and videos'):null,fb&&!l.mscan?fb:null,more),
      moreOn?el('div',{class:'row logmorerow',style:'margin-top:6px'},sw,gx,cp,es,ek,ren,fb&&l.mscan?fb:null,del):null,
      site?el('p',{style:'margin-top:6px'},el('button',{class:'btn sm',type:'button',onclick:()=>select(site,true)},'Open '+site.name)):null);
    { const bn=beenNear(l).slice(0,6);      /* pictures taken by places on the Atlas: an offer to mark each Visited, one tap, never by itself; folded away until asked for */
      if(bn.length) box.append(el('details',{class:'beenbox'},el('summary',{text:'Been there? '+many(bn.length,'place')+' by your pictures'}),
        ...bn.map(o=>el('div',{class:'beenrow row','data-id':o.s.id},el('button',{class:'btn sm',type:'button',onclick:()=>select(o.s,true)},String(o.s.name).slice(0,34)),el('span',{class:'snote',style:'display:inline',text:o.n+' picture'+(o.n===1?'':'s')}),el('button',{class:'btn sm been-yes',type:'button',onclick:()=>{ beenYes(o.s); renderLog(); }},'Been here'))))); }
    { const np=beenPassed(l).length; if(np) box.append(el('button',{class:'beenpass',type:'button',onclick:()=>{ showLog(l,true); renderLog(); }},many(np,'place')+' passed and not marked Visited'+(shown?': ringed on the map':' \u00b7 show'))); }
    if(l.notes.length){ const ul=el('ul',{class:'lognotes'}); l.notes.forEach((n,i)=>{ const k=l.id+':'+i, li=el('li',{role:'button',tabindex:'0','data-k':k,class:(goNote.at===k?'on':'')+(n.la==null?' nopin':'')},el('span',{class:'num',text:String(i+1)}),el('span',{class:'mono',text:hms(n.t-l.t0)}),el('span',{class:'nx',text:n.x})); const cl=clipAt(l,n.t), ph=photosOf(l,n); if(cl) li.append(el('span',{class:'clip',title:'Position in video '+cl.n,text:'\u25B6'+cl.n+' '+hms(cl.at)})); if(ph.length) li.append(mediaStrip(l,ph)); const go=()=>goNote(l,n,li); li.addEventListener('click',go); li.addEventListener('keydown',e=>{ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); go(); } }); ul.append(li); });
      box.append(el('details',{open:shown},el('summary',{text:l.notes.length+(l.notes.length===1?' note':' notes')}),ul)); }
    if(NATIVE&&!l.imp&&l.mscan&&!med.length) box.append(el('p',{class:'snote',style:'margin-top:8px',text:'No photos or videos found for this walk.'}));
    if(NATIVE&&l.macc==='some') box.append(el('p',{class:'snote',style:'margin-top:6px'},'Android is only letting the Atlas see photos you picked by hand, so some may be missing. ',el('button',{class:'btn sm',type:'button',onclick:()=>AT.call('appSettings')},'Open permissions'),' and set Photos and videos to "Allow all".'));
    if(vd.length){ const ul=el('ul',{class:'lognotes'}); vd.forEach((m,i)=>{ const li=el('li',{role:'button',tabindex:'0'},el('span',{class:'num vn',text:'\u25B6'+(i+1)}),el('span',{class:'mono',text:hms(m.t-l.t0)}),el('span',{class:'nx',text:hms(m.d)+' long · '+m.n})); li.addEventListener('click',()=>goMedia(l,m)); ul.append(li); });
      box.append(el('details',{open:shown},el('summary',{text:plural(vd.length,'video')}),el('p',{class:'snote',style:'margin-top:4px',text:'The time is where each starts in the log.'}),ul)); }
    if(lp.length) box.append(el('details',{open:shown},el('summary',{text:plural(lp.length,'photo')+' not attached to a note'}),mediaStrip(l,lp)));
    if(kitOpen===l.id&&ek) box.append(kitPanel(l,fn));
    v.append(box); });
  if(done.length>list.length) v.append(el('p',{class:'pad',style:'padding-block:10px'},el('button',{class:'btn sm',type:'button',onclick:()=>{ logAll=true; renderLog(); }},'Show all '+done.length+' walks')));
  v.append(opener);
}
function resumeLog(){
  if(NATIVE){ AT.call('status').then(st=>{
      let l=U.rec?logById(U.rec):null;
      if(st.recording&&st.logId&&(!l||l.id!==st.logId)){ /* the phone is recording a log this page has no record of: adopt it */
        l=logById(st.logId); if(!Array.isArray(U.logs)) U.logs=[];
        if(!l){ l={id:st.logId,name:'Field log · recovered',site:null,t0:Math.round((st.started||Date.now())/1000),t1:null,pts:[],notes:[],nat:0}; U.logs.unshift(l); }
        U.rec=l.id; saveNow(); }
      if(!l){ if(U.rec){ delete U.rec; saveNow(); } return; }
      rec=l; drawRec(); syncRec(); nmEnsure(true); nmPush(true);
      if(st.recording&&st.logId===l.id){ const go=()=>{ natSync().then(()=>{ drawRec(); syncRec(); if(view==='log') renderLog(); }); natWatch(); };
        if(st.running) go(); else AT.call('start',{logId:l.id,title:l.name}).then(go,go);   /* Android had stopped the recorder: start it again in the same log */
        setTimeout(()=>banner(st.running?'Your field log is still recording.':'Android had paused the recording. It is running again in the same log.',!st.running,7000),1200); }
      else natSync().then(()=>{ l.t1=l.pts.length?l.pts[l.pts.length-1][2]:l.t0; rec=null; delete U.rec; saveNow(); clearRec(); syncRec(); if(view==='log') renderLog(); });
    }).catch(()=>{}); return; }
  if(!U.rec) return; const l=logById(U.rec); if(!l){ delete U.rec; return; }
  const lastT=l.pts.length?l.pts[l.pts.length-1][2]:l.t0;
  if(map&&navigator.geolocation&&Date.now()/1000-lastT<1800){ rec=l; locate(); keepAwake(); drawRec(); syncRec(); setTimeout(()=>banner('Picked your field log back up where it stopped.',false,6000),1200); }
  else { l.t1=lastT; delete U.rec; saveNow(); } }

/* a double tap on a pin: to street level, or one step closer when already there; on a numbered disc: at least the usual steps, toward the disc */
const DBLZ=17;
function dblPin(ll){ map.setView(ll,Math.min(map.getMaxZoom(),Math.max(DBLZ,map.getZoom()+1))); }
/* The first tap of a double tap on a disc has already begun its own zoom (a single tap opens the group), so the steps are
   counted from where the map stood before that tap; otherwise the result would turn on how fast the two taps came. */
let dblFrom={t:0,z:0};
function dblGroup(b,ll){ const n=Math.max(1,Math.min(4,+pref('dbl')||3)), z0=Date.now()-dblFrom.t<800?dblFrom.z:map.getZoom(), fit=map.getBoundsZoom(b.pad(0.25));      /* a tight group: until its pins fill the view; a loose one: the usual steps, toward the disc */
  const go=()=>{ if(fit>=z0+n) map.fitBounds(b.pad(0.25),{maxZoom:DBLZ}); else map.setView(ll,Math.min(map.getMaxZoom(),z0+n)); };
  if(map._animatingZoom) map.once('zoomend',()=>setTimeout(go,0)); else go(); }      /* the first tap's zoom is still running: a view set now would be undone when it lands */
/* The icon of each kind of place (the owner, December 22, 2026: "now that there's so many pins on the map, the colors kind of make it less
   useful ... it all sort of blends together. I was thinking, like, maybe it would be better to have icons"; of two mock-ups he chose the icon
   alone over a badge: "They take up less screen space"). One solid shape a kind, on a 24 by 24 grid, plain enough to read at 18 px:
   f is filled (even-odd, so a shape inside a shape is a hole; nz: non-zero), s is a line of width w. Every key of CAT has one
   (tools/kind_test.py). pinDraw() paints them and pinIcon() makes the same shapes as elements for the chosen place and the favourites. */
const GLYPH={
  house:   {f:'M12 2.5 1.8 11.4h3V21.5h5.4v-6.3h3.6v6.3h5.400V11.400h3z'},
  mansion: {f:'M12 1.800 6.200 6.500V9.300H2V21.500h20V9.300h-4.200V6.500zM4.500 12h2.700v3H4.500zM16.800 12h2.700v3h-2.700zM10.200 15.200h3.600v6.300h-3.600zM10.500 7.500h3v2.500h-3z'},
  bridge:  {f:'M1.500 6.500h21v3.300h-1.300V21h-3.400v-3.500a5.800 5.800 0 0 0-11.600 0V21H2.800V9.800H1.500z'},
  library: {f:'M12 6.300C9.800 4.600 6.800 4 2.500 4.400V19c4.300-.400 7.300.200 9.500 1.900 2.200-1.700 5.200-2.300 9.500-1.900V4.400c-4.300-.400-7.300.200-9.500 1.900zM11.200 8.300v9.800C9.500 17.200 7.400 16.800 4.700 16.800V6.500c2.700-.100 4.800.500 6.500 1.800zM12.800 8.300c1.700-1.300 3.800-1.900 6.500-1.800v10.300c-2.700 0-4.800.400-6.500 1.300z'},
  gov:     {f:'M12 1.800 1.800 7.300V9.500h20.400V7.300zM3.800 11h2.800v7H3.800zM8.600 11h2.800v7H8.600zM12.600 11h2.800v7h-2.800zM17.400 11h2.800v7h-2.800zM2 19.300h20V22H2z'},
  post:    {f:'M2 5h20v14H2zM3.6 6.9v1.9l8.4 5.9 8.4-5.9V6.9L12 12.8z'},      /* an envelope */
  school:  {f:'M12 3.300 1 9l11 5.700L20.700 10.200V16h1.800V9zM5 12.800v4.300c1.900 2 4.200 3 7 3s5.100-1 7-3v-4.300l-7 3.600z'},
  theatre: {f:'M3.500 3.500h17V11a8.500 8.500 0 0 1-17 0zM6.800 7.600c.700-.900 1.500-1.300 2.400-1.300s1.700.400 2.400 1.300l-.900.900c-.500-.500-1-.700-1.500-.700s-1 .200-1.500.700zM12.400 7.600c.700-.900 1.500-1.300 2.400-1.300s1.700.400 2.400 1.300l-.900.900c-.500-.500-1-.700-1.500-.700s-1 .200-1.500.700zM7.800 11.800h8.400c-.600 2.400-2 3.700-4.200 3.700s-3.600-1.300-4.200-3.700z'},
  lodge:   {f:'M12 2 4.300 20.500h3L12 8.800l4.700 11.700h3zM2.500 9.800 12 19.300l9.500-9.500-1.900-1.900L12 15.500 4.400 7.900z', nz:1},
  bank:    {f:'M1.8 9.5 4.3 9.5 4.3 19.3 2 19.3 2 22 22 22 22 19.3 19.7 19.3 19.7 9.5 22.2 9.5 22.2 7.3 12 1.8 1.8 7.3zM13.8 11.1 14.2 11.6 12.9 12.4 12.6 12 12.6 13.8 13 13.9 13.5 14.2 13.7 14.4 14.1 14.9 14.2 15.1 14.4 15.7 14.5 15.9 14.4 16.6 14.4 16.8 14.1 17.4 14 17.6 13.6 18.1 13.4 18.2 12.8 18.5 12.6 18.6 12.6 19.1 11.4 19.1 11.4 18.5 11.1 18.5 10.9 18.4 10.4 18 10.2 17.8 9.8 17.3 11.1 16.5 11.4 16.9 11.4 15.1 11 15 10.5 14.7 10.3 14.5 9.9 14 9.8 13.8 9.6 13.2 9.5 13 9.6 12.3 9.6 12.1 9.9 11.5 10 11.3 10.4 10.8 10.6 10.7 11.2 10.4 11.4 10.3 11.4 9.8 12.6 9.8 12.6 10.4 12.9 10.4 13.1 10.5 13.6 10.9zM12.6 15.4 12.6 16.9 12.8 16.7 12.9 16.4 12.9 16 12.8 15.7zM11.4 13.5 11.4 12 11.2 12.2 11.1 12.5 11.1 12.9 11.2 13.2z'},      /* the courthouse's own outline, its columns a solid wall with a $ cut out of it */
  shop:    {f:'M3.800 3h16.400l2.300 6.200c0 1.500-1.200 2.700-2.700 2.700-1.100 0-2-.600-2.500-1.500-.500.900-1.400 1.500-2.500 1.500s-2.100-.600-2.600-1.500h-.400c-.500.900-1.500 1.500-2.600 1.500s-2-.600-2.500-1.500c-.500.900-1.400 1.500-2.500 1.500C2.700 11.900 1.500 10.700 1.500 9.200zM3.300 13.300h17.400v8.200H3.300zM5.800 15.300h6v3.700h-6zM14.300 15.300h3.700v6.200h-3.700z'},      /* an awning over a shop front */
  worship: {f:'M11.100 1h1.800v2.200h2v1.700h-2v1.900l4.900 4.200v10.500h-4v-4.300a1.800 1.800 0 0 0-3.600 0v4.300h-4V11l4.900-4.200V4.900h-2V3.200h2z'},
  burial:  {f:'M6.300 18.500V9.200a5.700 5.700 0 0 1 11.400 0v9.300zM11.100 7h1.800v2.200h2v1.700h-2v4.600h-1.800v-4.600h-2V9.200h2zM3.500 19.800h17V22h-17z'},
  town:    {f:'M1.800 21.500v-9.300l4.700-3.500 2.200 1.600V3.500h7v6h6.500v12zM10.700 6h3v2.200h-3zM10.700 10.200h3v2.200h-3zM10.700 14.400h3v2.200h-3zM4.300 14h2.700v2.500H4.300zM17 12.800h2.700v2.500H17zM17 17h2.700v2.500H17z'},
  civic:   {f:'M4.500 2.500h15v19h-15zM7.300 5.300h3v2.700h-3zM13.700 5.300h3v2.700h-3zM7.300 10h3v2.700h-3zM13.700 10h3v2.700h-3zM10.200 15.300h3.600v6.200h-3.600z'},
  industry:{f:'M1.800 21.500V11l5.900 3.900V11l5.900 3.900V3h4.700l1.900 18.500zM4.500 16.800h2.700v2.500H4.500zM9.500 16.800h2.700v2.500H9.500zM14.500 16.800h2.700v2.500h-2.700z'},
  rail:    {f:'M7.500 2h9a3.500 3.500 0 0 1 3.500 3.500v9.800a3.500 3.500 0 0 1-3.100 3.500l1.900 3.200h-2.500l-1.500-2.700H9.200L7.700 22H5.200l1.900-3.200A3.500 3.500 0 0 1 4 15.300V5.500A3.500 3.500 0 0 1 7.500 2zM6.500 5.800v5.200h11V5.800zM8.200 13.500a1.400 1.400 0 1 0 0 2.800 1.400 1.400 0 0 0 0-2.800zM15.800 13.500a1.400 1.400 0 1 0 0 2.800 1.400 1.400 0 0 0 0-2.800z'},
  canal:   {s:'M2 7.500c2.200-2.200 4.500-2.200 6.700 0s4.400 2.200 6.600 0 4.500-2.200 6.700 0M2 13c2.200-2.200 4.500-2.200 6.700 0s4.400 2.200 6.600 0 4.500-2.200 6.700 0M2 18.500c2.200-2.200 4.500-2.200 6.700 0s4.400 2.200 6.600 0 4.500-2.200 6.700 0', w:2.300},
  hotel:   {f:'M2 5h2.300v8.500H22v6.500h-2.300v-2.700H4.300V20H2zM5.800 10a2.300 2.300 0 1 1 4.600 0 2.300 2.300 0 0 1-4.600 0zM11.800 8.300h6.400A3.800 3.800 0 0 1 22 12.100H11.800z'},
  amuse:   {f:'M11.200 1h1.600v1.300l3-.300v2.200l-3-.300V5c2.200 3 5 5 8.700 6.200v2.300l-1.700.500v7.500h-5.600v-5.300h-4.400v5.300H4.200V14l-1.700-.500v-2.300C6.200 10 9 8 11.200 5z'},
  fort:    {f:'M3.500 2.500h3.300V5.200h3.300V2.500h3.800V5.200h3.300V2.500h3.300V9l-2.200 2.200V21.500H5.700V11.200L3.500 9zM10.200 16a1.800 1.800 0 0 1 3.600 0v5.500h-3.600z'},
  water:   {f:'M12 2c4.300 5.300 7 9.100 7 12.700a7 7 0 0 1-14 0C5 11.100 7.700 7.300 12 2zM8 14.500c0 2.300 1.500 4 3.800 4.200v-1.600c-1.300-.200-2.200-1.200-2.200-2.600z'},
  inst:    {f:'M8.700 2.500h6.600v6.200h6.200v6.600h-6.200v6.200H8.700v-6.200H2.500V8.700h6.200z'},
  light:   {f:'M9.800 1.500h4.400v2.800h1.600v2.400h-1.300l2.300 14.800H7.200L9.500 6.700H8.200V4.300h1.600zM10.300 12.500l-.500 3.300h4.400l-.500-3.300zM1.500 3.800l5 1.200v1.300l-5 1.300zM22.500 3.800l-5 1.200v1.300l5 1.300z'},
  landmark:{f:'M12 1.200 14.600 4.800 16 18.500h2.700V22H5.300v-3.500H8L9.400 4.800z'},
  tower:   {f:'M6.6 5.6 6.6 10.6 7.1 10.6 3.8 22.1 5.4 22.5 6.2 20 17.8 20 18.6 22.5 20.2 22.1 16.9 10.6 17.4 10.6 17.4 5.6 19.2 5.6 12 1.3 4.8 5.6zM11.2 7 11.2 9.2 8.4 9.2 8.4 7zM12.8 7 15.6 7 15.6 9.2 12.8 9.2zM15.9 13.3 12 14.8 8.1 13.3 8.5 11.8 15.5 11.8zM17.8 20 6.2 20 6.8 17.9 12 16 17.2 17.9zM16.9 16.6 13.6 15.4 16.2 14.4zM7.8 14.4 10.4 15.4 7.1 16.6z'},      /* a fire tower: a cab on four braced legs */
  barn:    {f:'M2.4 21.6 9 21.6 12 18 15 21.6 21.6 21.6 21.6 10.2 18.8 4.8 12 2 5.2 4.8 2.4 10.2zM8.2 13.5 11.2 17.1 8.2 20.7zM15 12.6 12 16.2 9 12.6zM15.8 20.7 12.8 17.1 15.8 13.5zM10.5 9.3 10.5 6.3 13.5 6.3 13.5 9.3z'},      /* a gambrel barn, its door crossed */
  furnace: {f:'M11.3 3.5 10.1 3.9 10.6 5.4 13.4 5.4 13.9 3.6 12 1.2zM15.8 6.5 8.2 6.5 4.4 21.8 9.6 21.8 9.6 17 9.7 16.3 10 15.7 10.5 15.1 11.1 14.8 11.5 14.6 12 14.6 12.5 14.6 12.9 14.8 13.5 15.1 14 15.7 14.3 16.3 14.4 17 14.4 21.8 19.6 21.8z'},      /* a furnace stack with its arch and a flame at the top */
  tavern:  {f:'M11.8 3.8 11.4 3.4 10.8 3.1 10 3 9.5 3 9 3.2 8.6 3.4 8.2 3.8 7.8 4.2 7.3 4 6.8 3.9 6.4 3.9 5.7 4.1 5.3 4.3 4.9 4.6 4.6 5 4.4 5.4 4.2 5.8 4.2 6.3 4.3 7 4.6 7.6 4.6 21.4 15.4 21.4 15.4 17.9 16.2 17.8 16.6 17.7 17 17.6 17.8 17.2 18.4 16.6 18.7 16.3 19 16 19.4 15.2 19.5 14.8 19.7 14 19.7 13.2 19.5 12.4 19.4 12 19 11.2 18.7 10.9 18.1 10.3 17.4 9.8 16.6 9.5 16.2 9.4 15.4 9.3 15.4 7.6 15.7 7 15.8 6.3 15.7 5.6 15.4 5 14.9 4.4 14.5 4.2 14.1 4 13.6 3.9 13.2 3.9 12.7 4 12.2 4.2zM16.1 11.4 16.7 11.7 17 12 17.3 12.3 17.5 12.7 17.7 13.2 17.7 13.8 17.6 14.3 17.4 14.7 17.2 15.1 16.9 15.4 16.5 15.6 16.1 15.8 15.4 15.9 15.4 11.3zM8.5 11 8.5 19 7.2 19 7.2 11zM9.4 11 10.7 11 10.7 19 9.4 19zM11.6 11 12.9 11 12.9 19 11.6 19z'},      /* a tankard */
  jail:    {f:'M21.6 4 21.6 2 2.4 2 2.4 4 3.6 4 3.6 20 2.4 20 2.4 22 21.6 22 21.6 20 20.4 20 20.4 4zM5.6 19 5.6 5 8.2 5 8.2 19zM13.3 19 10.7 19 10.7 5 13.3 5zM18.4 19 15.8 19 15.8 5 18.4 5z'},      /* a barred window */
  park:    {f:'M12 1.500a7.300 7.300 0 0 1 1.500 14.440V19.500h3.700V22H6.800v-2.500h3.700v-3.560A7.300 7.300 0 0 1 12 1.500z'},      /* a tree */
  rock:    {f:'M2 21.500 3.800 13 8 8 11 11.500 14 3.500 19.500 8.500 22 21.500zM7.500 21.500c0-4.500 1.800-6.500 4.500-6.500s4.500 2 4.500 6.500z'},      /* a crag with a cave mouth at its foot */
  farm:    {f:'M14.6 21.5V6.2a3.2 3.2 0 0 1 6.4 0V21.5zM1.5 21.5V13L7.6 7.6 13.4 12.700V21.5zM5.800 16.200h3.600v5.300H5.800zM14.6 9.800h6.400v1.300h-6.400zM14.6 14.800h6.400v1.300h-6.400z'},      /* a barn and its silo */
  cbridge: {f:'M12 1.800 1.200 6.500V8.500h1.500V21.500h3.600V19.200a5.700 5.700 0 0 1 11.400 0v2.300h3.600V8.500h1.500V6.500zM8.300 10h2.200v2.600H8.300zM13.500 10h2.200v2.600h-2.200z'},      /* a roofed, boarded span over the arch of the stream */
  mill:    {f:'M3.7 12a8.3 8.3 0 1 1 16.6 0a8.3 8.3 0 1 1 -16.6 0zM5.9 12a6.1 6.1 0 1 0 12.2 0a6.1 6.1 0 1 0 -12.2 0zM9.9 12a2.1 2.1 0 1 1 4.2 0a2.1 2.1 0 1 1 -4.2 0zM11.25 5.7 12.75 5.7 12.75 10.2 11.25 10.2zM15.92 7.01 16.99 8.08 13.8 11.26 12.74 10.2zM18.3 11.25 18.3 12.75 13.8 12.75 13.8 11.25zM16.99 15.92 15.92 16.99 12.74 13.8 13.8 12.74zM12.75 18.3 11.25 18.3 11.25 13.8 12.75 13.8zM8.08 16.99 7.01 15.92 10.2 12.74 11.26 13.8zM5.7 12.75 5.7 11.25 10.2 11.25 10.2 12.75zM7.01 8.08 8.08 7.01 11.26 10.2 10.2 11.26zM10.6 1.2 13.4 1.2 13.4 4.1 10.6 4.1zM18.65 3.37 20.63 5.35 18.58 7.4 16.6 5.42zM22.8 10.6 22.8 13.4 19.9 13.4 19.9 10.6zM20.63 18.65 18.65 20.63 16.6 18.58 18.58 16.6zM13.4 22.8 10.6 22.8 10.6 19.9 13.4 19.9zM5.35 20.63 3.37 18.65 5.42 16.6 7.4 18.58zM1.2 13.4 1.2 10.6 4.1 10.6 4.1 13.4zM3.37 5.35 5.35 3.37 7.4 5.42 5.42 7.4z', nz:1},      /* a water wheel, its eight spokes and floats */
  mine:    {f:'M15.29 7.32 16.71 8.43 6.98 20.88 5.57 19.77zM7.9 4.6 11.49 4.23 14.94 5.02 17.29 6.22 19.04 8.22 20.63 11.37 21.14 14.94 19.4 12.31 17.4 9.99 15.57 8.43 13.62 7.03 10.88 5.66zM7.29 8.43 8.71 7.32 18.43 19.77 17.02 20.88zM2.62 8.14 9.56 2.73 12.14 6.04 5.21 11.45z', nz:1},      /* a pick and a hammer crossed */
  brewery: {f:'M6.500 2.500h11c2 2.800 3 6 3 9.500s-1 6.700-3 9.500h-11c-2-2.800-3-6-3-9.500s1-6.700 3-9.500zM5.200 7.200c-.200.500-.400 1-.500 1.500h14.600c-.100-.500-.300-1-.500-1.500zM4.700 15.300c.100.500.300 1 .500 1.500h13.600c.200-.500.400-1 .500-1.500z'},      /* a barrel and its two hoops */
  fire:    {f:'M9.300 6.200a2.800 2.800 0 0 1 5.400 0h1.300v2h-.800v2.300H19v4.200h-3.800V19h1.800v3H7v-3h1.800v-4.300H5v-4.200h3.800V8.200H8v-2zM12 10.400a2.100 2.100 0 1 0 0 4.200 2.100 2.100 0 0 0 0-4.200z'},      /* a fire hydrant */
  synagogue:{f:'M12 1.300 21.300 17.400H2.700zM12 22.700 2.700 6.600h18.600z', nz:1},      /* a six-pointed star */
  curio:   {s:'M8.300 8.300a3.800 3.800 0 1 1 6 3.100c-1.500 1-2.300 1.800-2.300 3.400M12 19v.2', w:2.700},
  lidar:   {s:'M2.500 19c2.200-7 5.300-10.500 9.500-10.500s7.300 3.500 9.500 10.500M7.800 19c1-3.300 2.400-5 4.200-5s3.200 1.700 4.200 5', w:2.200}
};
const glyphOf=cat=>GLYPH[cat]||GLYPH.landmark, GLYPHP={}, glyphPath=cat=>GLYPHP[cat]||(GLYPHP[cat]=new Path2D(glyphOf(cat).f||glyphOf(cat).s));
/* the colour an icon is drawn in: its kind's, darkened where that is too pale to read as a shape on a street map (ten kinds: Houses, Bridges, Libraries, Banks and six more).
   A dot keeps the kind's own colour: with no shape to tell kinds apart, the colour has to. */
const INK={}; function inkOf(col){ if(INK[col]) return INK[col]; const n=parseInt(col.slice(1),16), r=n>>16, g=(n>>8)&255, b=n&255, k=(0.2126*r+0.7152*g+0.0722*b)/255>0.55?0.55:1; return INK[col]=k===1?col:'rgb('+Math.round(r*k)+','+Math.round(g*k)+','+Math.round(b*k)+')'; }
/* How the pins look just now: 'icon' (the kind's icon), 'dot' (a plain round dot: icons seen from far out, where they would pile into a blot),
   or 'star' (stars and round pins as before: the choice "Stars and dots", and always the old way, with "Pins as one picture" off).
   Where icons give way to dots is a setting (iconFrom: the widest zoom that shows dots), like every number here the owner may want to try another value of.
   It began at the 3-mile view (zoom 11). The owner, the same evening, with the icons on his phone: the dots "should really start at like 50 miles. Because
   most of the stuff has been pretty viewable. Even Troy in Albany looks okay": so it is zoom 7, and the list of choices goes two steps farther out. */
function pinLook(){ if(!pref('dots')||pref('pinLook')==='star') return 'star'; const from=pref('iconFrom')===undefined?7:+pref('iconFrom')||0; return map&&map.getZoom()<=from?'dot':'icon'; }
const iconSize=()=>Math.max(14,Math.min(30,+pref('iconSize')||22));
/* The best places stand out from far off (the owner, December 25, 2026: "we could have the 5 and 4 stars be bigger when zoomed out, but
   still show everything. Because I want to show off how impressive the atlas is by having lots of icons"). In the picture of pins
   (pinsPicture), where the pins have become dots or the numbered bubbles have taken over, a place with 4 or 5 stars is still drawn as
   the icon of its kind, larger than a dot and over the dots, a 5 larger than a 4; every other place is drawn as before. A 5 also keeps
   a pin of its own beside the bubbles (clusterPlan), and a 4 does from the zoom Settings names (starFar, none to begin with: at the
   100-mile view some 280 of them are in sight on a phone). How large is a setting too (starOut, percent; 0: not at all). One view
   closer than the dots, where every pin is an icon again, they are still drawn larger (the owner, December 27, 2026: "they should
   stay bigger down to like at least the 30-mile zoom"; starNear, the zoom they stay larger down to, 8 to begin with: the view the
   scale bar reads 20 or 30 mi at, by latitude).
   starLift(): 4 or 5 for a place that is lifted, else 0. STARPX: its width on the screen at 100 percent. Not for the reader's own
   places, which have no rating, nor with the old look ("Stars and dots"), which has no icons. */
const STARPX={4:15,5:21};
function starLift(s){ return (+pref('starOut')||0)>0&&pref('dots')&&pref('pinLook')!=='star'&&!s.mine&&starN(s)>=4?starN(s):0; }
const starPx=n=>Math.round(STARPX[n]*(+pref('starOut')||100)/100);
const starAlone=(s,z)=>{ const n=starLift(s); return n===5||(n===4&&(+pref('starFar')||0)>0&&z>=+pref('starFar')); };
/* markers */
const STARD='M12.00,1.60 L14.76,8.80 L22.46,9.20 L16.47,14.05 L18.47,21.50 L12.00,17.30 L5.53,21.50 L7.53,14.05 L1.54,9.20 L9.24,8.80Z';
/* The ring round the chosen place (the owner, December 23, 2026: among a crowd of one icon, LiDAR finds seen from far out, he could not tell
   which one he had tapped; the glow round the icon's own shape was all that marked it). A circle in the accent colour with a white edge
   inside and out, so it shows on any map, well clear of the pin, and the same size however small the pins are drawn from far out.
   selR() is its radius: 8 pixels outside the pin's own half-width. pinIcon() adds it as an element (.selring in app.css) and pinDraw()
   paints the same circle for the length of a pinch. */
const selR=(sz,fav)=>Math.max(22,(sz||22)*(fav?1.2:1))/2+8;
function pinIcon(s,far,dx,dy){      /* far: a favourite while the numbered discs are showing, drawn small; dx,dy: pixels it is pushed aside, off a disc */
  const look=pinLook(), star=look==='star'&&s.st==='standing'&&!s.mine;      /* a place of the reader's own stays a diamond: .pin.mine */
  const c=['pin']; if(HOLLOW[s.st]) c.push('hollow'); if(star) c.push('sq'); if(s.now) c.push('now'); if(s.mine) c.push('mine');
  const my=U.status[s.id]; if(my) c.push('my-'+my); if(isFav(s.id)) c.push('fav'); if(far) c.push('far'); if(sel&&sel.id===s.id) c.push('sel');
  const anc=[11-(dx||0),11-(dy||0)], chosen=!!sel&&sel.id===s.id, rg=z=>chosen?'<span class="selring" style="--d:'+2*selR(z,isFav(s.id))+'px"></span>':'';
  const col=(CAT[s.cat]||CAT.landmark)[1], hk=s.eff==='hike'?HKSVG:'';      /* a hike carries a small peak at its upper right (hidden when zoomed far out: .zfar .hk) */
  if(look==='icon'&&!s.mine){ const G=glyphOf(s.cat), d=G.f||G.s, sz=iconSize(); c.push('ic'); if(!G.f) c.push('ln'); const ruin=s.st!=='standing'&&!HOLLOW[s.st]; if(ruin) c.push('ruin');      /* the kind's icon: .pin.ic in app.css, drawn as pinDraw() paints it. Ruins and traces: in outline with the lower half filled in (an inner svg clips it) */
    const fr=G.f&&!G.nz?' fill-rule="evenodd"':'', lw=G.f?'':' style="stroke-width:'+G.w+'"', ow=G.f?'':' style="stroke-width:'+(G.w+3.4)+'"';
    return L.divIcon({className:'pinwrap',html:rg(sz)+'<svg class="'+c.join(' ')+'" viewBox="0 0 24 24" style="--c:'+col+';--ci:'+inkOf(col)+';width:'+sz+'px;height:'+sz+'px">'+(s.now?'<path class="p" d="'+d+'"/>':'')+'<path class="o" d="'+d+'"'+ow+'/><path class="f" d="'+d+'"'+fr+lw+'/>'+(ruin?'<svg class="h" x="-3" y="12.6" width="30" height="14.4" viewBox="-3 12.6 30 14.4"><path d="'+d+'"'+fr+lw+'/></svg>':'')+'</svg>'+hk,iconSize:[sz,sz],iconAnchor:[sz/2-(dx||0),sz/2-(dy||0)]}); }
  /* a standing place is a star (an outline drawn under the fill, so it reads on any aerial); the rest are round */
  if(star) return L.divIcon({className:'pinwrap',html:rg(22)+'<svg class="'+c.join(' ')+'" viewBox="0 0 24 24" style="--c:'+col+'">'+(s.now?'<path class="p" d="'+STARD+'"/>':'')+'<path class="o" d="'+STARD+'"/><path class="f" d="'+STARD+'"/></svg>'+hk,iconSize:[22,22],iconAnchor:anc});      /* .p is the "changing now" pulse */
  return L.divIcon({className:'pinwrap',html:rg(22)+'<span class="'+c.join(' ')+'" style="--c:'+col+'"></span>'+hk,iconSize:[22,22],iconAnchor:anc});
}
/* Zoomed out to town level or wider, pins that would sit on top of each other are replaced by one numbered disc.
   A cell of the screen with four or more pins becomes a disc; the selected place always keeps its own pin. */
const CLUSZ=9, HEATZ=9, DOTZ=6, CLUSMIN=4;      /* HEATZ was 8 for a day (pins from zoom 9): round Albany that put 1,350 pins on the map and a pinch crawled, so the owner had it put back (November 22, 2026) */
const DISCCOL=['rgba(37,99,176,.92)','rgba(13,124,134,.93)','rgba(124,77,160,.94)','rgba(196,61,95,.95)','rgba(199,49,22,.96)'];      /* the discs' colours by count, as .clus.c0 to .c4 in app.css: painted discs use these */
const clusSize=n=>{ const st=n<10?0:n<30?1:n<100?2:n<300?3:4; return [st,[30,36,42,46,52][st]]; };      /* a disc's colour step and width by its count */
/* When a search or a filter leaves few places, every one is its own pin however far out the map is: the discs and the heat stand in
   for a crowd, and FEWPINS pins is no crowd for a phone (the owner, November 24, 2026). With nothing narrowed the rule does not apply. */
const FEWPINS=400;
/* Where the heat map starts: a setting of its own (heatFrom), 100 miles to begin with. Until December 23, 2026 the heat borrowed the bubbles' distance
   and their switch, so with "Bubbles start at" set to Never, or the stand-ins switched off, the heat's own switch did nothing (the owner: "the heat map
   is broken ... It doesn't work after I changed the distance settings"). The old way, a separate element for every pin, still needs it from the 10-mile
   view out, or a pinch crawls. */
const heatTop=()=>pref('dots')?(+pref('heatFrom')||DOTZ):HEATZ;
function clusterPlan(show){ const dots=pref('dots'), heat=pref('heat'), top=heat?heatTop():dots?(pref('dotsFrom')===undefined?DOTZ:+pref('dotsFrom')||0):CLUSZ, CLUSPX=dots?Math.max(24,+pref('clusPx')||58):58;      /* with pins as one picture, where the stand-ins start (0: never) and how far a disc reaches are settings */
  if((!heat&&!pref('cluster'))||!top||map.getZoom()>top) return null;      /* the heat's switch is enough for the heat: it does not wait on the bubbles' */
  if(activeCount()>0&&visible.length<=FEWPINS) return null;      /* a search or a filter that leaves few places: every one is a pin */
  if(heat) return heatPlan(show);
  const z=map.getZoom(), cells=new Map();
  const alone=new Set();      /* the best places, which keep a pin of their own beside the bubbles (starAlone) */
  sites().forEach(s=>{ if(!show.has(s.id)||(sel&&sel.id===s.id)||isFav(s.id)) return; if(starAlone(s,z)){ alone.add(s.id); return; } const p=pos(s), q=map.project([p.lat,p.lon],z), k=Math.floor(q.x/CLUSPX)+','+Math.floor(q.y/CLUSPX);
    let c=cells.get(k); if(!c){ c={ids:[],la:0,lo:0,a:90,b:-90,c:180,d:-180}; cells.set(k,c); }
    c.ids.push(s.id); c.la+=p.lat; c.lo+=p.lon; if(p.lat<c.a)c.a=p.lat; if(p.lat>c.b)c.b=p.lat; if(p.lon<c.c)c.c=p.lon; if(p.lon>c.d)c.d=p.lon; });
  const single=new Set(); let groups=[]; cells.forEach(c=>{ if(c.ids.length<CLUSMIN) c.ids.forEach(i=>single.add(i)); else groups.push(c); });
  /* A disc is drawn at the middle of its places, not of its square, so two neighbouring squares could put their discs on top of each
     other: on the opening map New York's 1,830 hid New England's 917. Discs that would overlap are joined, the larger taking the
     smaller, until none do. A few hundred discs at most, so the pairs are cheap to try. */
  const where=g=>{ const n=g.ids.length, q=map.project([g.la/n,g.lo/n],z); g.x=q.x; g.y=q.y; g.rad=clusSize(n)[1]/2; };
  groups.forEach(where);
  for(let pass=0;pass<5;pass++){ let joined=false; groups.sort((a,b)=>b.ids.length-a.ids.length);
    for(let i=0;i<groups.length;i++){ const a=groups[i]; if(!a) continue;
      for(let j=i+1;j<groups.length;j++){ const b=groups[j]; if(!b||Math.hypot(a.x-b.x,a.y-b.y)>=(a.rad+b.rad)*0.94) continue;
        a.ids=a.ids.concat(b.ids); a.la+=b.la; a.lo+=b.lo; if(b.a<a.a)a.a=b.a; if(b.b>a.b)a.b=b.b; if(b.c<a.c)a.c=b.c; if(b.d>a.d)a.d=b.d; where(a); groups[j]=null; joined=true; } }
    groups=groups.filter(Boolean); if(!joined) break; }
  if(sel) single.add(sel.id); (U.fav||[]).forEach(i=>{ if(show.has(i)) single.add(i); });      /* a favourite stands alone at every zoom */
  alone.forEach(i=>single.add(i));
  return {single:single,groups:groups}; }
/* The heat map, a trial (the owner, November 22, 2026: the discs make it "a little harder to find the clusters of pins", and he asked for
   "a smooth thing by colour"). Zoomed out, the places are counted in squares of HEATPX screen pixels, as the discs count them in
   squares of HEATPX, and each square is painted as a soft blob whose strength goes with the logarithm of its count; the blobs run
   together, and the strength is turned into colour by the same steps as the discs, blue for a few to red for many. It is ONE
   picture laid on the map (an image overlay a screen and a half wide, so a drag shows no edge and a zoom animates it), made again
   when the zoom, the filters or the ground change. A favourite and the chosen place keep their pins. A tap on colour says about
   how many places are there; the map's own double-tap goes closer. */
const HEATPX=16; let heatLayer=null, heatSig='', heatNow=null;
function heatPlan(show){
  const z=map.getZoom(), cells=new Map(), single=new Set(); let total=0, max=0, hot=null;
  sites().forEach(s=>{ if(!show.has(s.id)) return; if((sel&&sel.id===s.id)||isFav(s.id)){ single.add(s.id); return; }
    const p=pos(s), q=map.project([p.lat,p.lon],z), k=Math.floor(q.x/HEATPX)+','+Math.floor(q.y/HEATPX);
    let c=cells.get(k); if(!c){ c={n:0,x:0,y:0}; cells.set(k,c); } c.n++; c.x+=q.x; c.y+=q.y; total++; });
  cells.forEach(c=>{ if(c.n>max){ max=c.n; hot=c; } });
  /* what counts as "full": not the one fullest square (Albany's, which left the rest of the continent a grey wash) but the count that
     nine squares in ten fall under, and never less than three */
  const ns=[]; cells.forEach(c=>ns.push(c.n)); ns.sort((a,b)=>a-b); const ref=Math.max(3,ns.length?ns[Math.floor(ns.length*0.9)]:3);
  return {single:single,groups:[],heat:{z:z,cells:cells,total:total,max:max,ref:ref,hot:hot?map.unproject([hot.x/hot.n,hot.y/hot.n],z):null}}; }
const HEATSTOPS=[[0,[58,110,200]],[0.3,[40,170,170]],[0.55,[240,200,60]],[0.78,[240,130,40]],[1,[205,40,30]]];      /* blue for a few, through teal, yellow and orange, to red for many: the discs' purple and rose went muddy over the map */
let heatPal=null;
function heatPalette(){ if(heatPal) return heatPal; heatPal=new Uint8ClampedArray(256*3);
  for(let i=0;i<256;i++){ const t=i/255; let a=HEATSTOPS[0], b=HEATSTOPS[HEATSTOPS.length-1]; for(let j=1;j<HEATSTOPS.length;j++) if(t<=HEATSTOPS[j][0]){ a=HEATSTOPS[j-1]; b=HEATSTOPS[j]; break; }
    const u=b[0]===a[0]?0:(t-a[0])/(b[0]-a[0]); for(let k=0;k<3;k++) heatPal[i*3+k]=a[1][k]+(b[1][k]-a[1][k])*u; }
  return heatPal; }
function drawHeat(h){
  if(!h||!h.total){ if(heatLayer){ map.removeLayer(heatLayer); heatLayer=null; } heatSig=''; heatNow=null; return; }
  heatNow=h; const vb=map.getBounds(), sig=h.z+'|'+h.cells.size+'|'+h.total+'|'+h.max+'|'+h.ref;
  if(heatLayer&&sig===heatSig&&heatLayer.getBounds().contains(vb)) return;      /* the same heat, and the view is still inside the picture */
  if(!map.getPane('heat')){ const pn=map.createPane('heat'); pn.style.zIndex=370; pn.style.pointerEvents='none'; }      /* under the pane the old lines, the lead dots and the old town centres are drawn in (380): over them it tinted the towns' discs and they looked odd (the owner, November 22, 2026) */
  const B=vb.pad(0.75), nw=map.project(B.getNorthWest(),h.z), se=map.project(B.getSouthEast(),h.z), S=0.5;      /* half size: it is a blur, and a quarter of the pixels to colour */
  const W=Math.max(8,Math.round((se.x-nw.x)*S)), H=Math.max(8,Math.round((se.y-nw.y)*S)), cv=document.createElement('canvas'); cv.width=W; cv.height=H;
  const g=cv.getContext('2d'), R=HEATPX*1.45*S;
  h.cells.forEach(c=>{ const x=(c.x/c.n-nw.x)*S, y=(c.y/c.n-nw.y)*S; if(x<-R||y<-R||x>W+R||y>H+R) return;
    /* strength by the count's share of the fullest square, lifted so that one place still shows and a few hundred are not all the same red.
       Neighbouring blobs lie over each other and add up to about twice one blob's middle, so each is painted at half strength */
    const t=0.14+0.86*Math.pow(Math.min(1,c.n/h.ref),0.6), gr=g.createRadialGradient(x,y,0,x,y,R); gr.addColorStop(0,'rgba(0,0,0,'+(0.5*t).toFixed(3)+')'); gr.addColorStop(0.55,'rgba(0,0,0,'+(0.2*t).toFixed(3)+')'); gr.addColorStop(1,'rgba(0,0,0,0)');
    g.fillStyle=gr; g.fillRect(x-R,y-R,R*2,R*2); });
  const im=g.getImageData(0,0,W,H), d=im.data, pal=heatPalette();
  for(let i=0;i<d.length;i+=4){ const a=d[i+3]; if(!a) continue; const k=a*3; d[i]=pal[k]; d[i+1]=pal[k+1]; d[i+2]=pal[k+2]; d[i+3]=a<16?a*8:Math.min(215,128+a*0.4); }      /* a soft edge, then see-through enough to read the map under it, more so where places are few */
  g.putImageData(im,0,0);
  const url=cv.toDataURL('image/png');
  if(heatLayer){ heatLayer.setUrl(url); heatLayer.setBounds(B); } else heatLayer=L.imageOverlay(url,B,{pane:'heat',interactive:false,className:'heatimg'}).addTo(map);
  heatSig=sig; }
/* a tap on the heat: about how many places are within a thumb's width of it */
function heatTap(ll){ const h=heatNow; if(!h||map.getZoom()!==h.z) return false; const q=map.project(ll,h.z), cx=Math.floor(q.x/HEATPX), cy=Math.floor(q.y/HEATPX); let n=0;
  for(let i=-1;i<=1;i++) for(let j=-1;j<=1;j++){ const c=h.cells.get((cx+i)+','+(cy+j)); if(c) n+=c.n; }
  if(!n) return false; banner((n===1?'One place':n<10?n+' places':'About '+(n<100?Math.round(n/5)*5:Math.round(n/10)*10)+' places')+' around here. Double-tap to zoom in.',false,3500); return true; }
try{ window.__atlasHeat=()=>heatNow&&heatLayer?{cells:heatNow.cells.size,total:heatNow.total,max:heatNow.max,hot:heatNow.hot?[heatNow.hot.lat,heatNow.hot.lng]:null}:null; }catch(e){}
/* Pins are on the map only in and around the view, a screen's width beyond each edge. With every place on the map,
   each zoom step moved 800 pins and took a mid-range phone about 80 ms; it took 16 ms with none. A pin that has been made
   is kept (pinPool) and put back when its ground comes into view again. Called when the map stops moving, and whenever
   the list, the filters or the chosen place change. */
const pinPool=new Map(); let clusSig='', pinGen=0; const PINFIRST=80, PINLOT=30;
/* Two fingers on the map (the setting pinchStand, on unless switched off; the owner, November 22, 2026). A one-finger drag
   slides the whole map as one sheet. A pinch does not: at every frame Leaflet moves each pin on the map separately, and round
   Albany that is 800 pins, so the map crawled while two fingers were down. The heat map, which is one picture stretched,
   pinched smoothly on his phone. So for the length of a pinch the place pins are hidden and one picture of them, drawn here,
   is stretched with the map in their place; when the fingers lift it is taken away and the pins, which Leaflet has kept up
   to date all the while, are shown again. Tried as a trial on his phone and kept: "that completely 100% fixed how it feels".
   The pins grow and shrink with the map during the pinch. A picture stretched far goes soft (he saw it on the stars after a
   long pinch), and one shrunk far no longer reaches the edges, so pinchPaint() draws it again whenever it has been stretched
   past 1.4 or shrunk under 0.7, at the size the pins have by then (mag): nothing jumps, it is only sharp again.
   pinDraw() draws one pin as app.css does (.pin, .zfar .pin, .pin.sq, .hollow, .mine, .fav, .sel, .my-ok, .my-asked, the
   faded .my-filmed and .my-skip); a pulsing pin (.now) is drawn with a steady ring, as it is for a reader who has asked for
   less motion. A change to how a pin looks in app.css needs the same change here. */
let pinchSt=null, pinStar=null;
function pinDraw(g,s,x,y,far,ring,accent,look,size){
  const col=(CAT[s.cat]||CAT.landmark)[1], star=look!=='dot'&&look!=='icon'&&s.st==='standing'&&!s.mine, fav=isFav(s.id), my=U.status[s.id], chosen=!!sel&&sel.id===s.id;
  const halo=my==='ok'?[26,150,65]:my==='asked'?[224,138,0]:null, disc=(r,c)=>{ g.beginPath(); g.arc(x,y,r,0,6.2832); g.fillStyle=c; g.fill(); };
  if(chosen){ g.beginPath(); g.arc(x,y,selR(look==='icon'&&!s.mine?size:22,fav),0,6.2832); g.lineWidth=8; g.strokeStyle='rgba(0,0,0,.55)'; g.stroke(); g.lineWidth=6; g.strokeStyle='#fff'; g.stroke(); g.lineWidth=3; g.strokeStyle=accent; g.stroke(); }      /* the ring round the chosen place, as .selring in app.css: accent, a white edge, a dark hairline */
  /* The kind's icon, alone: a white edge so it reads on any map, its kind's colour inside. Ruins or traces: in outline with the lower half filled in
     (a line icon: faint above, full below). Nothing left of the place: the shape in outline, nothing filled.
     Smaller where the map is far out but icons were asked for there. A place of the reader's own stays a diamond, below. */
  if(look==='icon'&&!s.mine){ const G=glyphOf(s.cat), p=glyphPath(s.cat), ink=inkOf(col), hol=!!HOLLOW[s.st], sz=(size||22)*(far?0.72:1)*(fav?1.2:1), k=sz/24;
    g.save(); g.translate(x-sz/2,y-sz/2); g.scale(k,k); g.lineJoin='round'; g.lineCap='round'; const line=(w,c)=>{ g.lineWidth=G.f?w:w+G.w; g.strokeStyle=c; g.stroke(p); };
    if(chosen) line(3.4+6/k,accent);
    if(s.now) line(8.5,'rgba(240,120,30,.6)');
    if(halo) line(7,'rgba('+halo+',.9)'); else if(fav) line(5+2.4/k,'rgba(0,0,0,.6)');
    line((fav?5:3.4)+1.6/k,'rgba(0,0,0,.3)'); line(fav?5:3.4,'#fff');
    const rule=G.nz?'nonzero':'evenodd', ruin=s.st!=='standing'&&!hol;
    if(G.f){ g.fillStyle=hol||ruin?'#fff':ink; g.fill(p,rule); if(hol||ruin){ g.lineWidth=1.5; g.strokeStyle=ink; g.stroke(p); }
      if(ruin){ g.save(); g.beginPath(); g.rect(-3,12.6,30,15); g.clip(); g.fillStyle=ink; g.fill(p,rule); g.restore(); } }
    else { if(hol) g.setLineDash([3,2.6]); g.lineWidth=G.w; g.strokeStyle=ink;
      if(ruin){ g.globalAlpha=0.4; g.stroke(p); g.globalAlpha=1; g.save(); g.beginPath(); g.rect(-3,12.6,30,15); g.clip(); g.stroke(p); g.restore(); } else g.stroke(p);
      g.setLineDash([]); }
    g.restore();
    if(s.eff==='hike'&&!far){ g.beginPath(); g.moveTo(x+7.5,y-13); g.lineTo(x+12,y-6); g.lineTo(x+3,y-6); g.closePath(); g.lineJoin='round'; g.lineWidth=1.6; g.strokeStyle='#fff'; g.stroke(); g.fillStyle='#14532d'; g.fill(); }
    return; }
  if(star){ const k=(far?15:22)/24*(fav?1.25:1); g.save(); g.translate(x-12*k,y-12*k); g.scale(k,k); g.lineJoin='round'; if(!pinStar) pinStar=new Path2D(STARD);
    const line=(w,c)=>{ g.lineWidth=w; g.strokeStyle=c; g.stroke(pinStar); }, ow=fav?8:halo?7:5;
    if(chosen) line(ow+6/k,accent);
    if(s.now) line(9,'rgba(240,120,30,.6)');
    if(fav) line(8+2.4/k,'rgba(0,0,0,.5)');      /* the soft dark edge the page gives a favourite star */
    line(ow,fav?'#fff':halo?'rgba('+halo+',.9)':'rgba(0,0,0,.65)'); g.fillStyle=col; g.fill(pinStar); line(2,ring); g.restore(); }
  else { const r=far?5:8;
    if(s.mine){ g.save(); g.translate(x,y); g.rotate(0.7854); const b=far?1.5:2; g.fillStyle='rgba(0,0,0,.6)'; g.fillRect(-r-1,-r-1,2*r+2,2*r+2); g.fillStyle=ring; g.fillRect(-r,-r,2*r,2*r); g.fillStyle=col; g.fillRect(-r+b,-r+b,2*(r-b),2*(r-b)); g.restore(); }
    else { const hol=!!HOLLOW[s.st], b=hol?(far?2.5:3.5):(far?1.5:2);
      if(halo){ disc(r+4,'rgba('+halo+',.75)'); disc(r+1,'rgba(0,0,0,.6)'); }
      else if(fav){ disc(r+4.5,'rgba(0,0,0,.8)'); disc(r+3,'#fff'); }
      else { if(s.now) disc(r+4,'rgba(240,120,30,.6)'); disc(r+1,'rgba(0,0,0,.6)'); }
      disc(r,hol?col:ring); disc(r-b,hol?'#fff':col); } }
  if(s.eff==='hike'&&!far){ g.beginPath(); g.moveTo(x+7.5,y-13); g.lineTo(x+12,y-6); g.lineTo(x+3,y-6); g.closePath(); g.lineJoin='round'; g.lineWidth=1.6; g.strokeStyle='#fff'; g.stroke(); g.fillStyle='#14532d'; g.fill(); }      /* the peak of a hike, as .hk in app.css */
}
/* One picture of pins for the map as it stands now: the places in list, drawn mag times their size, on a canvas that reaches pad of the
   view beyond each edge. It is laid in the map's own sheet, so a drag moves it for nothing. Used for the stand-in of a pinch (below)
   and for the picture that is always there when "Pins as one picture" is on (dotsPaint).
   Each look a pin can have (kind, star or disc, hollow, far, your mark and so on) is drawn once on a scrap and stamped from there:
   6,000 pins drawn stroke by stroke took 114 ms on a slowed-down phone, and stamped they take a few. A faded pin (one marked
   filmed or skipped) is the whole stamp laid down faint: drawn faint part by part, its ring showed through its middle. */
let stampSig='', stamps=new Map();
/* How much larger than at rest the pins of a picture may be drawn. While the map changes zoom the picture is made again every half
   step with its pins as much larger as the map has grown since it rested (mag), so they grow evenly under the fingers. That had no
   end, and a stamp is as large as its pin: a flight from the 20-mile view to street level (a tap in the list) drew the pins 32 times
   their size from stamps 3,072 pixels a side, 1.4 GB of them in under a second, and from the 50-mile view 256 times. The owner,
   December 26, 2026: "it was filled the screen with icons, froze. I tried to zoom back out, and then it crashed." Now the pins,
   the bubbles and their numbers stop growing at twice their size; where they are put still follows the map all the way. Twice
   keeps a stamp under 200 pixels a side on a phone, a set of them under 20 MB, and once the pins have stopped growing the same
   stamps serve every picture until the map rests. How far is a choice in Settings (pinGrow, in the fold of pins and bubbles: 1
   for not at all, up to 3); anything else that is stored, by a backup or by hand, is read as twice, so no setting can make the
   stamps large again. Test: tools/flight_test.js. */
const pinGrow=()=>{ const g=+pref('pinGrow'); return g>=1&&g<=3?g:2; };
function pinsPicture(list,mag,pad,cls,pane,reuse,tiny,discs,look,size){ const t0=performance.now(), asked=mag; mag=Math.min(mag,pinGrow()); tiny=tiny||1; look=look||'star';      /* asked: how far the map has grown; mag, from here on: how much larger the pins are drawn */
  const css=getComputedStyle(map.getContainer()), ring=(css.getPropertyValue('--pinring')||'').trim()||'#fff', accent=(css.getPropertyValue('--accent')||'').trim()||'#2563eb', far=map.getContainer().classList.contains('zfar');
  const vb=map.getBounds().pad(pad), nwLL=vb.getNorthWest(), nw=map.latLngToLayerPoint(nwLL), se=map.latLngToLayerPoint(vb.getSouthEast()), w=Math.round(se.x-nw.x), h=Math.round(se.y-nw.y), k=Math.min(pad>0.4?2:2.5,window.devicePixelRatio||1,Math.sqrt(12e6/(w*h))), edge=20*mag;      /* never more than 12 million pixels: on a large sharp screen the picture is a little soft sooner than 200 MB */
  /* the picture that is always there is painted over itself when it can be: a new canvas at every rest of the map was 24 MB asked for and thrown away each time */
  const W=Math.round(w*k), H=Math.round(h*k), cv=reuse||document.createElement('canvas'); if(!reuse) cv.className=cls+' leaflet-zoom-animated';
  if(cv.width!==W||cv.height!==H){ cv.width=W; cv.height=H; cv.style.width=w+'px'; cv.style.height=h+'px'; }
  const g=cv.getContext('2d'), rows=[], pts=[]; if(reuse){ g.setTransform(1,0,0,1,0,0); g.globalAlpha=1; g.clearRect(0,0,W,H); }
  /* where each place falls on the picture: the map's own sum (latLngToLayerPoint), written out, because asking the map 5,000 times made 5,000 points to throw away */
  const zz=map.getZoom(), sc=256*Math.pow(2,zz), po=map.getPixelOrigin(), ox=po.x+nw.x, oy=po.y+nw.y, D=Math.PI/180;
  const t1=performance.now(), vq=vb.pad(0.06), bS=vq.getSouth(), bN=vq.getNorth(), bW=vq.getWest(), bE=vq.getEast(), MV=U.moved;      /* most places are nowhere near: they are left out by their degrees, before any sum */
  const lifting=look==='dot'||(look==='icon'&&(!!(discs&&discs.length)||zz<=(+pref('starNear')||0)));      /* zoomed out: the pins are dots, or the bubbles are showing, or the view is no nearer than Settings says the best stay larger (starLift, starNear) */
  for(let i=0;i<list.length;i++){ const t=list[i], m=MV[t.id], la=m?m[0]:t.lat, lo=m?m[1]:t.lon; if(la<bS||la>bN||lo<bW||lo>bE) continue; const sn=Math.sin(Math.max(-85.0511287798,Math.min(85.0511287798,la))*D);
    const x=Math.round(sc*(lo/360+0.5))-ox, y=Math.round(sc*(0.5-Math.log((1+sn)/(1-sn))/(4*Math.PI)))-oy; if(x<-edge||y<-edge||x>w+edge||y>h+edge) continue;
    const lf=lifting?starLift(t):0;
    rows.push([(sel&&sel.id===t.id?2e6:isFav(t.id)?1e6:lf?4e5+lf*1e5:(SUBKIND[t.cat]||t.cat)==='landmark'?-1e6:0)+y,t,x,y,lf]); }      /* the order the pins are stacked in: down the screen, the best places over the rest (a 5 over a 4), favourites and the chosen place on top */
  const ms=mag*tiny, sig=[ring,accent,far,ms,k,look,size,mag,pref('starOut')].join(); if(sig!==stampSig){ stampSig=sig; stamps=new Map(); }
  /* a stamp is no larger than its pin: 6,000 stamps of 96 by 96, mostly air, were 55 million pixels to lay down and took 200 ms on a slowed-down phone */
  const favs=new Set(U.fav||[]), selId=sel?sel.id:'';
  /* a lifted place: the icon of its kind (the key carries the kind, since two kinds of one colour have different icons), px wide on the
     screen whatever "tiny" and "far" make of the other pins, so pinDraw() is asked for the size that comes out as px */
  const stamp=(t,lf)=>{ const my=U.status[t.id]||'', fv=favs.has(t.id), ch=t.id===selId, px=lf?starPx(lf):0, key=(CAT[t.cat]||CAT.landmark)[1]+(t.st==='standing'&&!t.mine?'s':HOLLOW[t.st]?'h':'d')+(t.mine?'m':'')+(t.now?'n':'')+(fv?'f':'')+(ch?'c':'')+(t.eff==='hike'?'k':'')+my+(lf?'L'+lf+(SUBKIND[t.cat]||t.cat):'');
    let s=stamps.get(key); if(!s){ const T=Math.ceil(lf?(px*(fv?1.2:1)+(ch?34:18))*mag*k:(ch?64:!far||fv||look==='icon'?48:look==='star'&&t.st==='standing'&&!t.mine?26:(my==='ok'||my==='asked'||t.now||t.mine)?22:16)*ms*k); s=document.createElement('canvas'); s.width=s.height=T; const sg=s.getContext('2d');
      if(lf){ sg.setTransform(k*mag,0,0,k*mag,T/2,T/2); pinDraw(sg,t,0,0,true,ring,accent,'icon',px/0.72); } else { sg.setTransform(k*ms,0,0,k*ms,T/2,T/2); pinDraw(sg,t,0,0,far,ring,accent,look,size); }
      stamps.set(key,s); } return s; };
  const t2=performance.now(); rows.sort((a,b)=>a[0]-b[0]); const t3=performance.now();
  const lay=a=>{ const my=U.status[a[1].id], faint=my==='filmed'||my==='skip', s=stamp(a[1],a[4]), half=s.width/2; if(faint) g.globalAlpha=0.45;
    g.drawImage(s,Math.round(a[2]*k-half),Math.round(a[3]*k-half)); if(faint) g.globalAlpha=1; pts.push([a[1].id,a[2],a[3],a[4]?starPx(a[4]):0]); };      /* the fourth number: how wide a lifted place was drawn, 0 for the rest */
  const held=[], withDiscs=!!(discs&&discs.length);      /* with bubbles showing, the lifted places are laid after them, each moved to the rim of a bubble it would lie under */
  for(let i=0;i<rows.length;i++){ if(withDiscs&&rows[i][4]) held.push(rows[i]); else lay(rows[i]); }
  /* the numbered discs, painted as app.css draws them (.clus, .c0 to .c4): over the pins, a white edge, the count in the middle */
  const dd=[]; if(discs&&discs.length){ const fm=(css.getPropertyValue('--fm')||'').trim()||'ui-monospace,monospace'; g.textAlign='center'; g.textBaseline='middle';
    for(let i=0;i<discs.length;i++){ const c=discs[i], n=c.ids.length, la=c.la/n, lo=c.lo/n; if(la<bS||la>bN||lo<bW||lo>bE) continue; const sn=Math.sin(la*D), cs=clusSize(n), r=cs[1]/2*mag;
      const x=Math.round(sc*(lo/360+0.5))-ox, y=Math.round(sc*(0.5-Math.log((1+sn)/(1-sn))/(4*Math.PI)))-oy; if(x<-r||y<-r||x>w+r||y>h+r) continue;
      g.beginPath(); g.arc(x*k,(y+1)*k,(r+1.5)*k,0,6.2832); g.fillStyle='rgba(0,0,0,.22)'; g.fill();
      g.beginPath(); g.arc(x*k,y*k,(r-1*mag)*k,0,6.2832); g.fillStyle=DISCCOL[cs[0]]; g.fill(); g.lineWidth=2*mag*k; g.strokeStyle='#fff'; g.stroke();
      g.fillStyle='#fff'; g.font='600 '+Math.round((cs[0]===4?15:cs[0]===3?14:13)*mag*k)+'px '+fm; g.fillText(String(n),x*k,(y+0.5)*k); dd.push({x:x,y:y,r:r,c:c}); } }
  /* A lifted place that would lie under a bubble goes to its rim, on the side its place is on, like a favourite's pin (put() in
     syncMarkers): in the middle it hid the number. Its middle goes just outside the rim. */
  for(let i=0;i<held.length;i++){ const a=held[i]; let dx=0, dy=0;
    for(let j=0;j<dd.length;j++){ const q=dd[j], ex=a[2]+dx-q.x, ey=a[3]+dy-q.y, d=Math.hypot(ex,ey), need=q.r+3*mag; if(d<need){ const ux=d<1?0.7071:ex/d, uy=d<1?-0.7071:ey/d; dx+=Math.round(ux*(need-d)); dy+=Math.round(uy*(need-d)); } }
    a[2]+=dx; a[3]+=dy; lay(a); }
  let pn=map.getPane(pane); if(!pn){ pn=map.createPane(pane); pn.style.zIndex=pane==='pindots'?590:600; pn.style.pointerEvents='none'; }      /* the picture that is always there lies just under the pins that are elements: the chosen place, a favourite, a disc */
  if(!reuse) pn.appendChild(cv); L.DomUtil.setTransform(cv,nw,1);
  return {cv:cv,nwLL:nwLL,seLL:vb.getSouthEast(),nw:nw,z0:map.getZoom(),w:w,h:h,mag:asked,grow:mag,k:k,far:far,tiny:tiny,look:look,pts:pts,discs:dd,at:Date.now(),ms:[t1-t0,t2-t1,t3-t2,performance.now()-t3].map(x=>Math.round(x))};      /* ms: setting up, finding the places, ordering them, stamping them */
}
/* the stand-in for the length of a pinch: the pins that are on the map as elements, which are hidden meanwhile */
function pinchPaint(mag){
  const list=[]; markers.forEach((m,id)=>{ const t=byId(id); if(t) list.push(t); });
  const st=pinsPicture(list,mag,0.35,'pinstand','pinstand');
  if(pinchSt) pinchSt.cv.remove(); else map.getPane('markerPane').classList.add('pinch-on');
  pinchSt=st;
}
/* "Pins as one picture" (the setting dots; the owner, December 21, 2026: "a code refactor for that could be good because there are a
   lot of dots now", and of the 50-mile view, "if we could get the performance to a place where ... it actually ran properly, that
   would be amazing"). Every pin as an element of its own was the cost: at the 50-mile view round Albany 2,700 places are in sight,
   the page held 4,200 pin elements, a frame of a drag took 384 ms and the map 644 ms to settle (phone size, the processor slowed
   four times); the numbered discs and the heat were there to hide that. With the setting on, syncMarkers() hands the places here
   and they are painted on one canvas wider than the view on every side (by half a view on a phone, a quarter on a large screen),
   made again whenever the map comes to rest, the filters change or a place is opened: 16 ms a frame of a drag, 254 ms to settle.
   A drag moves it with the map; a pinch, a zoom or a flight stretches it (pinchFrame, pinchAnim) until it is made again.
   The chosen place and the favourites are still elements, on top: the ring, the pulse, dragging a pin to move it and a
   favourite's place among the discs all stay as they were, and there are never more than a handful.
   A tap is matched to the pin under it by dotAt(): the picture itself takes no taps. */
let dotSt=null, dotList=[], dotDiscs=[];
/* far out a painted pin is smaller still: at the 50-mile view 2,700 pins of the usual far size were a carpet with no map under it. The size is
   chosen when the map is at rest and kept through a pinch, so the pins grow evenly under the fingers and do not jump at a zoom's edge */
function dotsPaint(mag){ mag=mag||1; const z=map.getZoom(), f=Math.min(1,Math.max(0.4,(+pref('dotsTiny')||70)/100)), look=mag!==1&&dotSt?dotSt.look:pinLook(), tiny=mag!==1&&dotSt?dotSt.tiny:(z<7.5?f:z<8.5?Math.round((1+f)*50)/100:1); const sz=map.getSize(); dotSt=pinsPicture(dotList,mag,sz.x*sz.y<600000?0.5:0.25,'pindots','pindots',dotSt?dotSt.cv:null,tiny,dotDiscs,look,iconSize()); }      /* half a view of margin on a phone, a quarter on a large screen: a drag past it makes the picture again (dotsMove) */
function dotsOff(){ if(dotSt){ dotSt.cv.remove(); dotSt=null; } dotList=[]; dotDiscs=[]; dotHover(null); }
/* a drag longer than the picture's margin: it is made again as the view runs off its edge, at most four times a second, so there are pins under the finger all the way */
function dotsMove(){ const d=dotSt; if(!d||d.mag!==1||d.z0!==map.getZoom()||Date.now()-d.at<250) return; if(!L.latLngBounds(d.nwLL,d.seLL).contains(map.getBounds())) dotsPaint(1); }
/* the painted pin under a point of the map's box, or null: the nearest middle within a finger's reach (less for a mouse), and of two as
   near as each other the one painted on top. Only while the picture is true to the map: not half way through a zoom. */
/* A larger pin is a larger thing to tap (the owner, December 27, 2026: "We have the higher rated icons bigger while they're zoomed
   out. They are not easier to click though"). Every pin had one reach, measured to its middle, so a dot under the rim of a lifted
   place took a tap on that place. A lifted place (the fourth number of its point: how wide it was drawn) now reaches to its own
   edge and starTap pixels beyond it (Settings; 14 to begin with, 5 for a mouse), and each pin is judged by how far the tap is from
   it as a share of its own reach: at the same distance the larger pin wins, and a tap right on a dot's middle is still the dot. */
const liftReach=q=>q[3]/2+(finePointer()?5:Math.max(0,+pref('starTap')||0));
function dotAt(cp){ const d=dotSt; if(!d||d.mag!==1||d.z0!==map.getZoom()) return null;
  const lp=map.containerPointToLayerPoint(cp), x=lp.x-d.nw.x, y=lp.y-d.nw.y, R=finePointer()?(d.far?8:11):(d.far?16:20); let best=null, bs=1.000001;
  for(let i=0;i<d.pts.length;i++){ const q=d.pts[i], Rq=q[3]?Math.max(R,liftReach(q)):R, e=((q[1]-x)*(q[1]-x)+(q[2]-y)*(q[2]-y))/(Rq*Rq); if(e<=bs){ bs=e; best=q; } }
  return best?(byId(best[0])||null):null; }
/* the lifted place (starLift) under a point, or null: it is painted over the bubbles, on the rim of one it would lie under, and over the
   dots and the other icons, so it is asked before any of them, within its own width and a little more; a tap on a bubble's number
   is farther from it than that. A tap farther off, outside every bubble, is weighed against the other pins by dotAt(). */
function liftAt(cp){ const d=dotSt; if(!d||d.mag!==1||d.z0!==map.getZoom()) return null; const lp=map.containerPointToLayerPoint(cp), x=lp.x-d.nw.x, y=lp.y-d.nw.y; let best=null, bd=1e9;
  for(let i=0;i<d.pts.length;i++){ const q=d.pts[i]; if(!q[3]) continue; const R=Math.max(12,q[3]/2+5), e=(q[1]-x)*(q[1]-x)+(q[2]-y)*(q[2]-y); if(e<=R*R&&e<=bd){ bd=e; best=q; } }
  return best?(byId(best[0])||null):null; }
/* the painted disc under a point, or null (a disc lies over the pins, so it is asked first) */
function discAt(cp){ const d=dotSt; if(!d||!d.discs.length||d.mag!==1||d.z0!==map.getZoom()) return null; const lp=map.containerPointToLayerPoint(cp), x=lp.x-d.nw.x, y=lp.y-d.nw.y;
  for(let i=d.discs.length-1;i>=0;i--){ const q=d.discs[i]; if((q.x-x)*(q.x-x)+(q.y-y)*(q.y-y)<=(q.r+3)*(q.r+3)) return q; } return null; }
const discLL=q=>{ const n=q.c.ids.length; return L.latLng(q.c.la/n,q.c.lo/n); };
/* under a mouse a painted pin says its name and shows the hand, as a pin that is an element does; a painted disc says how many it stands for */
let dotTip=null, dotTipId='';
function dotHover(s,disc){ const id=s?s.id:disc?'disc '+disc.x+','+disc.y:''; if(id===dotTipId) return; dotTipId=id; if(!map) return; map.getContainer().style.cursor=id?'pointer':'';
  if(dotTip){ map.removeLayer(dotTip); dotTip=null; }
  if(s){ const p=pos(s); dotTip=L.tooltip({direction:'top',offset:[0,-9]}).setLatLng([p.lat,p.lon]).setContent(el('span',{text:s.name})).addTo(map); }
  else if(disc) dotTip=L.tooltip({direction:'top',offset:[0,-disc.r]}).setLatLng(discLL(disc)).setContent(disc.c.ids.length+' places. Tap to zoom in').addTo(map); }
/* Taps and clicks. The picture lies over the old lines and the odd finds, which take clicks of their own, and a station's pin
   stands on its line: so the tap is looked at here first, on its way down to the map, and when a painted pin is under it the
   place is opened and nothing below hears of it. Two taps on one pin within a third of a second go to street level, as a
   double tap on a pin always has (the map's own double tap never sees them). */
let dotTap={id:'',t:0};
function dotsListen(){ const box=map.getContainer(), at=ev=>{ const r=box.getBoundingClientRect(); return L.point(ev.clientX-r.left,ev.clientY-r.top); };
  const mine=ev=>!!dotSt&&!(ev.target&&ev.target.closest&&ev.target.closest('.leaflet-marker-icon,.leaflet-control,.leaflet-popup,.leaflet-tooltip'))&&!(spotting||asking||pickingHome||adding);
  box.addEventListener('click',ev=>{ if(!mine(ev)||(map.dragging&&map.dragging.moved&&map.dragging.moved())) return; const pt=at(ev), up=dotSt?liftAt(pt):null, dc=up?null:discAt(pt), s=up||(dc?null:dotAt(pt)); if(!dc&&!s) return;
    ev.stopPropagation(); const now=Date.now(), id=dc?'disc':s.id, twice=dotTap.id===id&&now-dotTap.t<350; dotTap={id:id,t:now}; map.closePopup();
    if(dc){ if(twice) dblGroup(L.latLngBounds([dc.c.a,dc.c.c],[dc.c.b,dc.c.d]),discLL(dc)); else discTap(dc.c,discLL(dc)); return; }
    if(twice){ const p=pos(s); dblPin(L.latLng(p.lat,p.lon)); } else select(s,false); },true);
  box.addEventListener('dblclick',ev=>{ if(mine(ev)&&(dotTap.id&&Date.now()-dotTap.t<500||discAt(at(ev))||dotAt(at(ev)))) ev.stopPropagation(); },true);      /* the second click above has done it */
  let wait=false; box.addEventListener('mousemove',ev=>{ if(!dotSt){ if(dotTipId) dotHover(null); return; } if(wait||!finePointer()) return; wait=true;
    requestAnimationFrame(()=>{ wait=false; if(!dotSt||dragging||!mine(ev)){ dotHover(null); return; } const pt=at(ev), up=liftAt(pt), dc=up?null:discAt(pt); dotHover(up||(dc?null:dotAt(pt)),dc); }); });
  box.addEventListener('mouseleave',()=>dotHover(null)); }
try{ window.__atlasDotsTest={shut:()=>deselect(),pref:pref,time:()=>{ const a=performance.now(); syncMarkers(); const b=performance.now(); dotsPaint(1); return [Math.round(b-a),Math.round(performance.now()-b)]; }}; window.__atlasDots=()=>{ const d=dotSt; if(!d) return null; const c=q=>{ const lp=L.point(q[1]+d.nw.x,q[2]+d.nw.y), cp=map.layerPointToContainerPoint(lp); return [q[0],cp.x,cp.y,q[3]||0]; };
  return {n:d.pts.length,tiny:d.tiny,look:d.look,pts:d.pts.map(c),discs:d.discs.map(q=>{ const cp=map.layerPointToContainerPoint(L.point(q.x+d.nw.x,q.y+d.nw.y)); return {x:cp.x,y:cp.y,n:q.c.ids.length,r:q.r}; }),nw:[d.nwLL.lat,d.nwLL.lng],z0:d.z0,mag:d.mag,grow:d.grow,growMax:pinGrow(),w:d.w,covers:L.latLngBounds(d.nwLL,d.seLL).contains(map.getBounds()),stamps:stamps.size,ms:d.ms,
    alphaAt:(x,y)=>{ const lp=map.containerPointToLayerPoint([x,y]); return d.cv.getContext('2d').getImageData(Math.round((lp.x-d.nw.x)*d.k),Math.round((lp.y-d.nw.y)*d.k),1,1).data[3]; },
    /* how much is painted within r pixels of a point of the map's box: [width, height, painted pixels], in screen pixels */
    inkBox:(x,y,r)=>{ const lp=map.containerPointToLayerPoint([x,y]), n=Math.round(2*r*d.k), im=d.cv.getContext('2d').getImageData(Math.round((lp.x-d.nw.x-r)*d.k),Math.round((lp.y-d.nw.y-r)*d.k),n,n).data; let x0=n,x1=-1,y0=n,y1=-1,c=0;
      for(let j=0;j<n;j++) for(let i=0;i<n;i++) if(im[(j*n+i)*4+3]>60){ c++; if(i<x0) x0=i; if(i>x1) x1=i; if(j<y0) y0=j; if(j>y1) y1=j; } return c?[Math.round((x1-x0+1)/d.k),Math.round((y1-y0+1)/d.k),Math.round(c/d.k/d.k)]:[0,0,0]; }}; }; }catch(e){}
function pinchFrame(e){
  /* The picture that is always there is its own stand-in, and it follows every change of zoom, not a pinch only: the map flying to a
     place (a tap in the list) changes zoom frame by frame with no pinch, and the picture stood still until the flight was over.
     Under fingers or in flight it is made again when stretched far; a zoom that lands in one step is made again when the map rests. */
  if(dotSt){ const k=map.getZoomScale(map.getZoom(),dotSt.z0); if(e&&(e.pinch||e.flyTo)&&(k>1.4||k<0.7)) dotsPaint(dotSt.mag*k); else L.DomUtil.setTransform(dotSt.cv,map.latLngToLayerPoint(dotSt.nwLL),k); return; }
  if(!e||!e.pinch) return;
  if(!pinchSt){ if(!pref('pinchStand')||!markers.size) return; pinchPaint(1); return; }
  const k=map.getZoomScale(map.getZoom(),pinchSt.z0); if(k>1.4||k<0.7){ pinchPaint(pinchSt.mag*k); return; }
  L.DomUtil.setTransform(pinchSt.cv,map.latLngToLayerPoint(pinchSt.nwLL),k); }
function pinchAnim(e){ const st=dotSt||pinchSt; if(st) L.DomUtil.setTransform(st.cv,map._latLngToNewLayerPoint(st.nwLL,e.zoom,e.center),map.getZoomScale(e.zoom,st.z0)); }      /* the fingers lift: Leaflet glides to a whole zoom step, and the picture glides with it */
function pinchEnd(){ if(!pinchSt) return; pinchSt.cv.remove(); pinchSt=null; map.getPane('markerPane').classList.remove('pinch-on'); }
try{ window.__atlasPinch=()=>pinchSt?{nw:[pinchSt.nwLL.lat,pinchSt.nwLL.lng],z0:pinchSt.z0,w:pinchSt.w,h:pinchSt.h,mag:pinchSt.mag}:null; }catch(e){}
function syncMarkers(){
  if(!map) return;
  const show=new Set(visible.map(s=>s.id)); if(sel) show.add(sel.id);
  const dots=!!pref('dots'), plan=clusterPlan(show), vb=map.getBounds().pad(1), S=vb.getSouth(), N=vb.getNorth(), W=vb.getWest(), E=vb.getEast();
  const all=sites(), want=new Map(), paint=[];
  /* "Pins as one picture": all but the chosen place and the favourites are painted, not made. Every place that passes is handed over,
     near the view or not: the painter leaves out what falls off its canvas, so a long drag or a pinch far out finds its pins without coming back here */
  all.forEach(s=>{ if(!show.has(s.id)||(plan&&!plan.single.has(s.id))) return; if(dots&&!(sel&&sel.id===s.id)&&!isFav(s.id)){ paint.push(s); return; } const p=pos(s);
    if((sel&&sel.id===s.id)||(p.lat>=S&&p.lat<=N&&p.lon>=W&&p.lon<=E)) want.set(s.id,s); });
  if(dots){ dotList=paint; dotDiscs=plan&&plan.groups||[]; dotsPaint(1); } else if(dotSt) dotsOff();      /* the numbered discs are painted with them, so nothing far out is an element either: 450 discs moved one by one were the lag of a pinch at the 100-mile view */
  /* a pin no longer wanted comes off now if it is in or near the view (a filter, a place folded into a disc), and a lot a frame if it is
     off beyond the edges, where nobody sees it go: a zoom step in left some 500 of them to take off at once */
  const vnow=map.getBounds().pad(0.3), going=[];
  markers.forEach((m,id)=>{ if(want.has(id)) return; if(vnow.contains(m.getLatLng())){ map.removeLayer(m); markers.delete(id); } else going.push(id); });
  if(pinPool.size>all.length){ const ids=new Set(all.map(s=>s.id)); pinPool.forEach((m,id)=>{ if(!ids.has(id)) pinPool.delete(id); }); }      /* a place of your own that was deleted */
  /* While the numbered discs are showing, a favourite still has its own pin, but smaller, and a pin that would sit on a disc is
     drawn on its rim, over it: in the middle it hid the number, and pushed clear of the disc it was not plain where the place
     was (the owner, November 21, 2026). The discs on the screen: */
  const discs=plan&&plan.groups.length?plan.groups.map(c=>{ const n=c.ids.length, q=map.latLngToLayerPoint([c.la/n,c.lo/n]); return {x:q.x,y:q.y,r:clusSize(n)[1]/2}; }):null;
  const put=s=>{
    const p=pos(s), far=!!plan&&!plan.heat&&isFav(s.id)&&!(sel&&sel.id===s.id); let dx=0, dy=0;      /* smaller beside the discs' numbers; over the heat there is no number to hide, so full size */
    if(discs&&!(sel&&sel.id===s.id)){ const q=map.latLngToLayerPoint([p.lat,p.lon]); for(const g of discs){ const ex=q.x+dx-g.x, ey=q.y+dy-g.y, d=Math.hypot(ex,ey), need=g.r+(far?2:4);      /* its middle goes just outside the rim, so it sits on the disc's edge like a badge, on the side its place is on, clear of the number. Any pin that stands alone, favourite or not */
        if(d<need){ const ux=d<1?0.7071:ex/d, uy=d<1?-0.7071:ey/d; dx+=Math.round(ux*(need-d)); dy+=Math.round(uy*(need-d)); } } }
    const ic=pinIcon(s,far,dx,dy), sig=ic.options.html+(dx||dy?'|'+dx+','+dy:''); let m=pinPool.get(s.id);
    if(!m){ m=L.marker([p.lat,p.lon],{icon:ic,keyboard:false,riseOnHover:true}); m._sig=sig;
      const tip=el('span',{text:s.name}); m.bindTooltip(tip,{direction:'top',offset:[0,-9]});
      m.on('click',()=>{ if(pickingHome&&pickingHome.id===s.id){ onMapClick({latlng:m.getLatLng()}); return; } if(adding||pickingHome) return; select(byId(s.id)||s,false); });      /* a tap on the pin itself: it is where it should be */
      m.on('dblclick',()=>{ if(adding||pickingHome) return; dblPin(m.getLatLng()); });
      m.on('dragend',()=>{ const q=m.getLatLng(); movePin(s,q.lat,q.lng,'by dragging it'); save(); m.dragging.disable(); banner('Pin moved. It is saved in this browser.',false,3500); refresh(); });
      pinPool.set(s.id,m); }
    else { const q=m.getLatLng(); if(q.lat!==p.lat||q.lng!==p.lon) m.setLatLng([p.lat,p.lon]); if(m._sig!==sig){ m.setIcon(ic); m._sig=sig; } }      /* an icon is rebuilt only when it would look different */
    if(!markers.has(s.id)){ m.addTo(map); markers.set(s.id,m); }
    const zo=sel&&sel.id===s.id?1000:isFav(s.id)?600:(dx||dy)?300:((SUBKIND[s.cat]||s.cat)==='landmark'?-200:0);      /* a pin moved to a disc's rim is drawn over the disc */ if(m._zo!==zo){ m._zo=zo; m.setZIndexOffset(zo); }
  };
  /* New pins go on from the middle of the view outwards, a first lot now and the rest a lot a frame, so the page is never held while
     hundreds are made. All at once, the step from heat or discs to pins put some 800 pins on the map in one go round Albany
     (every place within a screen of the view, there so that a drag shows pins) and held a mid-range phone for about a second:
     the lag the owner felt. A pin already on the map is only brought up to date, which is cheap, so that is done now. A later
     call drops whatever is still waiting. */
  const gen=++pinGen, mid=map.getCenter(), kx=Math.cos(mid.lat*Math.PI/180), later=[];
  want.forEach(s=>{ if((sel&&sel.id===s.id)||markers.has(s.id)) put(s); else { const p=pos(s); later.push([Math.abs(p.lat-mid.lat)+Math.abs(p.lon-mid.lng)*kx,s]); } });
  if(later.length){ later.sort((a,b)=>a[0]-b[0]); let i=0;
    const lot=n=>{ const end=Math.min(later.length,i+n); for(;i<end;i++) put(later[i][1]); };
    const more=()=>{ if(gen!==pinGen) return; lot(PINLOT); if(i<later.length) requestAnimationFrame(more); };
    lot(PINFIRST); if(i<later.length) requestAnimationFrame(more); }
  if(going.length){ let j=0; const off=()=>{ if(gen!==pinGen) return; const end=Math.min(going.length,j+PINLOT*2); for(;j<end;j++){ const m=markers.get(going[j]); if(m){ map.removeLayer(m); markers.delete(going[j]); } } if(j<going.length) requestAnimationFrame(off); }; requestAnimationFrame(off); }
  drawHeat(plan&&plan.heat||null);
  /* the grouped pins are made again only when the groups change, not each time the map is nudged */
  const sig=plan&&!dots?map.getZoom()+'|'+plan.groups.map(c=>c.ids.length+':'+c.la.toFixed(3)+':'+c.lo.toFixed(3)).join():'';
  if(sig===clusSig&&(!sig||clusLayer)) return; clusSig=sig;
  if(clusLayer){ map.removeLayer(clusLayer); clusLayer=null; }
  if(plan&&!dots&&plan.groups.length){ clusLayer=L.layerGroup();
    plan.groups.forEach(c=>{ const n=c.ids.length, cs=clusSize(n), st=cs[0], d=cs[1];      /* colour and size by count, cool to hot (app.css, .clus.c0 to .c4) */
      const m=L.marker([c.la/n,c.lo/n],{keyboard:false,zIndexOffset:-100,icon:L.divIcon({className:'clus c'+st,html:String(n),iconSize:[d,d],iconAnchor:[d/2,d/2]})});
      m.bindTooltip(n+' places. Tap to zoom in',{direction:'top',offset:[0,-d/2]});
      m.on('click',()=>{ if(adding||pickingHome) return; discTap(c,m.getLatLng()); });
      m.on('dblclick',()=>{ if(adding||pickingHome) return; dblGroup(L.latLngBounds([c.a,c.c],[c.b,c.d]),m.getLatLng()); });
      m.addTo(clusLayer); });
    clusLayer.addTo(map); }
}
/* a tap on a numbered disc always goes closer. A disc that took in its neighbours can cover ground as wide as the view, and fitting that would not move the map at all */
function discTap(c,ll){ const z0=map.getZoom(), B=L.latLngBounds([c.a,c.c],[c.b,c.d]).pad(0.25); dblFrom={t:Date.now(),z:z0};
  if(map.getBoundsZoom(B)>z0) map.fitBounds(B,{maxZoom:Math.max(z0+2,CLUSZ+1)}); else map.setView(ll,z0+1); }
function drawHome(){ if(!map) return; if(homeMarker){ map.removeLayer(homeMarker); homeMarker=null; } if(!homePicked()) return; const H=homeObj();
  homeMarker=L.marker([H.lat,H.lon],{interactive:false,keyboard:false,zIndexOffset:-500,icon:L.divIcon({className:'pinwrap',html:'<span class="homepin">H</span>',iconSize:[24,24],iconAnchor:[12,12]})}).addTo(map); }
function drawSel(){
  if(!map) return; selShapes.forEach(x=>map.removeLayer(x)); selShapes=[];
  if(!sel) return; const p=pos(sel), acc=getComputedStyle(document.documentElement).getPropertyValue('--accent').trim()||'#a33a24';
  selShapes.push(L.circle([p.lat,p.lon],{radius:(PREC[sel.prec]||PREC.site)[2],color:acc,weight:1.5,dashArray:'5 5',fill:false,interactive:false}).addTo(map));
  if(sel.th){ selShapes.push(L.polyline([[sel.th[0],sel.th[1]],[p.lat,p.lon]],{color:'#1f5fbf',weight:2,dashArray:'2 6',interactive:false}).addTo(map));
    const tm=L.marker([sel.th[0],sel.th[1]],{keyboard:false,icon:L.divIcon({className:'pinwrap',html:'<span class="thpin">P</span>',iconSize:[20,20],iconAnchor:[10,10]})}).addTo(map);
    tm.bindTooltip(el('span',{text:'Park: '+(sel.thn||'trailhead')}),{direction:'top',offset:[0,-8]}); selShapes.push(tm); }
}
/* The old map's strength, floating just above the layer bar (the owner, November 28, 2026: "maybe we could have that slider show up ... right
   above the little grab bar ... an option to change the opacity and maybe even an option to toggle it on and off that disappears after like
   10 seconds of not using it"). It comes up when a place's old sheet is laid over the map and goes six seconds after the last touch; its
   switch takes the sheet off and puts it back without the control going away. Map options keeps a Strength slider for good. */
const HISTF_MS=6000; let histfT=null;      /* ten seconds at first; the owner, the same evening: "I think it could be lowered to 6" */
function histFloat(show){ const f=$('#histf'); if(!f) return; clearTimeout(histfT);
  if(!show||!sel||!sel.tm){ f.hidden=true; lightFloat(); return; }
  f.querySelector('.hl').textContent=sel.tm.y+' map'; $('#histf-op').value=String(U.ui.histOp);
  const b=$('#histf-on'); b.setAttribute('aria-pressed',String(!!U.ui.hist)); b.textContent=U.ui.hist?'On':'Off'; b.title=U.ui.hist?'Take the old map off':'Lay the old map over the map';
  f.hidden=false; lightFloat(); histfT=setTimeout(()=>{ f.hidden=true; lightFloat(); },HISTF_MS); }
{ const f=$('#histf'); if(f){
  $('#histf-op').addEventListener('input',e=>{ U.ui.histOp=Math.min(1,Math.max(0.1,+e.target.value||0.8)); save(); if(histLayer) histLayer.setOpacity(U.ui.histOp); const o=document.getElementById('hist-op'); if(o) o.value=String(U.ui.histOp); histFloat(true); });
  $('#histf-on').addEventListener('click',()=>{ U.ui.hist=!U.ui.hist; save(); showHist(); syncBar(); const c=document.getElementById('hist-on'); if(c) c.checked=!!U.ui.hist; histFloat(true); });
  f.addEventListener('pointerdown',()=>{ if(!f.hidden) histFloat(true); }); } }
function showHist(){
  if(!map) return; if(histLayer){ map.removeLayer(histLayer); histLayer=null; }
  if(!sel||!sel.tm) histFloat(false);
  if(!sel||!U.ui.hist||!sel.tm) return; const who=sel, b=sel.tm.b;
  topoSrc(who).then(src=>{ if(sel!==who||!U.ui.hist) return;
    if(!src){ if(AT) banner(navigator.onLine===false?'This place\'s old map is not on the phone yet. It needs a signal the first time.':'The old map for this place could not be loaded.',true,6000); return; }
    if(histLayer) map.removeLayer(histLayer);
    histLayer=L.imageOverlay(src,[[b[0],b[1]],[b[2],b[3]]],{pane:'hist',opacity:U.ui.histOp,interactive:false}).addTo(map); histFloat(true); });
}
function onMapClick(e){
  if(spotting){ if(finePointer()) spotDrop(e.latlng.lat,e.latlng.lng); return; }      /* on a phone only the Drop button drops: a slip of the thumb is not a spot */
  if(asking){ setAsking(false); whoPopup({lat:e.latlng.lat,lon:e.latlng.lng}); return; }
  if(typeof pickingHome==='function'){ const f=pickingHome; tapStop(); f(e.latlng.lat,e.latlng.lng); return; }      /* "Tap the building" (phTap) */
  if(pickingHome){ pickingHome=false; stage.classList.remove('adding'); $('#addbar').hidden=true; setSpot(e.latlng.lat,e.latlng.lng); return; }
  if(adding){ placeAt(e.latlng.lat,e.latlng.lng); return; }
  if(pref('heat')&&map.getZoom()<=heatTop()) heatTap(e.latlng);
}
function scoutLinks(p,town){
  const c=p.lat.toFixed(5)+','+p.lon.toFixed(5);
  return [
    ['Google Maps','https://www.google.com/maps/search/?api=1&query='+c],
    ['Google satellite','https://www.google.com/maps/@?api=1&map_action=map&center='+c+'&zoom=18&basemap=satellite'],
    ['Street View','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint='+c],
    ['Google Earth 3D','https://earth.google.com/web/@'+c+',0a,700d,35y,0h,45t,0r'],
    ['Old air photos','https://www.historicaerials.com/location/'+p.lat.toFixed(5)+'/'+p.lon.toFixed(5)+'/1952/17'],
    ['Old topo maps','https://ngmdb.usgs.gov/topoview/viewer/#15/'+p.lat.toFixed(4)+'/'+p.lon.toFixed(4)],
    ['OpenHistoricalMap','https://www.openhistoricalmap.org/#map=16/'+p.lat.toFixed(5)+'/'+p.lon.toFixed(5)],
    town?['Sanborn fire maps','https://www.loc.gov/collections/sanborn-maps/?q='+encodeURIComponent(town+' New York')]:null
  ].filter(Boolean);
}
/* The box a long press or a right click opens: a small one (the owner, November 23, 2026). The coordinates are one small line that
   copies; Add and Send side by side; the three maps he uses in one row; the rest under "More", which a desktop opens by itself.
   Which of Add and Send is which is said in each button's own hint and no longer in a paragraph. "Measure drive times from here"
   is gone from here: the start place is chosen on the Places tab. On a map too short to hold the box above the point (the map
   dragged down to its strip) it sits flat against the top of the map instead of becoming a scrolling bubble, with a ring on the spot. */
let ctxFlat=null;
function ctxFlatOff(){ if(!ctxFlat) return; ctxFlat.box.remove(); if(map){ map.removeLayer(ctxFlat.mark); map.off('click popupopen',ctxFlatOff); } ctxFlat=null; }
function ctxClose(){ ctxFlatOff(); if(map) map.closePopup(); }
function onContext(e){
  ctxClose();
  const p={lat:e.latlng.lat,lon:e.latlng.lng}; const box=el('div',{class:'ctx spot'});
  const cb=el('button',{class:'ctx-ll',type:'button',title:'Copy these coordinates','aria-label':'Copy the coordinates '+ll(p)},ll(p)); cb.addEventListener('click',()=>copy(ll(p),cb)); box.append(cb);
  const add=el('button',{class:'btn sm',type:'button',title:'Add a place of your own here. It stays on this device.','aria-label':'Add to my places',onclick:()=>{ ctxClose(); quickAdd({lat:+p.lat.toFixed(6),lon:+p.lon.toFixed(6)}); }},'+ My places');
  const send=spotLink('',p.lat,p.lon,'','Send to Atlas'); send.title='Send this spot to the public Atlas, the map everyone sees. A short form opens with these coordinates filled in; what you send is checked before it goes on.'; send.setAttribute('aria-label','Send this spot to the public Atlas');
  box.append(el('div',{class:'ctx-row two'},add,send));
  /* with a place open: put its pin on this spot (the owner, December 1, 2026: "Move a pin from the push-and-hold menu, then send it to
     the Atlas as a fix"). It is saved on this device as a dragged pin is; for a place on the Atlas the page then opens "Problem?" with
     "The pin is in the wrong spot" ticked and the coordinates written in, ready to send. The line names the place, so it says what it
     is about wherever it is pasted. */
  if(sel){ const s=sel; box.append(el('button',{class:'btn sm',id:'ctx-move',type:'button',title:'Puts the pin of the open place on this spot, on this device. For a place on the Atlas you can then send the fix.',onclick:()=>{ ctxClose();
      movePin(s,p.lat,p.lon,'from the push-and-hold menu'); save(); if(!s.mine){ probFill={id:s.id,why:'The pin is in the wrong spot',note:'The right spot for '+String(s.name).slice(0,80)+' is '+ll(p)+' (the pin was moved on the map).'}; tabNow={id:s.id,k:'prob'}; }
      refresh(); select(s,false); banner(s.mine?'Pin moved.':'Pin moved on this device. To fix it for everyone, send the report that is open below.',false,7000);
      if(!s.mine) setTimeout(()=>{ const d=document.getElementById('prob'), b=d&&(d.querySelector('.sharebox')||d); if(b) b.scrollIntoView({block:'nearest'}); },350); }}      /* to the Send buttons, not the top of the report: on a short sheet (a small phone, a desktop window with a side panel open) they were below the edge and the report looked as if it could not be sent (the owner, December 13, 2026) */,'Move the pin of '+String(s.name).slice(0,24)+' here')); }
  const S=scoutLinks(p), by=n=>S.find(l=>l[0]===n), lk=(n,label)=>{ const a=ext(by(n)[1],label||n,'btn sm'); if(label) a.title=n; return a; };
  box.append(el('div',{class:'ctx-row three'},lk('Google Maps'),lk('Street View'),lk('Google Earth 3D','Earth 3D')));
  const more=el('details',{class:'ctxmore'},el('summary',{text:'More'})); more.open=!!(window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)').matches);
  more.append(el('div',{class:'ctx-row two'},lk('Google satellite'),lk('Old air photos')));
  if(!schematic) more.append(el('button',{class:'btn sm',type:'button',onclick:()=>{ ctxClose(); whoPopup(p); }},'Whose land is it?'));
  box.append(more);
  /* how tall will it be? measured off the page, at the width it will have */
  const probe=el('div',{style:'position:absolute;left:-9999px;top:0;width:252px;font-size:13px'},box); document.body.append(probe); const h=box.offsetHeight; box.remove(); probe.remove();
  const mh=map.getSize().y;
  if(mh<h+62){
    const x=el('button',{class:'ctx-x',type:'button','aria-label':'Close',onclick:ctxClose},'\u00d7'), flat=el('div',{class:'ctxflat'},x,box);
    L.DomEvent.disableClickPropagation(flat); L.DomEvent.disableScrollPropagation(flat); $('#map').append(flat);
    const mark=L.circleMarker(e.latlng,{radius:9,color:'#ff2d95',weight:3,fill:false,interactive:false,className:'ctxmark'}).addTo(map);
    ctxFlat={box:flat,mark}; setTimeout(()=>{ if(ctxFlat&&ctxFlat.box===flat) map.on('click popupopen',ctxFlatOff); },0);      /* a tap on the map, or anything else opening, puts it away */
    return; }
  const pop=L.popup({maxWidth:252,minWidth:252,maxHeight:Math.max(150,mh-40)}).setLatLng(e.latlng).setContent(box).openOn(map);
  more.addEventListener('toggle',()=>pop.update());
}

/* ---------- views ---------- */
let view='list', cameFrom='list';
function showView(v){ if(v!==view){ dlog('view',v); searchEnd('view'); } view=v; { const mb=$('#mapback'); if(mb) mb.hidden=v!=='detail'; } if(v!=='detail'){ dropFormPin(); tapStop(); } if(v==='list'&&listFrom!==nearFrom()){ if(F.max) refresh(); else renderList(); }      /* the position changed while another tab was open */
  ['list','detail','trip','log','guide','near'].forEach(k=>{ $('#v-'+k).hidden=(k!==v); });
  $('#tab-list').setAttribute('aria-selected',String(v==='list'||v==='detail')); $('#tab-trip').setAttribute('aria-selected',String(v==='trip')); $('#tab-guide').setAttribute('aria-selected',String(v==='guide')); $('#tab-log').setAttribute('aria-selected',String(v==='log')); $('#tab-near').setAttribute('aria-selected',String(v==='near'));
  nmCompass(v==='near'); if(v==='near'){ nmEnsure(true); renderNear(); if(NM.org==='me'&&geo.id===null&&U.last&&map) locate(); }
  if(v==='trip') renderTrip(); if(v==='guide') renderGuide(); if(v==='log') renderLog(); }
function refresh(){ buildFilters(); renderList(); spotCard(); syncMarkers(); $('#trip-n').textContent=tripStops().length; if(view==='trip') renderTrip(); }      /* the count is of the stops the tab lists: a stop at a place that has left the map is kept, and not counted */
/* A place whose write-up is not here yet: fetch it, then open the place. It is a fraction of a second with a signal and no time
   at all once the file is kept, so the page says nothing unless it takes longer than a quarter of a second; with no signal it
   says so and offers to try again. SELW is the place being waited for: opening another, or going back, drops it. */
let SELW=null;
function selWait(s,fly){ SELW=s; const t=setTimeout(()=>{ if(SELW===s) selWaiting(s,false,fly); },250);
  need(s).then(()=>{ clearTimeout(t); if(SELW===s){ SELW=null; select(s,fly); } },()=>{ clearTimeout(t); if(SELW===s) selWaiting(s,true,fly); }); }
function selWaiting(s,failed,fly){ const v=$('#v-detail'); if(view!=='detail') cameFrom=view; v.textContent=''; v.scrollTop=0;
  v.append(el('div',{class:'pad',id:'d-wait'},el('button',{class:'btn sm',type:'button',onclick:()=>{ SELW=null; deselect(); }},'\u2190 Back'),el('h2',{text:s.name,style:'margin:14px 0 4px'}),el('p',{class:'snote',text:[s.town,s.years].filter(Boolean).join(' \u00b7 ')}),
    failed?el('p',{id:'d-wait-fail',text:'Its write-up could not be fetched: there seems to be no connection. Its pin is on the map.'}):el('p',{class:'snote',text:'Fetching its write-up\u2026'}),
    failed?el('button',{class:'btn pri',type:'button',id:'d-wait-again',onclick:()=>selWait(s,fly)},'Try again'):null));
  showView('detail'); }
function select(s,fly){ if(s&&!whole(s)){ selWait(s,fly); return; } SELW=null;
  if(s&&(!sel||sel.id!==s.id)){ dlog('open',s.id); closeMedia(); }   /* another place was opened: the picture card would sit on top of its page */
  if(view!=='detail') cameFrom=view;      /* Back goes back there (backFromPlace) */
  if(pickingHome&&pickingHome.id&&pickingHome.id!==s.id) tapStop();
  dropFormPin(); sel=s; renderDetail(s); showView('detail'); syncMarkers(); drawSel(); showHist();
  document.querySelectorAll('#list .item.cur').forEach(n=>n.classList.remove('cur'));
  if(map&&fly!==null){ const p=pos(s), z=Math.max(map.getZoom(),s.prec==='area'?14:15); if(fly) map.flyTo([p.lat,p.lon],z,{duration:0.8}); else map.panTo([p.lat,p.lon]); }
  try{ history.replaceState(null,'','#'+s.id); }catch(e){ try{ location.hash=s.id; }catch(x){} }
}
/* ---------- a random place ----------
   The owner, December 27, 2026: "We need a random place button. Maybe it can be weighted towards higher rated, but not too strongly. Like, I
   don't want it to only show 5-star places. I don't want it to only show 4-star places, but like, I'd like the rest of them to at least be
   like more common than 1 stars. A lot of the 2s I've looked at have been interesting enough."
   "Random", in the bar under the map beside Me, opens one place of those the list would hold: match() decides, so the filters, the search
   box and the switches do, and "a random covered bridge in Vermont" is Filters and then Random. A reader's own pins are never drawn.
   Each place has a weight: randLean to the power of its stars less one (Settings, under Map: 1 is not at all, then 1.5, 2 to begin with,
   3.5). Every place of the Atlas has stars; what has none is a thin pin or a lead from a layer the reader switched on, and it counts as one
   star, so a switched-on layer of markers does not crowd the draw. With 2, of the 28,000 places of December 2026, about one draw in three is a two,
   one in two a three, one in ten a four and one in eighty a one. A place that was drawn waits until the rest have had their turn (the last
   300 are remembered for as long as the page is open, or all but one of a pool smaller than that).
   Test: tools/random_test.js. */
const RAND={seen:[]};
function randWeight(s){ const n=starN(s)||1, k=Math.max(1,+pref('randLean')||1); return Math.pow(k,n-1); }
function randPool(){ return sites().filter(s=>!s.mine&&match(s)); }
function randPick(pool,rnd,seen){ if(!pool||!pool.length) return null;
  let P=seen&&seen.size?pool.filter(s=>!seen.has(s.id)):pool; if(!P.length) P=pool;      /* every one has had its turn: start over */
  let sum=0; const w=P.map(s=>(sum+=randWeight(s)));      /* running totals: the place whose total first passes the number drawn */
  const x=(rnd||Math.random)()*sum; let lo=0, hi=w.length-1; while(lo<hi){ const m=(lo+hi)>>1; if(w[m]>x) hi=m; else lo=m+1; }
  return P[lo]; }
function randGo(){ if(adding||pickingHome||spotting||asking) return;      /* the map is waiting for a tap of another kind */
  const pool=randPool(), on=activeCount();
  if(!pool.length){ banner(on?'No place matches the filters that are on, so there is none to draw.':'No place to draw from yet.',false,5000); return; }
  const keep=Math.min(300,pool.length-1); if(RAND.seen.length>keep) RAND.seen=RAND.seen.slice(RAND.seen.length-keep);
  const s=randPick(pool,Math.random,new Set(RAND.seen)); if(!s) return;
  RAND.seen.push(s.id); dlog('random',s.id);
  if(on) banner('One of the '+pool.length.toLocaleString('en-US')+' place'+(pool.length===1?'':'s')+' your filters allow.',false,3500);      /* so a run of churches is no puzzle */
  select(s,true); }
/* Back on a place page: to the Near or Trip tab when the place was opened from there, otherwise to the Places list */
function backFromPlace(){ const to=cameFrom; deselect(); if(to==='near'||to==='trip') showView(to); }
function deselect(){ SELW=null; cameFrom='list'; sel=null; drawSel(); showHist(); syncMarkers(); showView('list'); renderList(); try{ history.replaceState(null,'','#'); }catch(e){} }

/* ---- a photo at the top of a place page ----
   Taken when the page opens from the place's Wikipedia article: the picture Wikipedia itself chose for the article
   (pageimages, free licences only), shown only when the article is about this place (photoFits: coordinates near the
   pin, which also keeps out a person's portrait, and a shared word in the names), and only when the file's page (asked of
   Wikipedia, which answers for Commons files too) gives the photographer and licence for the credit.
   Drawings of maps, seals and flags (an .svg file, or a name that says so) are skipped. Setting: wikiPhotos. */
const PHOTO=new Map();
function wikiTitle(s){ for(const l of s.links||[]){ const u=Array.isArray(l)?l[1]:String(l); const m=/^https?:\/\/en\.(?:m\.)?wikipedia\.org\/wiki\/([^#?]+)/.exec(u||''); if(!m) continue;
    let t; try{ t=decodeURIComponent(m[1]).replace(/_/g,' '); }catch(e){ continue; }
    if(/^(list of|lists of|national register of historic places listings)/i.test(t)||t.includes(':')) continue;   /* a list's picture is of some other place */
    return t; } return null; }
/* the photographer's name out of Commons' Artist field, which is HTML and sometimes a whole banner: parsed with DOMParser,
   which loads none of the images in it; a long banner gives way to its first link to a user page */
/* is the article about this place? Many places link the article on their town, whose picture is a skyline. So the
   article's coordinates must be within 1 km of the pin, and its title must share a word with the place's names that is
   not a word of the town, the state or a common word of building names. */
const PH_COMMON=new Set('the and of at on in new york north south east west upper lower old great little county city town village historic district site former saint street avenue road park building house hall church school mill works company station state national'.split(' '));
const phWords=t=>String(t||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').split(/[^a-z0-9]+/).filter(w=>w.length>=3&&!PH_COMMON.has(w));
function photoFits(s,title,co){ if(!co||!isFinite(co.lat)||!isFinite(co.lon)) return false;
  if(L.latLng(s.lat,s.lon).distanceTo([co.lat,co.lon])>1000) return false;
  const all=t=>' '+String(t||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/&/g,' and ').split(/[^a-z0-9]+/).filter(Boolean).join(' ')+' ';
  const tt=all(title.replace(/\s*\(.*\)\s*$/,''));
  if(tt.trim().includes(' ')&&(all(s.name).includes(tt)||all(s.name2).includes(tt))) return true;   /* the whole title is in the name: Altamont station */
  const town=new Set(phWords(s.town)), mine=new Set([...phWords(s.name),...phWords(s.name2)].filter(w=>!town.has(w)));
  return phWords(title.replace(/\s*\(.*\)\s*$/,'')).some(w=>!town.has(w)&&mine.has(w)); }
/* a credit sometimes carries the photographer's e-mail address: the name is credit enough */
const noMail=t=>String(t||'').replace(/[\s,;:·|\/-]*[(<\[]?\s*(?:mailto:)?[\w.+-]+@[\w-]+(?:\.[\w-]+)+\s*[)>\]]?/g,'').replace(/\s+/g,' ').replace(/^[\s,;:·|\/-]+|[\s,;:·|\/-]+$/g,'');
function photoBy(h){ const d=new DOMParser().parseFromString('<body>'+String(h||'')+'</body>','text/html').body; const t=noMail((d.textContent||'').replace(/\s+/g,' ').trim());
  if(t&&t.length<=70) return t;
  const a=[...d.querySelectorAll('a')].find(x=>/User:/.test(x.getAttribute('href')||'')&&noMail(x.textContent)); if(a) return noMail(a.textContent).slice(0,70);
  return (!t||d.querySelector('table,img,figure'))?'':t.slice(0,68).replace(/\s+\S*$/,'')+'…'; }      /* a long plain credit (an archive's full name) is cut short; a banner with no name in it gives nothing */
/* Most places' photo details are gathered ahead of time (tools/photos.py -> data/photos.json): the picture's address and size and
   whose it is, or 0 for "looked, nothing usable". The file is fetched once, in a quiet moment after the page opens, and then a
   place page shows its picture at once, with its room already kept, and asks Wikipedia nothing. A place the file does not
   hold (written since it was made) is asked for as before. */
let PHX=null, PHXX={}, phxWait=null;
function phxLoad(){ if(!phxWait) phxWait=(AT?AT.fetch('data/photos.json'):fetch('data/photos.json'+VQ)).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); }).then(j=>{ PHX=(j&&j.p)||{}; PHXX=(j&&j.x)||{}; }).catch(()=>{ PHX={}; }).then(()=>{ try{ oddReset(); }catch(e){} }); return phxWait; }
/* Where a stored picture is from, by its page (tools/photo_find.py holds the list of sources and their rules). The owner's own
   photographs are kept in the repository (source/photos/own/), so their address is given from the Atlas's own, wherever the page runs. */
const PHOTO_FROM=[[/commons\.wikimedia\.org/,'Wikimedia Commons'],[/(^|\.)loc\.gov\//,'Library of Congress'],[/^source\/photos\/own\//,'Lost & Hidden Atlas']];
const phxAbs=u=>{ if(/^https?:/.test(u)) return u; try{ return new URL(u,(AT&&AT.base)||document.baseURI).href; }catch(e){ return u; } };
const phxOf=s=>{ const v=PHX&&PHX[s.id]; return Array.isArray(v)?{src:phxAbs(v[0]),w:v[1],h:v[2],who:v[3],lic:v[4],page:phxAbs(v[5]),where:(PHOTO_FROM.find(x=>x[0].test(v[5]))||[0,'Wikipedia'])[1],title:v[6]}:v===0?0:undefined; };
/* A place's gallery (the owner, December 7, 2026: "a small gallery would be good, id like to have multiple pictures per place"). The photo
   list carries a place's further photographs as x: {place id: [[address, width, height, who, licence, page, words, odd, lat, lon], ...]}
   (tools/ownphoto.py add --more; tools/photo_inbox.py take --more). They are shown after the place's first picture: a counter, two
   arrows and a swipe on the page, the same in the large view. "odd" marks an odd find at the place (a statue by the door, a carved
   stone, a railing): labelled on the page and, with a position of its own, a small dot on the map when zoomed right in (drawOdd),
   which opens the place at that photograph. Test: tools/gallery_test.js. */
const galRow=v=>({src:phxAbs(v[0]),w:v[1],h:v[2],who:v[3],lic:v[4],page:phxAbs(v[5]),where:(PHOTO_FROM.find(x=>x[0].test(v[5]))||[0,'Lost & Hidden Atlas'])[1],title:'',cap:v[6]||'',odd:!!v[7],lat:v[8],lon:v[9],old:v[10]||''});
/* An old view of a town (tools/oldview.py; the owner, December 11, 2026: "an old photo of them, like an early 1900s, mid 1800s photo, showing
   the old town"): a gallery row with an eleventh value, when it was taken as its own record says ('about 1905'). It is labelled "Old view"
   and its words begin with that time. */
const galOldWords=ph=>ph.old?ph.old.charAt(0).toUpperCase()+ph.old.slice(1)+(ph.cap?': '+ph.cap:''):ph.cap;
const galTags=ph=>[ph.odd?el('span',{class:'tag galodd',text:'Odd find'}):null,ph.old?el('span',{class:'tag galold',text:'Old view'}):null].filter(Boolean);
const galMore=s=>((PHXX&&PHXX[s.id])||[]).map(galRow);
const GALI=new Map(); let GALWANT=null;      /* which photograph of a place was last shown; and the one a dot on the map asked for */
const phAlt=ph=>(ph.old?'Old view, '+ph.old+(ph.cap?': '+ph.cap:''):'')||ph.cap||(ph.title?'Photograph from the Wikipedia article '+ph.title:'Photograph of this place from '+(ph.where||'Wikimedia Commons'));
try{ window.__atlasPhotoMore=(id,rows)=>{ PHXX[id]=rows; oddReset(); }; window.__atlasPhotoOf=s=>{ const k=phxOf(s); return k===0?0:k?1:undefined; }; }catch(e){}
function placePhoto(s){ if(PHOTO.has(s.id)) return PHOTO.get(s.id);
  if(!PHX){ return phxLoad().then(()=>placePhoto(s)); }
  { const k=phxOf(s); if(k!==undefined) return Promise.resolve(k||null); }
  const t=wikiTitle(s); if(!t) return Promise.resolve(null);
  const q=(base,o)=>fetch(base+'?'+new URLSearchParams(Object.assign({action:'query',format:'json',origin:'*'},o))).then(r=>{ if(!r.ok) throw new Error('http '+r.status); return r.json(); });
  const pr=q('https://en.wikipedia.org/w/api.php',{redirects:'1',prop:'pageimages|coordinates',piprop:'thumbnail|name',pithumbsize:'900',pilicense:'free',titles:t}).then(j=>{
      const pg=Object.values((j.query||{}).pages||{})[0]||{};
      if(!pg.coordinates||!pg.thumbnail||!pg.pageimage||!photoFits(s,pg.title||t,pg.coordinates[0])) return null;
      if(/\.svg$/i.test(pg.pageimage)||/(^|[^a-z])(map|locator|location|seal|flag|logo|coat[ _]of[ _]arms|diagram|plan)([^a-z]|$)/i.test(pg.pageimage)) return null;
      return q('https://en.wikipedia.org/w/api.php',{prop:'imageinfo',iiprop:'extmetadata|url',iiextmetadatafilter:'Artist|LicenseShortName',titles:'File:'+pg.pageimage}).then(c=>{   /* Wikipedia answers for Commons files too: one site to ask */
        const f=Object.values((c.query||{}).pages||{})[0]||{}, ii=(f.imageinfo||[])[0], m=ii&&ii.extmetadata||{};
        const who=photoBy((m.Artist||{}).value), lic=photoBy((m.LicenseShortName||{}).value);
        if(!ii||!who||!lic) return null;           /* no credit, no picture */
        return {src:pg.thumbnail.source,w:pg.thumbnail.width,h:pg.thumbnail.height,who:who,lic:lic,page:ii.descriptionurl||('https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(pg.pageimage)),where:/commons\.wikimedia\.org/.test(ii.descriptionurl||'commons.wikimedia.org')?'Wikimedia Commons':'Wikipedia',title:pg.title}; }); })
    .catch(()=>{ PHOTO.delete(s.id); return null; });   /* a failure is asked again next time */
  PHOTO.set(s.id,pr); return pr; }
/* a tap on the picture: the same photo large over the page, with its credit; a tap anywhere (or Escape) puts it away.
   A bigger copy (1280 px, one of the sizes Wikimedia serves) is asked for where the address is a Wikimedia thumbnail; if that fails the copy already shown is used. */
/* The picture, large. It can be pinched bigger (up to 6 times), slid about with one finger, and double-tapped bigger or back; a mouse
   wheel does the same. The page itself never zooms (vvFit), so this is done by hand: PZ holds the size and the shift of the picture. */
const PZ={k:1,x:0,y:0,pts:new Map(),moved:false,last:0,tapT:0};
function pzSet(k,x,y){ const n=$('#photobig'), i=n&&n.querySelector('img'); if(!i) return; k=Math.max(1,Math.min(6,k));
  const mx=Math.max(0,(i.offsetWidth*k-n.clientWidth)/2+(k>1?40:0)), my=Math.max(0,(i.offsetHeight*k-n.clientHeight)/2+(k>1?40:0));
  PZ.k=k; PZ.x=k===1?0:Math.max(-mx,Math.min(mx,x)); PZ.y=k===1?0:Math.max(-my,Math.min(my,y));
  i.style.transform=k===1?'':'translate('+PZ.x+'px,'+PZ.y+'px) scale('+k+')'; n.classList.toggle('zoomed',k>1);
  if(k>1.5&&i.dataset.more){ const more=i.dataset.more, was=i.src; delete i.dataset.more; const t=new Image(); t.onload=()=>{ if(i.src===was) i.src=more; }; t.src=more; } }
/* make the picture k times its first size, keeping the point (fx,fy) of the screen under the finger */
function pzAt(k,fx,fy){ const n=$('#photobig'), i=n.querySelector('img'); k=Math.max(1,Math.min(6,k));
  const cx=i.offsetLeft+i.offsetWidth/2, cy=i.offsetTop+i.offsetHeight/2, r=k/PZ.k; pzSet(k,fx-cx-(fx-cx-PZ.x)*r,fy-cy-(fy-cy-PZ.y)*r); }
function photoBig(ph,list,ix,onStep){ let n=$('#photobig');
  if(!n){ n=el('div',{id:'photobig',hidden:true,role:'dialog','aria-label':'The photograph, larger'}); document.body.append(n);
    const shut=()=>{ n.hidden=true; PZ.pts.clear(); clearTimeout(PZ.tapT); };
    document.addEventListener('keydown',e=>{ if(e.key==='Escape') shut(); });
    n.addEventListener('click',e=>{ if(e.target.closest('.pbx')) shut(); });
    const two=()=>{ const [a,b]=[...PZ.pts.values()]; return {d:Math.hypot(a.x-b.x,a.y-b.y)||1,x:(a.x+b.x)/2,y:(a.y+b.y)/2}; };
    n.addEventListener('pointerdown',e=>{ if(e.target.closest('a,button')) return; PZ.pts.set(e.pointerId,{x:e.clientX,y:e.clientY}); if(PZ.pts.size===1) PZ.moved=false; else PZ.moved=true; if(PZ.pts.size===2) PZ.g=two(); });
    n.addEventListener('pointermove',e=>{ const q=PZ.pts.get(e.pointerId); if(!q) return; const dx=e.clientX-q.x, dy=e.clientY-q.y;
      if(PZ.pts.size===1){ if(!PZ.moved&&Math.hypot(dx,dy)<8) return; PZ.moved=true; q.x=e.clientX; q.y=e.clientY; if(PZ.k>1) pzSet(PZ.k,PZ.x+dx,PZ.y+dy); return; }
      q.x=e.clientX; q.y=e.clientY; if(PZ.pts.size===2){ const g=two(); pzAt(PZ.k*g.d/PZ.g.d,g.x,g.y); pzSet(PZ.k,PZ.x+g.x-PZ.g.x,PZ.y+g.y-PZ.g.y); PZ.g=g; } });
    const up=e=>{ if(!PZ.pts.delete(e.pointerId)) return; if(PZ.pts.size||PZ.moved||e.type==='pointercancel') return; const now=Date.now();
      if(now-PZ.last<320){ PZ.last=0; clearTimeout(PZ.tapT); pzAt(PZ.k>1?1:2.5,e.clientX,e.clientY); return; }     /* a double tap */
      PZ.last=now; clearTimeout(PZ.tapT); if(PZ.k===1) PZ.tapT=setTimeout(shut,330); };                              /* a single tap puts an unzoomed picture away */
    n.addEventListener('pointerup',up); n.addEventListener('pointercancel',up);
    n.addEventListener('wheel',e=>{ e.preventDefault(); pzAt(PZ.k*(e.deltaY<0?1.25:.8),e.clientX,e.clientY); },{passive:false}); }
  n.textContent=''; PZ.pts.clear(); PZ.k=1; PZ.x=PZ.y=0; PZ.last=0; n.classList.remove('zoomed');
  const sized=/\/\d+px-[^/]+$/.test(ph.src), big=sized?ph.src.replace(/\/\d+px-([^/]+)$/,'/1280px-$1'):ph.src;
  const img=el('img',{src:big,draggable:false,alt:phAlt(ph)}); img.addEventListener('error',()=>{ if(img.getAttribute('src')!==ph.src) img.src=ph.src; });
  if(sized) img.dataset.more=ph.src.replace(/\/\d+px-([^/]+)$/,'/1920px-$1');       /* a sharper copy, asked for only once the picture is pinched bigger */
  n.append(el('button',{class:'pbx',type:'button','aria-label':'Close the photograph',text:'✕'}),img,
    el('p',null,(ph.odd?'Odd find · ':'')+(ph.cap?ph.cap+' · ':'')+'Photo: '+ph.who+' · '+ph.lic+' · ',ext(ph.page,ph.where),el('span',{class:'pbhint',text:' · Pinch to zoom · Tap to close'})));
  if(list&&list.length>1){ const step=d=>{ const k=(ix+d+list.length)%list.length; if(onStep) onStep(k); photoBig(list[k],list,k,onStep); };      /* a gallery: the same two arrows as on the page, which follows */
    n.append(el('span',{class:'pbn',text:(ix+1)+' of '+list.length}),el('button',{class:'pbprev',type:'button','aria-label':'The photograph before',onclick:()=>step(-1)},'\u2039'),el('button',{class:'pbnext',type:'button','aria-label':'The next photograph',onclick:()=>step(1)},'\u203a')); }
  n.hidden=false; }
/* pictures of the place from elsewhere: an image search by name in the reader's browser. Nothing of it comes into the Atlas. */
const morePhotos=s=>ext('https://www.google.com/search?udm=2&q='+encodeURIComponent([s.name,s.town,STATE[REG_STATE[s.reg]]].filter(Boolean).join(' ')),'More photos','btn sm');
function photoBox(s){ if(!pref('wikiPhotos')||s.mine||navigator.onLine===false) return null;
  /* a stored picture with no article title was found on Wikimedia Commons near the pin (tools/photo_find.py): such a place
     needs no Wikipedia article of its own. Nor does one whose only pictures are in its gallery. */
  if(!wikiTitle(s)&&!phxOf(s)&&!galMore(s).length&&PHX) return null;
  const box=el('figure',{class:'dphoto',hidden:true});
  const cred=ph=>[(ph.title?'From Wikipedia\'s article on '+ph.title+'. ':'')+'Photo: '+ph.who+' · '+ph.lic+' · ',ext(ph.page,ph.where)];
  const fill=first=>{ const list=(first?[first]:[]).concat(galMore(s)); if(!list.length) return; box.textContent='';
    if(list.length===1){ const ph=list[0], img=el('img',{src:ph.src,alt:phAlt(ph),decoding:'async'}); if(ph.w>0&&ph.h>0){ img.width=ph.w; img.height=ph.h; }
      img.addEventListener('error',()=>{ box.hidden=true; });
      img.title='Tap to see it larger'; img.addEventListener('click',()=>photoBig(ph));
      box.append(img); if(ph.cap||ph.odd||ph.old) box.append(el('p',{class:'galw'},...galTags(ph),' ',galOldWords(ph)));
      box.append(el('figcaption',null,...cred(ph))); box.hidden=false; return; }
    /* several: one box of one height, so the page does not hop from a wide picture to a tall one */
    let at=Math.min(list.length-1,GALI.get(s.id)||0); if(GALWANT&&GALWANT.id===s.id){ const k=list.findIndex(ph=>ph.src===GALWANT.src); if(k>=0) at=k; GALWANT=null; }
    const img=el('img',{alt:'',decoding:'async',draggable:'false',title:'Tap to see it larger'}), num=el('span',{class:'galn'}), words=el('p',{class:'galw'}), capn=el('figcaption'), bad=new Set();
    const show=k=>{ at=(k+list.length)%list.length; const ph=list[at]; GALI.set(s.id,at); img.src=ph.src; img.alt=phAlt(ph); num.textContent=(at+1)+' of '+list.length;
      words.textContent=''; galTags(ph).forEach(t=>words.append(t,' ')); words.append(galOldWords(ph)||'\u00a0'); capn.textContent=''; capn.append(...cred(ph)); };
    img.addEventListener('error',()=>{ bad.add(at); if(bad.size>=list.length){ box.hidden=true; return; } show(at+1); });      /* one that will not load is passed over; none at all, and the box goes */
    const gb=el('div',{class:'galbox'},img,num,el('button',{class:'galprev',type:'button','aria-label':'The photograph before',onclick:()=>show(at-1)},'\u2039'),el('button',{class:'galnext',type:'button','aria-label':'The next photograph',onclick:()=>show(at+1)},'\u203a'));
    mediaSwipe(gb,d=>show(at+d),()=>photoBig(list[at],list,at,show));
    box.classList.add('gal'); box.append(gb,words,capn); show(at); box.hidden=false; };
  if(!PHX){ phxLoad().then(()=>{ if(!box.isConnected) return; const k=phxOf(s); if(k||(k===0||!wikiTitle(s))) fill(k||null); else placePhoto(s).then(ph=>{ if(box.isConnected&&(ph||galMore(s).length)) fill(ph||null); }); }); return box; }
  const known=phxOf(s);
  if(known===0){ if(!galMore(s).length) return null; fill(null); return box; }      /* looked up ahead of time: nothing usable of its own; its gallery, if it has one */
  if(known){ fill(known); return box; }      /* known ahead of time: in the page from the first frame, so nothing moves */
  if(!wikiTitle(s)){ fill(null); return box; }
  placePhoto(s).then(ph=>{ if(!box.isConnected||(!ph&&!galMore(s).length)) return; fill(ph||null); });
  return box; }
/* The head of a place page cuts a long name to two lines when the phone is on its side. When that happens the whole name
   is written at the top of the part that scrolls, so nothing is lost. Asked again when the window changes shape. */
/* A name in two parts (the owner, November 28, 2026: "so many of these entries have the name and then stuff in parentheses or a comma ...
   the main name, and then the rest smaller, slightly less bright, under it"). "Staten Island Light (Ambrose Channel Range Light)" is
   Staten Island Light with Ambrose Channel Range Light beneath; "First Presbyterian Church, Cherry Valley" likewise; brackets in the
   middle of a name ("La Grange M-K-T (Katy) Depot") are left alone. Only how the head is drawn: the name itself is not changed. */
function nameParts(n){ n=String(n||''); let m=n.match(/^(.{3,}?)\s*\(([^()]+)\)\s*(?:,\s*(.+))?$/); if(m) return [m[1].trim(),m[2].trim()+(m[3]?', '+m[3].trim():'')];
  m=n.match(/^([^(),:]{3,}?)\s*([:,])\s+(.+)$/); if(!m) return [n,'']; if(m[2]===':') return [m[1].trim(),m[3].trim()];
  /* a comma may be the first comma of a list or of a railroad's name ("Delaware, Lackawanna & Western station, Binghamton", "Webb, Deane and
     Stevens houses"): the name is then cut after the list, or not at all. A street corner ("18th and Vine", "Broadway and Church Street")
     and "now …", "the …", "near …" are not a list. */
  const seg=n.split(/,\s+/), a=seg[0].trim(), b=(seg[1]||'').trim(), ox=/^(and|&)\s/i.test(seg[2]||'');
  const aside=/^(now|near|the|an?|formerly|later|once|under|at|on|in|by|off|opposite|with|\d+(st|nd|rd|th))\b/i.test(b)||/\b(Streets?|Avenues?|Roads?|Boulevard|Parkway)$/.test(b);
  const list=ox||(/\s(and|&)\s/.test(b)&&!aside)||(!/\s/.test(a)&&/^[A-Z]/.test(b));
  if(!list) return [a,seg.slice(1).join(', ').trim()];
  const rest=ox?'':seg.slice(2).join(', ').trim(); return rest?[a+', '+b,rest]:[n,'']; }
function nameFit(){ const v=$('#v-detail'), h=v&&v.querySelector('.dhead h2'), d=v&&v.querySelector('.dhead .dsub'), intro=v&&v.querySelector('.dintro'); if(!h||!intro) return;
  const cut=h.scrollHeight>h.clientHeight+2||(!!d&&d.scrollHeight>d.clientHeight+2), old=intro.querySelector('.fullname');
  if(cut&&!old) intro.prepend(el('p',{class:'fullname',text:h.dataset.full||h.textContent})); else if(!cut&&old) old.remove(); }
window.addEventListener('resize',debounce(()=>{ if(view==='detail'){ nameFit(); storyFit(); } },150));
/* "on November 18, 2026" for a place that began as a reader's tip (s.tip is that day), or nothing */
/* When it is open. s.hrs is what a source said when the place was written up, so the row says which month that was (the batch's own date):
   hours change. A place that takes visitors also gets a search for it by name, where Google Maps shows today's hours; so does a standing
   place of worship that is only seen from the street, because its services are when it is open. Other places have no Hours row. */
const takesVisitors=s=>s.acc==='open'||((s.cat==='worship'||s.cat==='synagogue')&&s.st==='standing'&&s.acc!=='ask'&&!s.mine);
function hoursAsOf(s){ const b=s.new&&BATCHES.find(x=>x.key===s.new), m=/^(\d{4})-(\d\d)/.exec(s.hrd||'')||(b&&/^(\d{4})-(\d\d)/.exec(b.added||'')); return m?new Date(+m[1],+m[2]-1,1).toLocaleDateString(undefined,{month:'long',year:'numeric'}):''; }
function hoursDd(s){ if(!s.hrs&&!takesVisitors(s)) return null;
  const dd=el('div',{class:'hrs',id:'d-hours'},el('b',{class:'lbl2',text:'Hours'})), when=s.hrs?hoursAsOf(s):'';
  if(s.hrs) dd.append(el('span',{text:s.hrs}));
  dd.append(el('div',null,when?el('small',{text:'As read '+when+(s.hru?', ':'.')}):null,when&&s.hru?ext(s.hru,'on this page','hsrc'):null,when?' ':'',ext('https://www.google.com/maps/search/?api=1&query='+encodeURIComponent([s.name,s.town,STATE[REG_STATE[s.reg]]].filter(Boolean).join(', ')),'Today\u2019s hours in Google Maps')));
  return dd; }
const tipDay=s=>{ const m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(s.tip||''); return m?' on '+new Date(+m[1],+m[2]-1,+m[3]).toLocaleDateString(undefined,{month:'long',day:'numeric',year:'numeric'}):''; };
/* A place of the reader's own: the button that sends it to the public Atlas is at the top of its page, not far down under
   My notes (the owner, November 21, 2026). Pressing a Send link is remembered (U.sent), so the page can say so and so that
   the copy steps aside once the public Atlas has the place (twins()). */
function sendRow(s){ const day=(U.sent||{})[s.id], wrap=el('div',{class:'sendrow'}), pub=day?nearPub(s,true,pinMade(s.id)):null;
  /* where it stands, in a line of its own (the owner, December 7, 2026: "it's not super clear if you've already sent a place ... and it
     hasn't been accepted yet"): sent and waiting, or on the public Atlas (a copy kept showing with "Show my copy") */
  { const inId=((((U.sentPh||{})[s.id]||{}).h)||[]).map(h=>PHD[h]).find(v=>typeof v==='string'), inP=inId&&BASE.find(q=>q.id===inId);      /* a photo sent from this pin was taken for a place: an odd find, inside the landmark beside it, or a photo of the place the reader named (phNear) */
    if(inP&&!(pub&&pub.id===inP.id)) wrap.append(el('p',{id:'sent-in',class:'sstat on'},'Its photo is on the public Atlas, '+(s.cat==='curio'?'inside: ':'at: ')+inP.name),el('div',{class:'row',style:'margin-bottom:6px'},el('button',{class:'btn sm',type:'button',id:'sent-in-open',onclick:()=>select(inP,null)},'Open it'))); }
  if(day) wrap.append(el('p',{id:'sent-stat',class:'sstat '+(pub?'on':'wait')},pub?'On the public Atlas: '+pub.name:'Sent '+sentDay(day)+' \u00b7 waiting to be researched'));
  if(pub){ wrap.append(el('div',{class:'row'},el('button',{class:'btn sm',type:'button',id:'sent-open',onclick:()=>select(pub,null)},'Open it')),
      el('small',{class:'snote',style:'display:block;margin-top:4px',text:'The public Atlas has this place now; this is your own copy of it.'})); return wrap; }
  const b=el('button',{class:'btn sm'+(day?'':' pri'),type:'button',id:'lead-send','aria-expanded':'false'},day?'Send again':'Send to the public Atlas');
  b.addEventListener('click',()=>{ const old=wrap.querySelector('.sharebox'); if(old){ old.remove(); b.setAttribute('aria-expanded','false'); return; }
    const at=pos(s), box=shareBox('lead',{place:s.name,where:[s.town,at.lat.toFixed(5)+', '+at.lon.toFixed(5)].filter(Boolean).join(' \u00b7 '),text:[s.story,s.years?'Years: '+s.years:'',(STS[s.st]||'')+', '+((CAT[s.cat]||[''])[0])].filter(Boolean).join('. '),source:(s.links&&s.links[0]&&s.links[0][1])||'',access:(ACC[s.acc]||'')});
    box.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{ if(!U.sent) U.sent={}; U.sent[s.id]=new Date().toISOString().slice(0,10); save(); }));
    wrap.append(box); b.setAttribute('aria-expanded','true'); });
  wrap.append(b); if(day) wrap.append(el('small',{class:'snote',style:'display:block;margin-top:4px',text:'It shows on the public Atlas once it has been researched; this copy then steps aside.'}));
  return wrap; }
function twinNote(s){ if(s.mine) return null; const T=twinsOf(s.id); if(!T.length) return null; const m=T[0];
  return el('div',{id:'twin-note',class:'sendrow'},el('small',{class:'snote',style:'display:block',text:'Your own place "'+m.name+'" is on this spot, so its pin is hidden: this is the public Atlas\u2019s entry for it.'}),
    el('div',{class:'row',style:'margin-top:6px'},
      el('button',{class:'btn sm',type:'button',id:'twin-show',onclick:()=>{ if(!U.keep) U.keep={}; U.keep[m.id]=1; save(); refresh(); renderDetail(s); }},'Show my copy'),
      el('button',{class:'btn sm',type:'button',id:'twin-del',onclick:()=>{ U.custom=U.custom.filter(x=>x.id!==m.id); if(Array.isArray(U.fav)) U.fav=U.fav.filter(i=>i!==m.id); U.trip=U.trip.filter(i=>i!==m.id); save(); refresh(); renderDetail(s); }},'Delete my copy'))); }
/* ---------- the place page ----------
   Trimmed and put in a new order (the owner, November 28, 2026: "there is so much clutter in there ... it needs to get reordered", and "we
   need to really focus on keeping the verticality in check, especially on the phone"). What a visitor wants is first: the name, one line
   under it that ends with the drive time, the photo, the story (cut to a few lines, with More), the architect and the words on the building,
   the badges with access among them, the hours where a place keeps them, and Directions beside the pin button. Under that is one block
   of small buttons, each opening one thing below it (pageTabs): the visit reports, getting there, my notes, the building's words, Legos,
   the outside maps and links, whose land, offline, sources, a problem. Then the old lines and three places close by. Rare actions are
   under the "..." button beside the heart (pageMenu). The old map's strength is not on the page: it floats above the layer bar while the
   old map is on (histFloat). After changing any of it run tools/page_test.js. */
/* Everything under Directions is one block of small buttons, and a tap opens that one thing below them (the owner, November 28, 2026, an
   hour after the page was first trimmed into folds: "could it be like a list of buttons that open a thing below them? Like tabs, instead of
   all showing at the same time ... ideally, it would be like one screen total"). One is open at a time; a tap on the open one shuts it.
   What the reader opened is open on the next place too (U.ui.tab), because somebody who wants the outside links wants them there as well;
   the report form and the problem form are not carried over. With nothing carried over, a place the reader has written a note about
   opens with its notes. tabNow is what was opened or shut on the place now showing, so a redraw of the same page (the heart, a saved
   report) leaves it as it was. T is a list of {k, label, node, has, act}: node is the panel, has puts a dot on the button (there is
   something of the reader's own in it), act makes a button that does a thing instead of opening a panel ("+ I was here"). */
let tabNow=null;
const TABOWN={visits:1,prob:1};      /* opened for one place, never carried to the next */
function pageTabs(s,T){ const row=el('div',{class:'ptabs',id:'d-tabs'}), sec=el('div',{class:'sec pad ptabsec'},row), box=el('div',{id:'d-panels'}), has=k=>T.some(t=>t.k===k&&t.node);
  const set=k=>{ T.forEach(t=>{ if(!t.node) return; const on=t.k===k; t.btn.setAttribute('aria-expanded',String(on)); t.node.hidden=!on; if(on&&t.node.tagName==='DETAILS') t.node.open=true; }); sec.classList.toggle('open',!!k); };
  T.forEach(t=>{ t.btn=el('button',{class:'ptab'+(t.has?' has':''),type:'button',id:t.act?t.id:'t-'+t.k},t.label); row.append(t.btn);
    if(t.act){ t.btn.addEventListener('click',t.act); return; }
    t.node.classList.add('ppanel'); t.node.hidden=true; box.append(t.node); t.btn.setAttribute('aria-expanded','false'); if(t.node.id) t.btn.setAttribute('aria-controls',t.node.id);
    t.btn.addEventListener('click',()=>{ const open=t.btn.getAttribute('aria-expanded')!=='true';
      if(t.shut&&!open){ t.shut(); return; }
      tabNow={id:s.id,k:open?t.k:''}; if(open&&!TABOWN[t.k]) U.ui.tab=t.k; else if(!open&&U.ui.tab===t.k) U.ui.tab=''; save();
      set(open?t.k:''); if(open) t.node.scrollIntoView({block:'nearest'}); }); });
  let k=''; if(visitOpen&&visitOpen.id===s.id){ k='visits'; tabNow={id:s.id,k:k}; } else if(tabNow&&tabNow.id===s.id) k=tabNow.k; else { tabNow=null; k=U.ui.tab&&has(U.ui.tab)?U.ui.tab:(T.some(t=>t.k==='notes'&&t.has)?'notes':''); }
  set(has(k)?k:''); return [sec,box]; }
/* The story, right under the photo. A long one is cut to about six lines with a More button; one that is only a line or two longer than
   that is shown whole (storyFit measures it once it is on the page). */
function storyBox(s){ if(!(s.story||s.look||s.hook||s.fr)) return null;
  const body=el('div',{class:'stbody'},s.fr?el('p',{class:'fr',text:s.fr}):null,s.story?el('p',{text:s.story}):null,s.look?el('p',null,el('b',{text:'Look for: '}),s.look):null,s.hook?el('p',{class:'hook',text:s.hook}):null);
  const more=el('button',{class:'linkbtn stmore',type:'button',id:'d-story-more','aria-expanded':'false',hidden:true},'More');
  const box=el('div',{class:'story',id:'d-story'},body,more);
  more.addEventListener('click',()=>{ const open=more.getAttribute('aria-expanded')!=='true'; box.classList.toggle('cut',!open); more.setAttribute('aria-expanded',String(open)); more.textContent=open?'Less':'More'; if(!open){ const v=$('#v-detail'); if(v) v.scrollTop=0; } });
  return box; }
function storyFit(){ const box=$('#d-story'); if(!box) return; const body=box.querySelector('.stbody'), more=box.querySelector('#d-story-more'); if(more.getAttribute('aria-expanded')==='true') return;
  box.classList.add('cut'); if(body.scrollHeight-body.clientHeight<44){ box.classList.remove('cut'); more.hidden=true; } else more.hidden=false; }
/* The "..." button beside the heart: what is wanted once in a while, kept off the page. */
function menuShut(){ const m=$('#d-menu'), b=$('#d-more'); if(m) m.hidden=true; if(b) b.setAttribute('aria-expanded','false'); }
function pageMenu(s,p){ const m=el('div',{class:'dmenu',id:'d-menu',role:'menu',hidden:true});
  const it=(label,fn)=>{ const b=el('button',{type:'button',role:'menuitem'},label); b.addEventListener('click',()=>fn(b)); return b; };
  if(map) m.append(it('Move the pin',()=>{ menuShut(); const k=markers.get(s.id); if(k){ k.dragging.enable(); banner('Drag the pin to the right spot, then let go.',false,6000); } }));
  if(U.moved[s.id]) m.append(it('Put pin back',()=>{ menuShut(); delete U.moved[s.id]; save(); refresh(); select(s,true); }));
  m.append(it('Copy coordinates',b=>{ copy(ll(p),b); setTimeout(menuShut,900); }));
  m.append(it(homePicked()?'Change start place':'Set a start place for drive times',()=>{ menuShut(); openSettings(); setTimeout(()=>{ const n=$('#set-home'); if(n){ n.scrollIntoView({block:'center'}); n.focus(); } },80); }));
  if(s.mine&&NATIVE) m.append(it('Add a photo',()=>{ menuShut(); openSheet(); photoPick(s); }));
  if(s.mine){ m.append(it('Edit',()=>{ menuShut(); openForm(s); })); const d=delBtn(s); d.className=''; d.setAttribute('role','menuitem'); m.append(d); }
  return m; }
document.addEventListener('pointerdown',e=>{ const m=$('#d-menu'); if(!m||m.hidden) return; const t=e.target; if(t&&t.closest&&(t.closest('#d-menu')||t.closest('#d-more'))) return; menuShut(); },true);
function renderDetail(s){
  const v=$('#v-detail'); v.textContent=''; v.scrollTop=0;
  const p=pos(s), d=dt(s), H=homeObj(), dst=dest(s), cat=CAT[s.cat]||CAT.landmark, pr=PREC[s.prec]||PREC.site;
  const inTrip=U.trip.indexOf(s.id)>=0;
  /* the badges: what it is, what is left, how you get to see it. The pin's accuracy is a badge only when the pin is approximate; the
     words for the other two are with the outside links. A tap on the access badge opens Getting there. */
  const accTag=ACC[s.acc]?el('button',{class:'tag acc a-'+s.acc,type:'button',title:ACC[s.acc]+'. Tap for parking, the walk and the rest.',onclick:()=>{ const b=$('#t-there'), f=$('#d-there'); if(!b||!f) return; if(b.getAttribute('aria-expanded')!=='true') b.click(); f.scrollIntoView({block:'start',behavior:'smooth'}); }},ACC[s.acc].split(',')[0]):null;
  const tags=el('div',{class:'dmeta'},
    el('span',{class:'chip'},dot(s,true),s.mine?'My place · '+cat[0]:cat[0]),
    el('span',{class:'tag stag',title:ST[s.st]},dot(s),STS[s.st]),
    accTag,
    s.prec==='area'?el('span',{class:'tag p-'+s.prec,text:pr[0],title:pr[1]}):null,
    s.conf==='lead'?el('span',{class:'tag lead',text:'Lead: confirm first',title:'From published local history but not re-checked against a source.'}):null,
    s.conf==='mixed'?el('span',{class:'tag lead',text:'Partly verified',title:'The outline is checked; some details are still leads.'}):null,
    s.now?el('span',{class:'tag now',text:'Changing now'}):null,
    s.tip?el('span',{class:'tag tipd',text:'Sent in by a reader',title:'A reader told the Atlas about this place'+tipDay(s)+'. Whatever could be checked against sources is in the text.'}):null,
    s.off?el('span',{class:'tag lead offd',text:'Outside the rule',title:(OFFWHY[s.off]||OFFWHY.notwanted)+'. It is shown because "Show places outside the Atlas\u2019s rule" is switched on in Settings.'}):null);
  /* The head that stays put while the page scrolls (the owner, November 28, 2026, with a drawing): no row of buttons. The name, a little
     smaller, with the "..." menu and the favourite heart at its right; Add to trip beside the line under the name; Back floats on the
     map above the scale (#mapback); Zoom in is gone, since a double tap on the map does the same. */
  const moreB=el('button',{class:'btn sm moreb',type:'button',id:'d-more','aria-label':'More: move the pin, copy coordinates, start place','aria-haspopup':'menu','aria-expanded':'false',title:'More'},'⋯');
  moreB.addEventListener('click',()=>{ const m=$('#d-menu'), open=m.hidden; m.hidden=!open; moreB.setAttribute('aria-expanded',String(open)); });
  v.append(el('div',{class:'dhead pad'},
    el('div',{class:'dtitle'},(()=>{ const np=nameParts(s.name); return el('div',{class:'dname'},el('h2',{text:np[0],'data-full':s.name}),np[1]?el('p',{class:'dsub',text:np[1]}):null); })(),
      moreB,
      el('button',{class:'btn sm favb'+(isFav(s.id)?' on':''),type:'button',id:'d-fav','aria-pressed':String(isFav(s.id)),'aria-label':isFav(s.id)?'Remove from my favourites':'Add to my favourites',title:isFav(s.id)?'In my favourites: tap to remove':'Add to my favourites: its pin stays on the map at every zoom',onclick:()=>{ const on=favToggle(s); banner(on?'Added to your favourites. Its pin now shows at every zoom; Filters has "My favourites".':'Removed from your favourites.',false,on?5000:2500); renderDetail(s); }},isFav(s.id)?'♥':'♡')),
    pageMenu(s,p)));
  /* one drive time, at the end of the line under the name: from where the reader is while the position is on, otherwise from the start
     place, and none for a reader who has not said where they start (the menu offers to set one) */
  const live=!!nearFrom(), tm=live?dtl(s):(homePicked()?d:null);
  const tEl=tm?el('span',{class:'dtime',id:'d-time',title:miTxt(tm.mi)+(live?' from where you are':' from '+H.name),text:(live||tm.est?'~':'')+fmtMin(tm.min)+(live?' from you':' from '+H.name)}):null;
  const bits=subBits(s);
  /* with the position on, leave the origin out: Google Maps then starts from where the phone is */
  const gd='https://www.google.com/maps/dir/?api=1'+(nearAt||!homePicked()?'':'&origin='+H.lat+','+H.lon)+'&destination='+dst.lat+','+dst.lon+'&travelmode=driving';
  const dir=ext(gd,'Directions','btn pri'); dir.setAttribute('aria-label','Directions in Google Maps'); dir.title='Directions in Google Maps'+(s.th?', to the parking spot':'');
  const fl=s.from&&s.from.ph&&logById(s.from.log);
  v.append(el('div',{class:'dintro pad'},
    el('div',{class:'subrow'},el('p',{class:'sub2'},starN(s)?[el('button',{class:'dstars',id:'d-stars',type:'button','aria-label':starSay(s),title:starSay(s),onclick:()=>banner(starSay(s)+' The stars say how exciting a place is to find, 1 to 5.',false,7000)},starWords(s)),' ']:null,el('span',{class:'subw',text:bits}),tEl?[' ',tEl]:null),
      el('button',{class:'btn sm tripb'+(inTrip?' on':''),id:'d-trip',type:'button',onclick:()=>{ const i=U.trip.indexOf(s.id); if(i>=0) U.trip.splice(i,1); else U.trip.push(s.id); save(); $('#trip-n').textContent=U.trip.length; renderDetail(s); }},inTrip?'✓ In trip':'+ Add to trip')),
    s.mine?sendRow(s):null, twinNote(s), beenOffer(s),
    el('div',{class:'dphotow'},photoBox(s),
      (()=>{ const a=s.mine?null:morePhotos(s), add=phBtn(s); if(a){ a.id='d-morephotos'; a.title='Search the web for pictures of this place by its name. Opens outside the Atlas.'; } return a||add?el('p',{class:'dmore'},a,add):null; })()),
    el('div',{id:'sendph-at'}),      /* where the box of "Add your photo" opens */
    (()=>{ const h=el('div',{id:'ph-stat-at'}), t=phTally(phIds(s)); if(t) h.append(el('p',{id:'ph-stat',class:'sstat'},phSaid(t))); return h; })(),      /* what was sent from here, and what came of it */
    fl?photoPinBox(s,fl):null,      /* a pin made from the pictures of a walk: its pictures and its few questions come first */
    s.mine?photoAdded(s,fl):null,   /* and the pictures put on it by hand, from the pin's menu */
    storyBox(s),
    builtLine(s),archLine(s),stoneLine(s),
    tags,
    hoursDd(s),
    el('div',{class:'gorow',id:'d-go'},dir,ext('https://www.google.com/maps/search/?api=1&query='+dst.lat+','+dst.lon,s.th?'Parking in Maps':'Pin: hours, photos','btn'))));
  { const a=v.querySelector('#d-go a:last-child'); a.title=a.textContent==='Parking in Maps'?'Open the parking spot in Google Maps':'Open the pin in Google Maps: hours, photos, reviews'; a.setAttribute('aria-label',a.title); }
  nameFit(); storyFit();
  /* the block of buttons (pageTabs): each panel is built here and shown when its button is tapped */
  const T=[];
  { const list=(U.visits||{})[s.id]||[], form=!!(visitOpen&&visitOpen.id===s.id);
    if(!list.length&&!form) T.push({k:'visits',id:'visit-add',label:'+ I was here',act:()=>{ visitOpen={id:s.id,i:-1}; renderDetail(s); const n=$('#visit-form'); if(n) n.scrollIntoView({block:'nearest'}); }});
    else T.push({k:'visits',label:list.length?'Visits ('+list.length+')':'+ I was here',node:visitSection(s),shut:form?()=>{ visitOpen=null; tabNow={id:s.id,k:''}; renderDetail(s); }:null}); }
  const cbtn=el('button',{class:'btn sm',type:'button'},'Copy'); cbtn.addEventListener('click',()=>copy(ll(p),cbtn));
  T.push({k:'there',label:'Getting there',node:el('div',{class:'sec pad',id:'d-there'},[
    el('dl',{class:'kv'},
      el('dt',{text:'Access'}),el('dd',{text:ACC[s.acc]||''}),
      el('dt',{text:'Effort'}),el('dd',{text:effortWords(s)}),
      s.pl?el('dt',{text:'Land'}):null,s.pl?el('dd',null,el('span',{class:'sw',style:'--c:'+(PADC[s.pl[2]]||PADC.UK)[1]}),' '+s.pl[0]+' · '+(PADC[s.pl[2]]||PADC.UK)[0]):null,
      el('dt',{text:'Pin'}),el('dd',null,el('span',{class:'mono',text:ll(p)}),' ',cbtn)),
    s.accn?el('p',{style:'margin-top:8px',text:s.accn}):null,
    (()=>{ const o=sameTh(s); if(!o.length) return null; const kids=['Also from this parking spot: ']; o.forEach((x,i)=>{ if(i) kids.push(', '); kids.push(el('button',{type:'button',class:'linkbtn',style:'padding:0',onclick:()=>select(x,true)},x.name)); }); return el('p',{id:'d-sameth',style:'margin-top:8px'},kids); })(),
    s.th?el('p',{style:'color:var(--mute);font-size:12.5px',text:'Drive times and directions go to the parking spot (blue P on the map), not the pin.'}):null])});
  const sv=el('span',{class:'note-saved',text:''});
  const stSel=el('select',{id:'my-status',onchange:e=>{ if(e.target.value) U.status[s.id]=e.target.value; else delete U.status[s.id]; save(); syncMarkers(); sv.textContent='Saved'; }},Object.keys(MY).map(k=>el('option',{value:k,text:MY[k]})));
  stSel.value=U.status[s.id]||'';
  const ta=el('textarea',{id:'my-notes',placeholder:'Parking, who to call, shot ideas, what you found…',oninput:debounce(e=>{ if(e.target.value.trim()) U.notes[s.id]=e.target.value; else delete U.notes[s.id]; save(); sv.textContent='Saved'; },300)});
  ta.value=U.notes[s.id]||'';
  const fnote=(()=>{ const f2=s.from&&logById(s.from.log), fn=f2&&f2.notes.find(x=>x.t===s.from.t); if(!fn) return null; const ph=photosOf(f2,fn);   /* a place made from a field-log note keeps its photos and its walk */
      return el('div',{style:'margin-top:10px'},el('p',{class:'snote',text:'From your field log "'+f2.name+'", note "'+fn.x+'".'}),ph.length?mediaStrip(f2,ph):null,
        el('div',{class:'row',style:'margin-top:6px'},el('button',{class:'btn sm',type:'button',onclick:()=>{ showLog(f2,true); banner('Showing the walk that found it.',false,4000); }},'Show the walk on the map'))); })();
  T.push({k:'notes',label:'My notes',has:!!(U.notes[s.id]||U.status[s.id]||fnote),node:el('div',{class:'sec pad',id:'d-notes'},[
    el('div',{class:'row'},el('label',{class:'field'},el('span',{text:'Progress'}),stSel),sv),
    el('label',{class:'field',style:'margin-top:8px'},el('span',{text:'Notes'}),ta),
    fnote,
    storeOK?null:el('p',{style:'color:var(--warn);font-size:12.5px;margin-top:8px',text:'This browser is not saving data right now, so notes will be lost when you close the page.'})])});
  if(!s.mine){ T.push({k:'stone',label:'Building says',has:!!(U.stone&&U.stone[s.id]),node:stoneSection(s)}); T.push({k:'lego',label:'Legos',has:!!(U.lego&&U.lego[s.id]),node:legoSection(s)}); }
  /* the outside maps and links, with how exact the pin is and the old map's picture. The layer buttons that were here are on the bar. */
  { const grid=el('div',{class:'scout',style:'margin-top:8px'}); scoutLinks(p,s.town).forEach(l=>grid.append(ext(l[1],l[0],'btn sm')));
    let old=null; if(s.tm){ const pic=el('img',{alt:s.tm.y+' USGS map around '+s.name}); topoSrc(s).then(u=>{ if(u) pic.src=u; else pic.remove(); });
      old=el('div',{class:'hist'},el('small',{class:'snote',text:s.tm.q+' sheet, 1:'+Number(s.tm.sc).toLocaleString([],{hour12:H12()})+'. "Old map" on the layer bar lays it over the map. Old surveys can sit 50–100 m off; match roads and streams.'}),pic); }
    T.push({k:'links',label:'Maps & links',node:el('div',{class:'sec pad',id:'d-links'},[
      el('p',{style:'font-size:12.5px;color:var(--mute)',text:pr[1]+' The dashed ring on the map shows that margin.'}),
      s.pn?el('p',{class:'pn',text:s.pn}):null,grid,old])}); }
  { const who=el('div',{class:'who'}), moved=!!U.moved[s.id];
    const line=s.mine||moved?'Check the spot before you go.':s.pl?'The pin falls on '+s.pl[0]+(s.pl[1]?' ('+s.pl[1]+')':'')+', mapped as "'+(PADC[s.pl[2]]||PADC.UK)[0].toLowerCase()+'."':(s.acc==='open'?'This place takes visitors: see Access above. The pin is not on mapped public land, so keep to where visitors are let in.':'The pin is not on mapped public land, so treat it as private until you have checked.');
    T.push({k:'land',label:'Whose land?',node:el('div',{class:'sec pad',id:'d-land'},[
      el('p',{style:'font-size:12.5px;color:var(--mute)',text:line+(s.prec==='area'?' This pin is approximate, so look up the actual spot on the map too.':'')}),
      schematic?null:el('div',{class:'row'},el('button',{class:'btn sm',type:'button',onclick:()=>lookup(p,who)},'Look up the owner at the pin')),who,letterBox(s)])}); }
  if(map&&!schematic) T.push({k:'off',label:'Offline',has:!!U.saved[s.id],node:el('div',{class:'sec pad',id:'d-off'},offlineBox(s.id,[p],s.name,true))});
  if(s.links&&s.links.length){ const ul=el('ul',{class:'links'}); s.links.forEach(l=>ul.append(el('li',null,ext(l[1],l[0])))); T.push({k:'src',label:'Sources ('+s.links.length+')',node:el('div',{class:'sec pad',id:'d-src'},ul)}); }
  if(!s.mine) T.push({k:'prob',label:'Problem?',node:problemSection(s)});
  pageTabs(s,T).forEach(n=>v.append(n));
  /* old lines, and what is close by */
  const nl=nearLines(p);
  if(nl.length){ const ul=el('ul',{class:'near'}); nl.forEach(x=>ul.append(el('li',null,el('button',{type:'button',onclick:()=>setLine(x.parts?{f:x.f,parts:x.parts}:{f:x.f})},el('span',{class:'sw'+(LK[x.f.k][2]?' dash':''),style:'--c:'+LK[x.f.k][1]}),' '+(x.f.n||('Unnamed '+LK[x.f.k][0].toLowerCase()))+(x.f.y?' ('+x.f.y+')':'')),el('span',{text:x.d<30?'on it':Math.round(x.d)+' m'}))));
    v.append(el('div',{class:'sec pad',id:'d-lines'},el('h3',{text:'Old lines passing here'}),ul)); }
  const near=sites().filter(o=>o.id!==s.id).map(o=>{ const q=pos(o); return [o,hav(p.lat,p.lon,q.lat,q.lon)]; }).filter(x=>x[1]<=3).sort((a,b)=>a[1]-b[1]).slice(0,10);
  if(near.length){ const ul=el('ul',{class:'near'}), NEAR3=3; near.forEach((x,i)=>ul.append(el('li',{hidden:i>=NEAR3},el('button',{type:'button',onclick:()=>select(x[0],true)},dot(x[0]),' '+x[0].name),el('span',{text:x[1]<0.1?(KM()?Math.round(x[1]*1609.34)+' m':Math.round(x[1]*5280)+' ft'):fmtMi(x[1],1)}))));
    const mb=near.length>NEAR3?el('button',{class:'linkbtn nearmore',type:'button',id:'d-near-more',onclick:()=>{ ul.querySelectorAll('li').forEach(li=>{ li.hidden=false; }); mb.remove(); }},(near.length-NEAR3)+' more close by'):null;
    v.append(el('div',{class:'sec pad',id:'d-near'},el('h3',{text:'Close by, as the crow flies'}),ul,mb)); }
}
function delBtn(s){ const b=el('button',{class:'btn sm',type:'button'},'Delete'); let armed=false;
  b.addEventListener('click',()=>{ if(!armed){ armed=true; b.textContent='Really delete?'; setTimeout(()=>{armed=false;b.textContent='Delete';},4000); return; }
    dropPin(s); sel=null; drawSel(); showView('list'); refresh(); });
  return b; }

/* add / edit your own place */
/* ---------- placing by hand, and spots ----------
   + Add puts a cross at the middle of the map: you move the map under it and press "Place here" (a click or tap on the spot
   works too). The form then opens with a pin you can still drag until you save. "Spot many" is the quick way to hand over a
   whole street of buildings for research: every press of Drop leaves a bare numbered mark, with no form. Spots are U.spots,
   [{lat,lon,t,note?}], shown on the map and counted on the Places tab until they are copied out and cleared. */
const finePointer=()=>{ try{ return matchMedia('(pointer:fine)').matches; }catch(e){ return true; } };
let formPin=null, spotLayer=null, aimWait=null;
function aimShow(on){ let a=$('#aim'); if(!a&&map){ a=el('div',{id:'aim','aria-hidden':'true'}); a.hidden=true; map.getContainer().append(a); } if(a) a.hidden=!on; }
function addBar(){ const on=adding||spotting, n=(U.spots||[]).length;
  $('#add-centre').hidden=!on; $('#add-many').hidden=!adding; $('#spot-undo').hidden=!(spotting&&n); $('#add-here').hidden=!(on&&geo.ll);
  $('#add-centre').textContent=spotting?'Drop':'Place here'; $('#add-cancel').textContent=spotting?'Done':'Cancel';
  if(spotting) $('#addbar span').textContent=n+(n===1?' spot':' spots')+'. Put the cross on a building'+(finePointer()?', or click one.':'.');
  else if(adding) $('#addbar span').textContent='Put the cross on the place, or '+(finePointer()?'click':'tap')+' it.';
  $('#addbar').classList.toggle('many',on); aimShow(on); clearInterval(aimWait); aimWait=null;
  if(on&&!geo.ll) aimWait=setInterval(()=>{ if(!(adding||spotting)){ clearInterval(aimWait); aimWait=null; } else if(geo.ll){ clearInterval(aimWait); aimWait=null; $('#add-here').hidden=false; } },700); }
function placeAt(lat,lon){ adding=false; stage.classList.remove('adding'); $('#addbar').hidden=true; addBar(); quickAdd({lat:+(+lat).toFixed(6),lon:+(+lon).toFixed(6)}); }
/* The quick card (the owner, November 21, 2026). Standing in front of something with a camera running, the full form was too
   much to look at and to type: what you know there is what it is, and little else. So a new place gets one row of four taps,
   and a tap saves it. The setting addMore adds the kind, the year and the name above that row for whoever wants them; "More
   details" opens the full form. The map is moved so the pin is in the middle of what still shows of it. */
const QWHAT=[['standing','Standing','building'],['ruins','Ruin','ruin'],['traces','Trace','trace'],['curio','Odd find','']];
const QKIND=[['house','House','house'],['worship','Church','church'],['mill','Mill','mill'],['civic','Public building','public building'],['rail','Railroad','railroad building'],['landmark','Other','']];
function quickAdd(seed){
  const s={lat:seed.lat,lon:seed.lon}, v=$('#v-detail'), more=!!pref('addMore'); v.textContent=''; showView('detail'); dropFormPin();
  const atText=()=>s.lat.toFixed(5)+', '+s.lon.toFixed(5)+(map?' \u00b7 drag the pink pin to adjust':'');
  if(map){ formPin=L.marker([s.lat,s.lon],{draggable:true,keyboard:false,zIndexOffset:900,icon:L.divIcon({className:'formpin',html:'',iconSize:[26,26],iconAnchor:[13,13]})}).addTo(map);
    formPin.on('drag dragend',()=>{ const ll=formPin.getLatLng(); s.lat=+ll.lat.toFixed(6); s.lon=+ll.lng.toFixed(6); const t=$('#f-at'); if(t) t.textContent=atText(); });
    setTimeout(()=>{ if(!formPin) return; map.invalidateSize(); map.panTo([s.lat,s.lon],{animate:false}); },60); }
  let kind=-1; const kinds=el('div',{class:'qa-chips',id:'qa-kind'}), year=el('input',{type:'text',id:'qa-year',inputMode:'numeric',maxLength:4,placeholder:'Year, if you know it',autocomplete:'off'}), name=el('input',{type:'text',id:'qa-name',placeholder:'Name, if you know it',maxLength:80,autocomplete:'off'});
  QKIND.forEach((k,i)=>{ const b=el('button',{type:'button',class:'chip','aria-pressed':'false'},k[1]); b.addEventListener('click',()=>{ kind=kind===i?-1:i; [...kinds.children].forEach((c,j)=>c.setAttribute('aria-pressed',String(j===kind))); }); kinds.append(b); });
  const keep=w=>{ const k=more&&kind>=0?QKIND[kind]:null, odd=w==='curio', noun=(k&&k[2])||(odd?'':QWHAT.find(x=>x[0]===w)[2]);
    const day=new Date().toLocaleDateString([],{month:'short',day:'numeric'}), typed=more?name.value.trim():'', y=more?(year.value.match(/\d{3,4}/)||[''])[0]:'';
    const nm=typed||((odd?'Odd find':'Unnamed '+noun+(k&&k[2]&&w!=='standing'?' ('+QWHAT.find(x=>x[0]===w)[2]+')':''))+' ('+day+')');
    const o={id:'my-'+Date.now().toString(36),mine:true,name:nm,name2:'',town:'',years:y,reg:'',cat:odd?'curio':(k?k[0]:'landmark'),st:odd?'standing':w,prec:'exact',acc:'view',eff:'walk',conf:'lead',lat:s.lat,lon:s.lon,tags:[],story:'',look:'',hook:'',accn:'',links:[],now:false};
    U.custom.push(o); save(); dropFormPin(); deselect(); refresh(); banner('Saved: '+nm+'. Tap its pin to add details or send it in.',false,5000); };
  const what=el('div',{id:'qa-what'}); QWHAT.forEach(w=>{ const b=el('button',{type:'button',class:'btn','data-w':w[0]},w[1]); b.addEventListener('click',()=>keep(w[0])); what.append(b); });
  v.append(el('div',{class:'pad',id:'quickadd',style:'padding-block:12px'},
    el('div',{class:'row',style:'justify-content:space-between'},el('button',{class:'btn sm',type:'button',onclick:()=>deselect()},'\u2190 Cancel'),el('button',{class:'btn sm',id:'qa-more',type:'button',onclick:()=>openForm({lat:s.lat,lon:s.lon})},'More details')),
    el('p',{class:'mono',id:'f-at',style:'color:var(--mute);margin:8px 0 0',text:atText()}),
    more?kinds:null, more?el('div',{class:'row',style:'margin-top:8px'},year,name):null,
    el('p',{class:'qa-q',text:'What is it? One tap saves it.'}),what)); }
function dropFormPin(){ if(formPin){ formPin.remove(); formPin=null; } }
function spotStart(){ if(!map) return; tapStop(); asking=false; pickingHome=false; adding=false; spotting=true; stage.classList.add('adding'); $('#addbar').hidden=false; addBar(); }
function spotDrop(lat,lon){ if(!Array.isArray(U.spots)) U.spots=[]; U.spots.push({lat:+(+lat).toFixed(6),lon:+(+lon).toFixed(6),t:Date.now()}); saveNow(); drawSpots(); addBar(); }
function drawSpots(){ if(spotLayer){ spotLayer.remove(); spotLayer=null; } const S=U.spots||[];
  if(map&&S.length) spotLayer=L.layerGroup(S.map((x,i)=>{ const m=L.marker([x.lat,x.lon],{keyboard:false,zIndexOffset:300,icon:L.divIcon({className:'spotpin',html:String(i+1),iconSize:[22,22],iconAnchor:[11,11]})}); m.on('click',()=>spotOpen(i)); return m; })).addTo(map);
  spotCard(); }
function spotOpen(i){ const x=(U.spots||[])[i]; if(!x||!map) return; const inp=el('input',{type:'text',id:'spot-note',placeholder:'A few words, if you like',maxlength:'140',autocomplete:'off'}); inp.value=x.note||'';
  const box=el('form',{class:'spotbox',onsubmit:e=>{ e.preventDefault(); const v=inp.value.trim(); if(v) x.note=v; else delete x.note; saveNow(); map.closePopup(); spotCard(); }},
    el('b',{text:'Spot '+(i+1)}),inp,el('div',{class:'row'},el('button',{class:'btn sm pri',id:'spot-save',type:'submit'},'Save'),
      el('button',{class:'btn sm',type:'button',onclick:()=>{ U.spots.splice(i,1); saveNow(); map.closePopup(); drawSpots(); if(spotting) addBar(); }},'Remove')));
  L.popup({maxWidth:250}).setLatLng([x.lat,x.lon]).setContent(box).openOn(map); }
window.__spotOpen=spotOpen;
/* spots as they go to Claude: a number, a point, the day, and the few words if any (tools/visits.py reads this) */
function spotExport(){ return (U.spots||[]).map((x,i)=>({n:i+1,lat:x.lat,lon:x.lon,note:x.note||'',t:new Date(x.t||Date.now()).toISOString().slice(0,10)})); }
function spotCard(){ const c=$('#spotcard'); if(!c) return; const S=U.spots||[], noted=S.filter(x=>x.note).length; c.textContent=''; c.hidden=!S.length; if(!S.length) return;
  const cp=el('button',{class:'btn sm pri',id:'spots-copy',type:'button'},'Copy for Claude'); cp.addEventListener('click',()=>copy(JSON.stringify({spots:spotExport()},null,1),cp));
  const sh=el('button',{class:'btn sm',type:'button'},'Show on map'); sh.addEventListener('click',()=>{ if(map) map.fitBounds(L.latLngBounds(S.map(x=>[x.lat,x.lon])).pad(0.3),{maxZoom:17}); });
  const mo=el('button',{class:'btn sm',type:'button'},'Add more'); mo.addEventListener('click',spotStart);
  const cl=el('button',{class:'btn sm',id:'spots-clear',type:'button'},'Clear'); let armed=false;
  cl.addEventListener('click',()=>{ if(!armed){ armed=true; cl.textContent='Tap again to clear all'; setTimeout(()=>{ armed=false; cl.textContent='Clear'; },3500); return; } U.spots=[]; saveNow(); drawSpots(); if(spotting) addBar(); });
  /* through the form, like a place, so that anybody can send them (the owner, November 21, 2026): one line a spot in the form's text,
     which holds about 1,500 characters, so a long list goes as several links (tools/spotlines.py reads them back) */
  const lines=S.map((x,i)=>(i+1)+'. '+x.lat.toFixed(5)+', '+x.lon.toFixed(5)+(x.note?' '+x.note:'')), parts=[]; let cur=[];
  lines.forEach((l,i)=>{ if(cur.length&&cur.map(j=>lines[j]).join('\n').length+l.length+1>1400){ parts.push(cur); cur=[]; } cur.push(i); }); if(cur.length) parts.push(cur);
  const send=el('div',{class:'row',style:'margin-bottom:8px'}); parts.forEach(pt=>{ const a=S[pt[0]], L=shareLinks('lead',{place:'Spots: '+pt.length+' marked for research',where:a.lat.toFixed(5)+', '+a.lon.toFixed(5),text:pt.map(j=>lines[j]).join('\n'),source:'I was there',access:''});
    send.append(signLink(ext(L.form||L.gh,parts.length>1?'Send spots '+(pt[0]+1)+' to '+(pt[pt.length-1]+1):'Send to the public Atlas','btn sm pri spots-send'),L)); });
  cp.classList.remove('pri');
  c.append(el('div',{},el('b',{text:S.length+(S.length===1?' spot':' spots')+' to research'}),
    el('p',{text:'Marks you dropped on buildings worth looking into'+(noted?', '+noted+' with a note':'')+'. Send them to the public Atlas to have them researched (a page opens, filled in; press Submit there), then clear them.'}),
    send,el('div',{class:'row'},cp,sh,mo,cl))); }
function openForm(seed){
  const editing=!!seed.id, s=editing?seed:{lat:seed.lat,lon:seed.lon,name:seed.name||'',town:'',years:'',cat:'industry',st:'ruins',prec:'site',acc:seed.story?'ask':'public',eff:'walk',story:seed.story||'',link:'',from:seed.from};
  const v=$('#v-detail'); v.textContent=''; showView('detail'); dropFormPin();
  const atText=()=>s.lat.toFixed(5)+', '+s.lon.toFixed(5)+(editing||!map?'':' \u00b7 drag the pink pin on the map to adjust');
  if(!editing&&map){      /* the pin stays movable until the place is saved */
    formPin=L.marker([s.lat,s.lon],{draggable:true,keyboard:false,zIndexOffset:900,icon:L.divIcon({className:'formpin',html:'',iconSize:[26,26],iconAnchor:[13,13]})}).addTo(map);
    formPin.on('drag dragend',()=>{ const ll=formPin.getLatLng(); s.lat=+ll.lat.toFixed(6); s.lon=+ll.lng.toFixed(6); const t=$('#f-at'); if(t) t.textContent=atText(); }); }
  const f=(id,label,node)=>el('label',{class:'field',for:id,style:'margin-top:8px'},el('span',{text:label}),node);
  const opt=(map,val,id)=>{ const x=el('select',{id:id},Object.keys(map).map(k=>el('option',{value:k,text:Array.isArray(map[k])?map[k][0]:map[k]}))); x.value=val; return x; };
  const name=el('input',{type:'text',id:'f-name',required:true}); name.value=s.name;
  const town=el('input',{type:'text',id:'f-town'}); town.value=s.town||'';
  const years=el('input',{type:'text',id:'f-years',placeholder:'e.g. 1880–1924'}); years.value=s.years||'';
  const cat=opt(CAT,s.cat,'f-cat'), st=opt(STS,s.st,'f-st'), prec=opt({exact:'Exact',site:'On site',area:'Approximate'},s.prec,'f-prec'), acc=opt(ACC,s.acc,'f-acc'), eff=opt(EFF,s.eff,'f-eff');
  const story=el('textarea',{id:'f-story',placeholder:'What stood here, what is left, where you heard about it'}); story.value=s.story||'';
  const link=el('input',{type:'url',id:'f-link',placeholder:'https://'}); link.value=(s.links&&s.links[0]&&s.links[0][1])||'';
  const err=el('p',{style:'color:var(--warn);margin:8px 0 0'});
  const form=el('form',{class:'pad',style:'padding-block:12px',onsubmit:e=>{ e.preventDefault();
    if(!name.value.trim()){ err.textContent='Give the place a name.'; name.focus(); return; }
    let url=link.value.trim(); if(url&&!/^https?:\/\//i.test(url)){ err.textContent='Links need to start with http:// or https://'; link.focus(); return; }
    const o={id:editing?s.id:'my-'+Date.now().toString(36),mine:true,name:name.value.trim(),name2:'',town:town.value.trim(),years:years.value.trim(),reg:s.reg||'',cat:cat.value,st:st.value,prec:prec.value,acc:acc.value,eff:eff.value,conf:'lead',lat:s.lat,lon:s.lon,tags:[],story:story.value.trim(),look:'',hook:'',accn:'',links:url?[['Source',url]]:[],now:false,from:s.from};
    if(editing) U.custom=U.custom.map(x=>x.id===o.id?o:x); else U.custom.push(o);
    if(o.from){ const fl=logById(o.from.log), fn=fl&&fl.notes.find(x=>x.t===o.from.t); if(fn){ fn.pl=o.id; saveNow(); } }
    save(); refresh(); select(o,false); }},
    el('button',{class:'btn sm',type:'button',onclick:()=>{ if(editing) select(seed,false); else deselect(); }},'← Cancel'),
    el('h2',{style:'font-size:22px;margin-top:8px',text:editing?'Edit your place':'Add a place'}),
    el('p',{class:'mono',id:'f-at',style:'color:var(--mute);margin:2px 0 0',text:atText()}),
    f('f-name','Name',name),el('div',{class:'row'},f('f-town','Town',town),f('f-years','Years',years)),
    el('div',{class:'row'},f('f-cat','Kind of place',cat),f('f-st',"What's left",st)),
    el('div',{class:'row'},f('f-acc','Access',acc),f('f-eff','Effort',eff)),
    f('f-prec','How sure is the pin?',prec),f('f-story','Notes',story),f('f-link','Source link',link),err,
    el('div',{class:'row',style:'margin-top:12px'},el('button',{class:'btn pri',type:'submit'},editing?'Save changes':'Save place')),
    el('p',{style:'color:var(--mute);font-size:12.5px;margin-top:10px',text:'Places you add are saved in this browser. Use Guide › Your data to back them up or hand them to Claude to merge into the master list.'}));
  v.append(form); name.focus();
}

/* ---------- sending a visit report or a lead to the Atlas ----------
   The site has no server, so a report leaves the reader's browser by one of three doors, each opened already filled in:
     - a Google Form the owner keeps (no account needed to send; GUIDE.md section 15 says how it is made). Until SHARE.form
       holds its address the button is not shown;
     - a GitHub issue form (.github/ISSUE_TEMPLATE/lead.yml and visit.yml; the sender needs a free GitHub account);
     - the clipboard, as plain text.
   Nothing is sent until the reader presses Submit on the page that opens. What arrives is read by tools/inbox.py and is
   treated as a tip to be checked, never as fact. */
const SHARE={gh:'https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/issues/new',
  /* the owner's Google Form and its question ids; tools/form_ids.py prints these two lines from the form's link */
  form:'https://docs.google.com/forms/d/e/1FAIpQLScsxGx4EgDT2vQqAkU_JkCOlY7arNAGa9da0-55y6K6v1r_Dw/viewform',
  ent:{kind:'entry.1512318193',place:'entry.1603685238',where:'entry.1784127289',text:'entry.245411565',source:'entry.1131631114',access:'entry.2120312031',credit:'entry.623303993'}};
const cut=(t,n)=>{ t=String(t||''); return t.length>n?t.slice(0,n-1)+'…':t; };
/* f: {place, where, text, source, access} for a lead; for a visit also {id, when, found, spot} */
function legoLine(f){ return 'Legos seen: '+({p:'pegs',h:'holes',n:'none'})[f.k]+(f.t?'; triglyphs too':'')+(f.k!=='n'&&legoN(f.n)?'; '+legoN(f.n):''); }
function stoneSent(f){ return 'Building says: "'+String(f.x||'').replace(/"/g,"'")+'"'+(f.w?' ('+f.w+')':''); }
function shareText(kind,f){ if(kind==='bug') return ['A bug in the Lost & Hidden Atlas app','What happened: '+(f.text||''),'With it: '+(f.about||'')].join('\n');
  if(kind==='stone') return ['Words on a building on the Lost & Hidden Atlas','Place: '+f.place+(f.id?' ('+f.id+')':''),stoneSent(f)].join('\n');
  if(kind==='lego') return ['Legos on a place on the Lost & Hidden Atlas','Place: '+f.place+(f.id?' ('+f.id+')':''),legoLine(f),'More: '+(f.text||'')].join('\n');
  if(kind==='problem') return ['A problem with a place on the Lost & Hidden Atlas','Place: '+f.place+(f.id?' ('+f.id+')':''),'Problem: '+(f.reason||''),'More: '+(f.text||'')].join('\n');
  return (kind==='visit'?['Visit report for the Lost & Hidden Atlas','Place: '+f.place+(f.id?' ('+f.id+')':''),'Visited: '+(f.when||''),'Found: '+(f.found||''),'What is there: '+(f.text||''),'Access as found: '+(f.access||''),'True spot: '+(f.spot||'the pin is right, or not known')]
    :['A place for the Lost & Hidden Atlas','Place: '+(f.place||''),'Where: '+(f.where||''),'What I know: '+(f.text||''),'Source or how I know: '+(f.source||''),'Can the public go there: '+(f.access||'')]).join('\n'); }
/* "Report a bug" (the owner, December 25, 2026: "we have, like, sending stuff to the Atlas, but we don't have, like, bug reports"). In Settings,
   above the debug report: a box for what went wrong. It is sent the way a report about a place is (the form, or a GitHub issue), as a
   problem whose place is BUGPLACE and whose words begin "App bug:", which tools/inbox.py tells apart and keeps for the maintainer
   (is_bug() in tools/inboxrule.py). With it go the things a fix needs and nothing about the reader: bugAbout() is that line, shown
   before anything is sent. The Atlas and its build of places, the system and the browser, the size of the screen, and the settings
   that differ from how they come. NEVER a position, a start place, the last view, a place of the reader's own, a walk, the diary, or
   the name to credit: so only settings that are a number, a switch or one of a list's words, never one the reader typed. */
const BUGPLACE='The Atlas app (not a place)', BUGTYPED={creditName:1,kitSign:1};
function bugDevice(){ const u=navigator.userAgent||'', os=(/Android [\d.]+/.exec(u)||/(?:iPhone|CPU) OS [\d_]+/.exec(u)||/Windows NT [\d.]+/.exec(u)||/Mac OS X [\d_.]+/.exec(u)||/CrOS/.exec(u)||/Linux/.exec(u)||[''])[0].replace(/_/g,'.').replace(/^CPU OS/,'iPad OS'),
  br=(/(Firefox|Edg|SamsungBrowser|Chrome|Version)\/\d+/.exec(u)||[''])[0].replace(/^Version/,'Safari').replace('/',' '); return [os,br].filter(Boolean).join(', ')||'device not known'; }
function bugAbout(){ const set=U.set||{}, ch=Object.keys(SET0).filter(k=>!BUGTYPED[k]&&k in set&&set[k]!==SET0[k]&&typeof set[k]!=='object').map(k=>k+'='+String(set[k]).replace(/[^\w#.-]/g,'').slice(0,16));
  return [NATIVE?'Atlas app '+(APPNEW.mine||'of a build not known'):'Atlas on the web','places '+(D.v||'?'),bugDevice(),'screen '+innerWidth+' x '+innerHeight+' x'+(+(window.devicePixelRatio||1).toFixed(1)),ch.length?'settings changed: '+ch.slice(0,16).join(' '):'settings as they come'].join(', '); }
const bugText=x=>shareText('bug',{text:String(x||'').trim(),about:bugAbout()});
function shareLinks(kind,f){ const q=o=>Object.keys(o).filter(k=>o[k]).map(k=>encodeURIComponent(k)+'='+encodeURIComponent(cut(o[k],1500))).join('&');
  if(kind==='stone'){ f=Object.assign({},f,{found:stoneSent(f),text:'',when:'',access:'',spot:''}); kind='lego'; }      /* travels the same way as a Legos report */
  if(kind==='bug'){ f={place:BUGPLACE,id:'',reason:'App bug',text:[f.text,f.about].filter(Boolean).join(' | '),bug:1}; kind='problem'; }      /* a problem, the kind the form and the issue template know: told apart by its place and its first words */
  if(kind==='lego') f=Object.assign({},f,{found:f.found||legoLine(f),when:f.when||'',access:'',spot:''});      /* it travels as a visit report, a kind the form and the issue template already know; tools/inbox.py reads the first words */
  const gh=SHARE.gh+'?'+(kind==='problem'?q({template:'problem.yml',title:f.bug?'App bug: '+cut(f.text,70):'Problem: '+cut(f.place,80),place:f.place+(f.id?' ('+f.id+')':''),problem:f.reason,more:f.text}):kind==='visit'||kind==='lego'
    ?q({template:'visit.yml',title:(kind==='lego'?(/^Building says/.test(f.found||'')?'Stone: ':'Legos: '):'Visit: ')+cut(f.place,80),place:f.place+(f.id?' ('+f.id+')':''),when:f.when,found:f.found,there:f.text,access:f.access,spot:f.spot})
    :q({template:'lead.yml',title:'Lead: '+cut(f.place||'a place',80),place:f.place,where:f.where,know:f.text,source:f.source}));
  let form='', vals=null;
  if(SHARE.form&&SHARE.ent.place){ const e=SHARE.ent, o={}; vals={}; const put=(k,v)=>{ if(e[k]&&v){ o[e[k]]=v; vals[k]=cut(v,1500); } };
    put('kind',kind==='problem'?'A problem with a place':kind==='visit'||kind==='lego'?'A visit report':'A place I know about'); put('place',f.place+(kind!=='lead'&&f.id?' ('+f.id+')':''));
    put('where',kind==='problem'||kind==='lego'?'':kind==='visit'?[f.when?'Visited '+f.when:'',f.spot?'true spot '+f.spot:''].filter(Boolean).join('; '):f.where);
    put('text',f.bug?'App bug: '+f.text:kind==='problem'?['Problem: '+(f.reason||''),f.text].filter(Boolean).join('. '):kind==='visit'||kind==='lego'?[f.found,f.text].filter(Boolean).join('. '):f.text); put('source',f.source); put('access',f.access); if(!f.bug) put('credit',String(pref('creditName')||'').trim());      /* the name saved in Settings, if any: the form's "Name to credit?" */
    form=SHARE.form+(SHARE.form.indexOf('?')<0?'?':'&')+'usp=pp_url&'+q(o); }
  return {gh:gh,form:form,vals:vals}; }
/* ---- a signature on what this device sends (the owner, December 5, 2026: "is there some sort of way to have a this was sent from this
   installation of the app") ----
   Off unless the reader switches on "Sign what I send" in Settings: a signature is the same key each time, so it ties a reader's reports
   together, and nobody is given that without asking. With it on, a key pair is made on the device (ECDSA, P-256). The private half is
   kept by the browser as a key that cannot be exported, in a store of its own that no backup carries; the public half can be copied from
   Settings. Each Send link to the form then ends its words with one bracketed mark, signed over the form's six answers and the minute
   (tools/sigrule.py checks it, and says what the mark is). A link is made unsigned first and signed a moment later, so a tap in that
   instant sends an unsigned report, which is only a tip like any other. Tests: tools/sign_test.js, tools/sigrule_test.py. */
const SIG={p:null,key:null,pub:'',id:''}, SIG_ROOM=240;
const b64u=buf=>btoa(String.fromCharCode.apply(null,new Uint8Array(buf))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const sigNorm=t=>String(t==null?'':t).replace(/[ \t\r\n\u00a0]+/g,' ').replace(/^ +| +$/g,'');
function sigInit(){ if(SIG.p) return SIG.p;
  SIG.p=(async()=>{ if(!(window.crypto&&crypto.subtle&&window.indexedDB)) throw new Error('this browser cannot sign');
    const db=await new Promise((res,rej)=>{ const r=indexedDB.open('lost-hidden-atlas-key',1); r.onupgradeneeded=()=>r.result.createObjectStore('k'); r.onsuccess=()=>res(r.result); r.onerror=()=>rej(r.error); });
    let pair=await new Promise((res,rej)=>{ const q=db.transaction('k').objectStore('k').get('pair'); q.onsuccess=()=>res(q.result); q.onerror=()=>rej(q.error); });
    if(!pair){ pair=await crypto.subtle.generateKey({name:'ECDSA',namedCurve:'P-256'},false,['sign','verify']);
      await new Promise((res,rej)=>{ const tx=db.transaction('k','readwrite'); tx.objectStore('k').put(pair,'pair'); tx.oncomplete=()=>res(); tx.onerror=()=>rej(tx.error); }); dlog('sign','a key was made on this device'); }
    const raw=await crypto.subtle.exportKey('raw',pair.publicKey); SIG.pub=b64u(raw); SIG.key=pair.privateKey;
    SIG.id=[...new Uint8Array(await crypto.subtle.digest('SHA-256',raw))].slice(0,4).map(x=>x.toString(16).padStart(2,'0')).join(''); return SIG; })();
  SIG.p.catch(e=>{ SIG.p=null; dlog('sign','no key: '+((e&&e.message)||e)); }); return SIG.p; }
/* What is signed: the minute, and where the place is (its name when the row gives no position). Nothing else: the person chooses and
   fills in the form's other answers by hand after this, and a signature over all six answers failed on the owner's own first two rows
   for that reason (December 6, 2026). The mark carries the public key, so the inbox knows every device's rows, listed or not. */
async function sigTag(v){ const S=await sigInit(), t=Math.floor(Date.now()/60000), msg=['atlas-sig-v2',String(t),sigNorm(v.where)||sigNorm(v.place)].join('\n');
  return '[signed by this phone v2 t='+t+' p='+S.pub+' s='+b64u(await crypto.subtle.sign({name:'ECDSA',hash:'SHA-256'},S.key,new TextEncoder().encode(msg)))+']'; }
function signLink(a,L){ if(!a||!L||!L.form||!L.vals||!pref('sign')) return a;
  const v=Object.assign({},L.vals); v.text=cut(v.text||'',1500-SIG_ROOM);      /* room is left for the mark inside the form's limit */
  sigTag(v).then(tag=>{ const e=SHARE.ent, o={}; v.text=(v.text?v.text+' ':'')+tag; Object.keys(v).forEach(k=>{ if(e[k]&&v[k]) o[e[k]]=v[k]; });
    a.href=SHARE.form+(SHARE.form.indexOf('?')<0?'?':'&')+'usp=pp_url&'+Object.keys(o).map(k=>encodeURIComponent(k)+'='+encodeURIComponent(o[k])).join('&'); a.dataset.signed=SIG.id; },()=>{});
  return a; }
/* ---- photos for the public Atlas (the owner, December 6, 2026: "I want to be able to have photos from other people and me. It needs to
   be easy. It needs to be like select photo, upload, boom, boom, boom ... as minimal typing as possible") ----
   On a place page: tap, pick photos in the phone's own picker, tap Send. The first time there is one tick to give (the photo is theirs,
   shared under CC BY 4.0) and a name to credit that may be left empty; both are remembered, so after that it is pick and Send. Each
   photo is drawn onto a canvas at 1600 pixels at most and saved from there as a JPEG, so nothing but pixels leaves the device: no
   place it was taken, no camera, no time. It goes as one message to the receiver, a script in the owner's Google account
   (source/receiver/photos.gs) whose address comes with the place data (D.pto, from tools/sendto.py), so the address can change
   without a new app; with no address the button is not there. Nothing sent is shown until a person has looked at it (GUIDE.md
   section 15, "Photos people send"). With "Sign what I send" on, each photo is signed over the minute, the place and the picture's
   own hash (tools/sigrule.py, photo_message). Tests: tools/sendphoto_test.js, tools/receiver_test.js. */
const PH={terms:'p1',max:1600,q:0.85,most:6,room:1900000,about:'https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/blob/main/LICENSE.md#photos-you-send'};      /* terms: the version of the photo terms in LICENSE.md the tick agrees to; a change of substance there gets a new version here and in the receiver's TERMS */
SHARE.photo=(D&&D.pto)||'';
try{ window.__atlasPhotoTo=u=>{ SHARE.photo=u||''; }; }catch(e){}
const phCount=k=>k+' photo'+(k===1?'':'s');
/* What has been sent, and where it stands (the owner, December 7, 2026: "it's not super clear if you've already sent a place to the atlas
   and it hasn't been accepted yet, or if it like is in progress. Same with pictures"). A photo is known by the first twelve letters of
   the SHA-256 of the bytes that were sent: the phone works that out itself and keeps it (U.sentPh[<place or pin>].h, and U.sentMv[<a walk's
   photo>] when it was sent from its card), and the place data says what came of every photo somebody has looked at (D.phd, written by
   tools/make.py from source/inbox/photos_done.txt): a place id when it was taken for that place, 1 when it is kept for later, 0 when it
   is not used. A hash the data does not have is still waiting. Photos sent by builds 0.1.295 to 0.1.301 were counted and not hashed:
   the page says how many and that it cannot tell what came of them. Test: tools/sentstatus_test.js. */
let PHD=(D&&D.phd)||{};
try{ window.__atlasPhotoDone=o=>{ PHD=o||{}; }; }catch(e){}
const sentDay=d=>{ const m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(d||''); if(!m) return String(d||''); return new Date(+m[1],+m[2]-1,+m[3]).toLocaleDateString(undefined,Object.assign({month:'short',day:'numeric'},+m[1]===new Date().getFullYear()?{}:{year:'numeric'})); };
const phSaidOne=h=>{ const v=PHD[h]; return !h?'':v===undefined?'waiting to be looked at':v===0?'not used':v===1?'kept for later':'on the Atlas'; };
function phTally(ids){ const t={n:0,d:'',on:0,held:0,no:0,wait:0,old:0};
  ids.forEach(id=>{ const q=(U.sentPh||{})[id]; if(!q||!q.n) return; const H=Array.isArray(q.h)?q.h:[]; t.n+=q.n; if(String(q.d||'')>t.d) t.d=String(q.d); t.old+=Math.max(0,q.n-H.length);
    H.forEach(h=>{ const v=PHD[h]; if(v===undefined) t.wait++; else if(v===0) t.no++; else if(v===1) t.held++; else t.on++; }); });
  return t.n?t:null; }
function phSaid(t,bare){ const parts=[]; if(t.on) parts.push(t.on+' on the Atlas'); if(t.held) parts.push(t.held+' kept for later'); if(t.no) parts.push(t.no+' not used'); if(t.wait) parts.push(t.wait+' waiting to be looked at');
  const head=(bare?'':'You sent ')+phCount(t.n)+(t.d?(t.n===1?' on ':', the last on ')+sentDay(t.d):'');
  if(!parts.length) return head+'. That was before the app kept track of each one, so it cannot say what came of '+(t.n===1?'it':'them')+'.';
  return head+': '+parts.join(', ')+(t.old?', '+t.old+' from before the app kept track':'')+'.'; }
const phIds=s=>[s.id].concat(s.mine?[]:twinsOf(s.id).map(m=>m.id));      /* a public place's page counts the photos sent from a pin that stepped aside for it */
function phStatDraw(s){ const host=$('#ph-stat-at'); if(!host) return; host.textContent=''; const t=phTally(phIds(s)); if(t) host.append(el('p',{id:'ph-stat',class:'sstat'},phSaid(t))); }
function phBtn(s){ if(!SHARE.photo||navigator.onLine===false) return null;
  const inp=el('input',{type:'file',id:'ph-file',accept:'image/*',multiple:true,hidden:true,tabindex:'-1'}), b=el('button',{class:'btn sm',type:'button',id:'d-addphoto',title:'Send a photo of this place to the public Atlas'},s.mine?'Send a photo':'Add your photo');
  b.addEventListener('click',()=>inp.click());
  inp.addEventListener('change',()=>{ const fs=[...(inp.files||[])]; inp.value=''; if(fs.length) phBox(s,fs); });
  return el('span',{class:'phadd'},b,inp); }
async function phShrink(file){ const src=URL.createObjectURL(file);
  try{ const img=await new Promise((res,rej)=>{ const i=new Image(); i.onload=()=>res(i); i.onerror=()=>rej(new Error('not a picture')); i.src=src; });
    const W=img.naturalWidth, H=img.naturalHeight; if(!(W>0&&H>0)) throw new Error('not a picture');
    const k=Math.min(1,PH.max/Math.max(W,H)), w=Math.max(1,Math.round(W*k)), h=Math.max(1,Math.round(H*k)), c=document.createElement('canvas'); c.width=w; c.height=h;
    const g=c.getContext('2d'); g.fillStyle='#fff'; g.fillRect(0,0,w,h); g.drawImage(img,0,0,w,h);
    let q=PH.q, blob=null; for(let i=0;i<4;i++){ blob=await new Promise(res=>c.toBlob(res,'image/jpeg',q)); if(blob&&blob.size<=PH.room) break; q-=0.15; }
    if(!blob||blob.size>PH.room) throw new Error('too large');
    return {blob:blob,w:w,h:h,url:URL.createObjectURL(blob),mid:(file&&file.mid)||'',la:file&&file.la,lo:file&&file.lo}; }
  finally{ URL.revokeObjectURL(src); } }
async function phBox(s,files){ const host=$('#sendph-at'); if(!host) return; host.textContent='';
  const over=files.length>PH.most; files=files.slice(0,PH.most);
  const box=el('div',{id:'sendph',class:'sharebox'},el('p',{class:'snote ph-wait',style:'display:block',text:'Getting the photo'+(files.length===1?'':'s')+' ready…'})); host.append(box);
  const list=[]; let bad=0;
  for(const f of files){ try{ list.push(await phShrink(f)); }catch(e){ bad++; } }
  if(!box.isConnected){ list.forEach(ph=>URL.revokeObjectURL(ph.url)); return; }
  phDraw(s,box,list,{bad:bad,over:over}); }
/* An odd find's photo goes inside the landmark it stands beside (the owner, December 7, 2026: "Maybe they could be inside the pin or
   something?"). The place offered: the nearest public place within 60 m of a pin whose kind is "Odd find". Sent for it, the photo
   carries that place's id, the words "Odd find: <the pin's name>" and the pin's own position, and is put in that place's gallery when
   somebody has looked (tools/photo_inbox.py take --more --odd --at row). */
function phFor(s){ if(!s.mine||s.cat!=='curio') return null; const p=pos(s), k=Math.cos(p.lat*Math.PI/180); let best=null, bd=60;
  for(const b of BASE){ const dy=(b.lat-p.lat)*111320; if(dy>60||dy<-60) continue; const dx=(b.lon-p.lon)*111320*k; if(dx>60||dx<-60) continue; const d=Math.hypot(dx,dy); if(d<=bd){ bd=d; best=b; } }
  return best; }
/* A photo sent from a pin of the reader's own that is no odd find (the owner, December 26, 2026: "I was adding them from pins that
   weren't like attached to buildings ... I took them right in front of the building and they were on a walk ... there might just need to
   be a button that's like, click this, attach it to an existing pin. Because you're not always submitting ones for a building that
   doesn't exist yet"). The box asks which place the photo shows: the public places within PHNEAR.far metres of the pin, the nearest
   first and PHNEAR.most at most, and "A place that is not on the Atlas yet". The nearest is chosen to begin with when it is within
   PHNEAR.sure metres; farther off the reader chooses, since a photo is taken from across the street and the nearest pin is often
   the wrong building. Sent for a place, the photo carries that place's id with the pin's own name and position, so whoever looks
   at it sees both, and nothing is shown before that look. An odd find's pin keeps its own offer (phFor). */
const PHNEAR={far:150,sure:60,most:3};
function phNear(s){ if(!s.mine||s.cat==='curio') return []; const p=pos(s), k=Math.cos(p.lat*Math.PI/180), R=PHNEAR.far, out=[];
  for(const b of BASE){ const dy=(b.lat-p.lat)*111320; if(dy>R||dy<-R) continue; const dx=(b.lon-p.lon)*111320*k; if(dx>R||dx<-R) continue; const d=Math.hypot(dx,dy); if(d<=R) out.push([b,d]); }
  return out.sort((a,b)=>a[1]-b[1]).slice(0,PHNEAR.most); }
/* "Tap the building" (the owner, December 26, 2026: he drops a pin and sends, and whoever looked was left with bare coordinates among
   several houses; offered on a card he chose this over a list of buildings from an outside map service). For a photo of a place the
   Atlas does not have, sent from a pin of the reader's own: one press shows the satellite view close up, and one tap puts the pin on
   the building, to be sent from there. Nothing is looked up and nothing is sent by the tap. Leaving it out keeps the pin, which is
   the thing to do for a ruin or a wood. The wait for the tap is pickingHome as a function, so every layer on the map that already
   stands aside while a start place is picked stands aside for this too; it carries the pin's id and the way back to the layer. */
function phTap(s,done){ if(!map) return; tapStop(); setAsking(false);
  const was=U.ui.base, air=was==='sat'||was==='leaf', layer=k=>{ setBase(k); if(cmp.on) setCmp(); };      /* an aerial already showing is left as it is */
  if(!air) layer('sat');
  const q=pos(s); map.setView([q.lat,q.lon],19,{animate:false});
  const f=(la,lo)=>done(+(+la).toFixed(6),+(+lo).toFixed(6)); f.id=s.id; f.back=()=>{ if(!air&&U.ui.base==='sat') layer(was); };
  pickingHome=f; stage.classList.add('adding'); $('#addbar').hidden=false; $('#addbar span').textContent='Tap the building.'; }
function tapStop(){ const f=pickingHome; if(typeof f!=='function') return; pickingHome=false; stage.classList.remove('adding'); $('#addbar').hidden=true; f.back(); }
function phDraw(s,box,list,o){ box.textContent=''; const n=list.length, one=n===1, shut=()=>{ list.forEach(ph=>URL.revokeObjectURL(ph.url)); box.remove(); };
  /* A mark on one picture of several (the owner, December 7, 2026: a "sign or plaque" mark, "make sure it works for multiple send ...
     to only mark the one"; and for an odd find at a place, "click the place, add a photo to the place ... and mark it as an odd find.
     And like maybe that should be the way to do it"). Under each picture: "Sign" (a plaque, a cornerstone, a house number: it is read
     for what it says, and shown only if it is a good picture) and, on a place's page, "Odd find" (something of its own at the place:
     it goes in the place's gallery, labelled). One or neither. The mark goes in front of the name the photo is sent with, which the
     receiver takes as it is; a walk's photo sent from its card goes with where it was taken, for the odd find's dot. */
  if(n){ const strip=el('div',{class:'sendph-ts'}); list.forEach(ph=>{ const mk=(k,cls,label,tip)=>el('button',{type:'button',class:'phm '+cls,'aria-pressed':String(ph.mark===k),title:tip,onclick:()=>{ ph.mark=ph.mark===k?'':k; phDraw(s,box,list,o); }},label);
      strip.append(el('span',{class:'sendph-t'},el('img',{src:ph.url,alt:''}),
        el('button',{type:'button',class:'sendph-x','aria-label':'Leave this one out',title:'Leave this one out',onclick:()=>{ list.splice(list.indexOf(ph),1); URL.revokeObjectURL(ph.url); if(list.length) phDraw(s,box,list,o); else box.remove(); }},'×'),
        el('span',{class:'phms'},mk('sign','phm-sign','Sign','A sign, plaque, cornerstone or house number: it is read for what it says'),s.mine?null:mk('odd','phm-odd','Odd','An odd find at this place: it goes in the place\u2019s photos, labelled')))); });
    box.append(strip,el('p',{class:'snote',style:'display:block;margin:0 0 6px',text:s.mine?'Tap Sign under a photo of a plaque or a house number.':'Tap Sign under a photo of a plaque or a house number, Odd under an odd find at this place.'})); }
  if(o.bad) box.append(el('p',{class:'snote',style:'display:block;margin-bottom:6px',text:(o.bad===1?'One file':o.bad+' files')+' could not be read as a picture.'}));
  if(o.over) box.append(el('p',{class:'snote',style:'display:block;margin-bottom:6px',text:'Only the first '+PH.most+' are taken at a time.'}));
  if(!n){ box.append(el('div',{class:'row'},el('button',{class:'btn sm',type:'button',id:'ph-cancel',onclick:shut},'Close'))); return; }
  const need=pref('photoOk')!==PH.terms, name=String(pref('creditName')||'').trim();
  const tick=need?el('input',{type:'checkbox',id:'ph-ok'}):null, cred=name?null:el('input',{type:'text',id:'ph-credit',maxLength:60,autocomplete:'off',placeholder:'Name to credit (optional)','aria-label':'Name to credit (optional)'});
  const send=el('button',{class:'btn sm pri',type:'button',id:'ph-send',disabled:need},'Send '+phCount(n));
  if(tick){ tick.addEventListener('change',()=>{ send.disabled=!tick.checked; });
    box.append(el('label',{class:'ph-okl',for:'ph-ok'},tick,el('span',null,(one?'I took this photo and share it':'I took these photos and share them')+' under CC BY 4.0: anyone may use '+(one?'it':'them')+', with credit. ',ext(PH.about,'What that means')))); }
  box.append(cred||el('p',{class:'snote',style:'display:block;margin-bottom:6px',text:'Credited to '+name+'.'}));
  const near=phFor(s), forK=near?el('input',{type:'checkbox',id:'ph-for',checked:!o.own}):null;
  if(forK){ forK.addEventListener('change',()=>{ o.own=!forK.checked; }); box.append(el('label',{class:'ph-okl',for:'ph-for'},forK,el('span',null,'Put '+(one?'it':'them')+' inside \u201c'+cut(near.name,48)+'\u201d, the place beside this odd find. Untick to send '+(one?'it':'them')+' as a place of its own.'))); }
  const N=near?[]:phNear(s);
  if(N.length&&(o.of===undefined||(o.of&&!N.some(x=>x[0].id===o.of)))) o.of=N[0][1]<=PHNEAR.sure?N[0][0].id:'';      /* kept through a redraw of the box (a mark set on a picture) */
  const tap=map&&s.mine&&s.cat!=='curio'?el('div',{id:'ph-tap',hidden:!!(N.length&&o.of)},
    o.tapped?el('p',{class:'snote',style:'display:block;margin:0 0 4px',text:'Your pin is on the building you tapped.'}):null,
    el('button',{class:'btn sm',type:'button',id:'ph-tap-go',onclick:()=>phTap(s,(la,lo)=>{ movePin(s,la,lo,'by tapping the building, before sending a photo'); saveNow(); o.tapped=true; refresh(); drawSel();
      const was=$('#phpin .phmove'); if(was) was.remove();      /* "this pin is where you stood" no longer holds */
      if(box.isConnected){ phDraw(s,box,list,o); box.scrollIntoView({block:'nearest'}); } })},o.tapped?'Tap it again':'Tap the building'),
    o.tapped?null:el('small',{class:'snote',style:'display:block;margin-top:4px',text:'Optional. It tells your building from the ones beside it. For a ruin or woods, just send.'})):null;
  if(N.length){
    const fs=el('fieldset',{id:'ph-of',class:'ph-of'},el('legend',{text:'Which place '+(one?'does this photo':'do these photos')+' show?'}));
    const opt=(v,label)=>{ const r=el('input',{type:'radio',name:'ph-of',value:v,checked:o.of===v}); r.addEventListener('change',()=>{ if(r.checked){ o.of=v; if(tap) tap.hidden=!!v; } }); return el('label',{class:'ph-okl'},r,el('span',{text:label})); };
    N.forEach(x=>fs.append(opt(x[0].id,cut(x[0].name,48)+' \u00b7 '+nmDist(x[1]/1609.344)))); fs.append(opt('','A place that is not on the Atlas yet')); box.append(fs); }
  if(tap) box.append(tap);
  box.append(el('div',{class:'row'},send,el('button',{class:'btn sm',type:'button',id:'ph-cancel',onclick:shut},'Cancel')),
    el('p',{class:'snote',style:'display:block;margin-top:6px',text:'Location and camera details are removed before '+(one?'it leaves':'they leave')+' this device. '+(one?'It shows':'They show')+' on the public Atlas once '+(one?'it has':'they have')+' been looked at.'+(need?'':' Shared under CC BY 4.0, as you agreed before.')}));
  send.addEventListener('click',()=>{ if(need) setPref('photoOk',PH.terms); if(cred&&cred.value.trim()) setPref('creditName',cred.value.replace(/\s+/g,' ').trim().slice(0,60)); const of=N.length&&o.of?N.find(x=>x[0].id===o.of):null; phGo(s,box,list,forK&&forK.checked?near:of?of[0]:null); }); }
async function phGo(s,box,list,into){ box.textContent=''; const say=el('p',{id:'ph-say',class:'snote ph-wait',style:'display:block'}); box.append(say);
  let done=0, why='', blind=0; const left=[], hs=[], mids=[];
  for(let i=0;i<list.length;i++){ say.textContent='Sending '+(list.length>1?(i+1)+' of '+list.length:'the photo')+'…';
    try{ const r=await phPost(s,list[i],into);
      if(r.ok){ done++; if(r.blind) blind++; hs.push(r.h||''); if(list[i].mid) mids.push([list[i].mid,r.h||'']); URL.revokeObjectURL(list[i].url); }
      else { why=r.say||'The Atlas did not take it.'; dlog('photo','not taken for '+s.id+': '+(r.why||'no reason given')); left.push(...list.slice(i)); break; } }
    catch(e){ why=(e&&e.message)||'Try again in a moment.'; dlog('photo','could not be sent for '+s.id+': '+why); left.push(...list.slice(i)); break; } }
  if(done){ if(!U.sentPh) U.sentPh={}; const q=U.sentPh[s.id]||{n:0}, H=Array.isArray(q.h)?q.h.slice():[], day=new Date().toISOString().slice(0,10); let n=q.n||0;
    hs.forEach(h=>{ if(h&&H.indexOf(h)>=0) return; n++; if(h) H.push(h); });      /* the same picture sent twice is one picture: the receiver keeps it once too */
    U.sentPh[s.id]=Object.assign({n:n,d:day},H.length?{h:H.slice(-80)}:{});
    mids.forEach(x=>{ if(!U.sentMv) U.sentMv={}; U.sentMv[x[0]]={d:day,h:x[1],to:s.id}; }); saveNow();
    dlog('photo',phCount(done)+' sent to the public Atlas for '+s.id+(into?', to go inside '+into.id:'')+' ('+list.map(ph=>ph.w+'x'+ph.h+(ph.mark?' '+ph.mark:'')).join(', ')+')'+(blind?', '+blind+' without an answer the browser would show':'')); }
  box.textContent=''; const shut=()=>{ left.forEach(ph=>URL.revokeObjectURL(ph.url)); box.remove(); };
  if(done) box.append(el('p',{class:'ph-done',text:'Sent '+phCount(done)+'. Thank you. '+(done===1?'It shows':'They show')+' on the public Atlas once '+(done===1?'it has':'they have')+' been looked at.'}));
  if(left.length) box.append(el('p',{class:'snote',style:'display:block;margin-bottom:6px',text:(left.length===1?(done?'One photo':'The photo'):left.length+' photos')+' could not be sent. '+why}),
    el('div',{class:'row'},el('button',{class:'btn sm pri',type:'button',id:'ph-again',onclick:()=>phGo(s,box,left,into)},'Try again'),el('button',{class:'btn sm',type:'button',id:'ph-cancel',onclick:shut},'Close')));
  else box.append(el('div',{class:'row'},el('button',{class:'btn sm',type:'button',id:'ph-cancel',onclick:shut},'Close')));
  if(done) phStatDraw(s); }
async function phPost(s,ph,into){ const buf=await ph.blob.arrayBuffer(), b64=await new Promise((res,rej)=>{ const r=new FileReader(); r.onload=()=>res(String(r.result).split(',')[1]||''); r.onerror=()=>rej(new Error('The photo could not be read.')); r.readAsDataURL(ph.blob); });
  const odd=ph.mark==='odd'||(into&&s.cat==='curio'&&ph.mark!=='sign'), p=s.mine?pos(s):s, at=odd&&!s.mine&&ph.la!=null&&ph.lo!=null?[ph.la,ph.lo]:[p.lat,p.lon];      /* an odd find from a walk goes with where it was taken; a pin of the reader's own with where it is now, moved or not */
  const o={v:1,place:into?into.id:(s.mine?'':s.id),name:cut((ph.mark==='sign'?'Sign: ':odd?'Odd find: ':'')+(s.name||''),120),lat:+(+at[0]).toFixed(6),lon:+(+at[1]).toFixed(6),credit:String(pref('creditName')||'').trim(),terms:PH.terms,app:(NATIVE?'android ':'web ')+(D.v||''),img:b64};
  let sha=''; try{ sha=[...new Uint8Array(await crypto.subtle.digest('SHA-256',buf))].map(x=>x.toString(16).padStart(2,'0')).join(''); }catch(e){}      /* kept by its first twelve letters, to say later what came of it */
  const h12=sha.slice(0,12);
  if(pref('sign')){ try{ if(!sha) throw new Error('the picture could not be hashed'); const S=await sigInit(), t=Math.floor(Date.now()/60000);
      o.s=b64u(await crypto.subtle.sign({name:'ECDSA',hash:'SHA-256'},S.key,new TextEncoder().encode(['atlas-photo-v1',String(t),o.place||o.lat.toFixed(6)+','+o.lon.toFixed(6),sha].join('\n')))); o.p=S.pub; o.t=t; }
    catch(e){ delete o.s; dlog('sign','a photo went unsigned: '+((e&&e.message)||e)); } }
  const body=JSON.stringify(o), head={'Content-Type':'text/plain;charset=utf-8'}, ac=new AbortController(), timer=setTimeout(()=>ac.abort(),90000);      /* plain text: the browser then sends it without asking the receiver's leave first, which a Google script cannot give */
  try{ let r;
    try{ r=await fetch(SHARE.photo,{method:'POST',headers:head,body:body,redirect:'follow',signal:ac.signal}); }
    catch(e){ /* Either there is no connection, or the browser sent it and would not show the answer. Sent once more in the way that asks for no
                 answer: if that goes out there is a connection, and the receiver keeps a photo it has twice only once. */
      try{ await fetch(SHARE.photo,{method:'POST',mode:'no-cors',headers:head,body:body,signal:ac.signal}); return {ok:true,blind:true,h:h12}; }
      catch(e2){ throw new Error('No connection to the Atlas. Try again when you have signal.'); } }
    let j=null; try{ j=await r.json(); }catch(e){}
    if(!j||typeof j.ok!=='boolean') throw new Error('The Atlas gave an answer that could not be read. Try again later.');
    j.h=h12; return j; }
  finally{ clearTimeout(timer); } }
/* one link that sends a spot, coordinates already filled in: from a field-log note or a long press on the map */
/* one quiet line under the two kinds of button, so it is plain which is which */
const WHICH=()=>el('p',{class:'which',text:'My places stay on this device. The public Atlas is the map everyone sees: what you send is checked before it goes on.'});
function spotLink(name,la,lo,text,label){ const L=shareLinks('lead',{place:name||'',where:(+la).toFixed(5)+', '+(+lo).toFixed(5),text:text||'',source:'I was there',access:''}); return signLink(ext(L.form||L.gh,label||'Send this spot to the public Atlas','btn sm spot-send'),L); }
function shareBox(kind,f){ const L=shareLinks(kind,f), cp=el('button',{class:'btn sm',type:'button'},'Copy as text'); cp.addEventListener('click',()=>copy(shareText(kind,f),cp));
  return el('div',{class:'sharebox'},
    el('p',{class:'snote',style:'display:block',text:kind==='bug'?'Send this so the app can be fixed. A page opens with it filled in; nothing is sent until you press Submit there. What you send is public, so leave out anything private.':(kind==='problem'||kind==='lego'||kind==='stone'?'Send this':kind==='visit'?'Send this report':'Send this place')+' so the map can be corrected for everyone. A page opens with it filled in; nothing is sent until you press Submit there. What you send is public, so leave out anything private. Reports are checked before the map changes.'}),
    el('div',{class:'row'},
      L.form?signLink(ext(L.form,'Send it (no account needed)','btn pri share-form'),L):null,
      ext(L.gh,L.form?'Post it on GitHub':'Post it on GitHub (free account)','btn sm share-gh'),cp)); }
/* ---------- visit reports ----------
   What was really there when the owner went: U.visits[id] = [{t:'2026-11-16', v:'found'|'else'|'nothing'|'blocked', x: what is there,
   a: access as found, at:[lat,lon] the true spot or null}], newest first. They travel in "Copy my additions for Claude"
   (Settings, Your data) and tools/visits.py turns that into a list of corrections to pins, texts and the LiDAR ledger. */
const VISIT={found:'Found it',else:'Something else is there',nothing:'Nothing there',blocked:'Could not get to it'};
let visitOpen=null;      /* {id, i} while a report is being written or edited; i is its place in the list, -1 for a new one */
/* "Report a problem with this place" (the owner, November 24, 2026, after meeting a modern church among the old buildings): the place is
   not what the Atlas is for, is gone or changed, has its pin or a fact wrong. Not a visit report: nobody has to have been there.
   It goes the way the other reports go (the form or a GitHub issue, kind "A problem with a place") and waits in the same inbox. */
const PROBLEMS=['Not what the Atlas is for','It is gone, or has changed','The pin is in the wrong spot','A fact is wrong','Something else'];
/* "What does the building say?" The words on a cornerstone, a datestone or over the door, read by somebody standing there. Kept on the
   device at once, shown on the page, and sent the way a visit report is (it begins: Building says: "..."). */
function stoneSection(s){ if(!U.stone) U.stone={}; const d=el('details',{class:'sec pad prob',id:'stone'},el('summary',{text:'What does the building say?'})), out=el('div',{id:'stone-out'});
  const mine=()=>U.stone[s.id]||null;
  const x=el('input',{type:'text',id:'stone-x',placeholder:'The words exactly, e.g. ERECTED 1892',maxlength:'240','aria-label':'The words on the building',value:(mine()||{}).x||''});
  const w=el('select',{id:'stone-w','aria-label':'Where the words are'},...[['','Where is it? (optional)'],['cornerstone','Cornerstone'],['datestone','Datestone'],['over the door','Over the door'],['gable','In the gable'],['tablet in the wall','Tablet in the wall'],['somewhere else','Somewhere else']].map(o=>el('option',{value:o[0],selected:(mine()||{}).w===o[0]},o[1])));
  const clr=el('button',{class:'btn sm',type:'button',id:'stone-clear'},'Clear my reading');
  const show=()=>{ const m=mine(), old=document.querySelector('#v-detail .stoneline'), neu=stoneLine(s); if(old) old.remove(); const sub=document.querySelector('#v-detail .archline')||document.querySelector('#v-detail #d-story')||document.querySelector('#v-detail .dphotow'); if(neu&&sub) sub.after(neu);
    out.replaceChildren(); clr.hidden=!m; if(m) out.append(shareBox('stone',{place:s.name+(s.town?', '+s.town:''),id:s.id,x:m.x,w:m.w})); };
  const sync=()=>{ const t=x.value.trim(); if(t.length<3){ if(mine()){ delete U.stone[s.id]; saveNow(); show(); } return; } U.stone[s.id]={x:t,w:w.value,d:new Date().toISOString().slice(0,10)}; saveNow(); show(); };
  clr.addEventListener('click',()=>{ delete U.stone[s.id]; saveNow(); x.value=''; w.value=''; show(); });
  d.append(el('p',{class:'snote',style:'display:block',text:'The words cut on a cornerstone, a datestone or over the door, exactly as they are, capitals and all: ERECTED 1892, FOUNDED A.D. 1850. Not a modern plaque or a roadside marker.'+(s.sx?' The Atlas has: “'+s.sx+'”.':'')}),x,w,out,clr);
  x.addEventListener('input',debounce(sync,200)); w.addEventListener('change',sync); setTimeout(show,0); return d; }
/* "Legos here?" The people who look up at cornices are the best source there is for this: most photographs do not show the eaves closely
   enough (the owner, November 27, 2026). The answer is kept on the device at once, shows on the page and in the Legos filter, and can be
   sent the way a visit report is. Folded away like the problem report, so the page is no longer for those who do not care. */
function legoSection(s){ if(!U.lego) U.lego={}; const d=el('details',{class:'sec pad prob',id:'lego'},el('summary',{text:'Legos here? Say what you saw'})), out=el('div',{id:'lego-out'});
  const mine=()=>U.lego[s.id]||null, has=s.lg||s.tg, base=Object.assign({},s,{id:''});
  const note=el('input',{type:'text',id:'lego-note',placeholder:'One line more, if you like (which side, how many pegs)',maxlength:'300','aria-label':'More about the Legos',value:(mine()||{}).x||''});
  const trig=el('input',{type:'checkbox',id:'lego-t',checked:!!(mine()||{}).t});
  const pickN=(id,lab,max,v)=>{ const x=el('select',{id:id,'aria-label':lab},el('option',{value:'',text:'\u2013'}),...Array.from({length:max},(_,i)=>el('option',{value:String(i+1),text:String(i+1)}))); x.value=v||''; return x; };
  const n0=/^(\d)x(\d+)$/.exec((mine()||{}).n||'')||[], rows=pickN('lego-r','Rows of pegs on one block',6,n0[1]), pegs=pickN('lego-p','Pegs in a row',12,n0[2]);
  const clr=el('button',{class:'btn sm',type:'button',id:'lego-clear'},'Clear my answer');
  const show=()=>{ const m=mine(), sub=document.querySelector('#v-detail .sub2 .subw'); if(sub) sub.textContent=subBits(s);
    out.replaceChildren(); clr.hidden=!m; if(m) out.append(shareBox('lego',{place:s.name+(s.town?', '+s.town:''),id:s.id,k:m.k,t:m.t,n:m.n||'',text:m.x||''})); };
  const sync=()=>{ const w=d.querySelector('input[name=lego-k]:checked'); if(!w) return; U.lego[s.id]={k:w.value,t:trig.checked&&w.value!=='n'?1:0,x:note.value.trim(),d:new Date().toISOString().slice(0,10)}; if(w.value!=='n'&&rows.value&&pegs.value) U.lego[s.id].n=rows.value+'x'+pegs.value; saveNow(); HAY.delete(s.id); show(); };
  clr.addEventListener('click',()=>{ delete U.lego[s.id]; saveNow(); HAY.delete(s.id); d.querySelectorAll('input[name=lego-k]').forEach(i=>{ i.checked=false; }); trig.checked=false; note.value=''; rows.value=''; pegs.value=''; show(); });
  d.append(el('p',{class:'snote',style:'display:block',text:'"Legos" are the flat blocks studded with pegs under the eaves of some old buildings, often three rows of six. Their proper name is mutules, and the pegs are guttae. The grooved blocks in the band below them are triglyphs.'+(has?' The Atlas has this place as: '+legoWords(base)+'.':'')}),
    el('div',{class:'probwhy'},...[['p','Pegs'],['h','Holes where the pegs would be'],['n','None, and I looked closely']].map(o=>{ const i=el('input',{type:'radio',name:'lego-k',value:o[0],checked:(mine()||{}).k===o[0]}); i.addEventListener('change',sync); return el('label',null,i,' '+o[1]); }),
      el('label',null,trig,' The grooved blocks below them too (triglyphs)')),
    el('p',{class:'snote legocount',style:'display:block'},'If you counted the pegs on one block: ',rows,' rows of ',pegs,' (three rows of six is the usual)'),note,out,clr);
  trig.addEventListener('change',sync); rows.addEventListener('change',sync); pegs.addEventListener('change',sync); note.addEventListener('input',debounce(sync,200)); show(); return d; }
let probFill=null;      /* {id, why, note}: a report filled in ahead, by moving a pin from the push-and-hold menu */
function problemSection(s){ const d=el('details',{class:'sec pad prob',id:'prob'},el('summary',{text:'Report a problem with this place'})), out=el('div',{id:'prob-out'});
  const note=el('input',{type:'text',id:'prob-note',placeholder:'One line more, if you like',maxlength:'300','aria-label':'More about the problem'});
  const sync=()=>{ const w=d.querySelector('input[name=prob-why]:checked'); out.replaceChildren(); if(w) out.append(shareBox('problem',{place:s.name+(s.town?', '+s.town:''),id:s.id,reason:w.value,text:note.value.trim()})); };
  d.append(el('p',{class:'snote',style:'display:block',text:'Tell whoever keeps the map. You need not have been there.'}),
    el('div',{class:'probwhy'},...PROBLEMS.map(t=>{ const i=el('input',{type:'radio',name:'prob-why',value:t}); i.addEventListener('change',sync); return el('label',null,i,' '+t); })),note,out);
  note.addEventListener('input',debounce(sync,200));
  if(probFill&&probFill.id===s.id){ const r=[...d.querySelectorAll('input[name=prob-why]')].find(i=>i.value===probFill.why); if(r) r.checked=true; note.value=probFill.note; probFill=null; d.open=true; sync(); }
  return d; }
function visitSection(s){ if(!U.visits) U.visits={}; const list=U.visits[s.id]||[], pin=pos(s), sec=el('div',{class:'sec pad',id:'visits'},list.length||(visitOpen&&visitOpen.id===s.id)?el('h3',{text:'Visit reports'}):null);
  const dist=at=>hav(pin.lat,pin.lon,at[0],at[1])*1609.344, far=m=>KM()?Math.round(m)+' m':Math.round(m*3.28084)+' ft';
  list.forEach((r,i)=>{ if(visitOpen&&visitOpen.id===s.id&&visitOpen.i===i) return;
    sec.append(el('div',{class:'visit-item'},el('b',{text:new Date(r.t+'T12:00:00').toLocaleDateString([],{dateStyle:'medium'})+' · '+(VISIT[r.v]||r.v)}),r.at?el('small',{text:' · true spot '+far(dist(r.at))+' from the Atlas pin'}):null,
      r.x?el('p',{text:r.x}):null,r.a?el('p',{class:'snote',style:'display:block',text:'Access: '+r.a}):null,
      el('div',{class:'row'},el('button',{class:'btn sm visit-send',type:'button','aria-expanded':'false',onclick:e=>{ const it=e.target.closest('.visit-item'), old=it.querySelector('.sharebox'); if(old){ old.remove(); e.target.setAttribute('aria-expanded','false'); return; }
          const b0=BASE.find(x=>x.id===s.id)||s; it.append(shareBox('visit',{place:s.name+(s.town?', '+s.town:''),id:s.mine?'':s.id,when:r.t,found:VISIT[r.v]||r.v,text:r.x,access:r.a,spot:r.at?r.at[0]+', '+r.at[1]:(s.mine?b0.lat+', '+b0.lon:'')})); e.target.setAttribute('aria-expanded','true'); }},'Send to the public Atlas'),
        el('button',{class:'btn sm visit-edit',type:'button',onclick:()=>{ visitOpen={id:s.id,i:i}; renderDetail(s); const n=$('#visit-form'); if(n) n.scrollIntoView({block:'nearest'}); }},'Edit'),
        el('button',{class:'btn sm visit-del',type:'button',onclick:()=>{ if(!confirm('Delete this visit report?')) return; list.splice(i,1); if(!list.length) delete U.visits[s.id]; save(); renderDetail(s); }},'Delete')))); });
  if(!(visitOpen&&visitOpen.id===s.id)){ sec.append(el('div',{class:'row'},el('button',{class:'btn sm',type:'button',id:'visit-add',onclick:()=>{ visitOpen={id:s.id,i:-1}; renderDetail(s); const n=$('#visit-form'); if(n) n.scrollIntoView({block:'nearest'}); }},list.length?'+ Another visit':'+ I was here')));
    return sec; }
  const old=visitOpen.i>=0?list[visitOpen.i]:null, d0=new Date(), today=d0.getFullYear()+'-'+String(d0.getMonth()+1).padStart(2,'0')+'-'+String(d0.getDate()).padStart(2,'0');
  let verdict=old?old.v:'';
  const chips=el('div',{class:'chips'},Object.keys(VISIT).map(k=>el('button',{class:'chip visit-v',type:'button','data-v':k,'aria-pressed':String(verdict===k),onclick:e=>{ verdict=k; chips.querySelectorAll('.chip').forEach(n=>n.setAttribute('aria-pressed',String(n.getAttribute('data-v')===k))); }},VISIT[k])));
  const tx=el('textarea',{id:'visit-x',placeholder:'A laid-stone cellar about 5 m square, a well 10 m east of it, apple trees…'}); tx.value=old?old.x||'':'';
  const ta=el('input',{type:'text',id:'visit-a',placeholder:'Parked at the gate on the forest road; posted on the east side',autocomplete:'off'}); ta.value=old?old.a||'':'';
  const td=el('input',{type:'date',id:'visit-t',max:today}); td.value=old?old.t:today;
  const farN=el('small',{class:'snote',id:'visit-far',style:'display:block'}), msg=el('span',{class:'note-saved',id:'visit-msg'});
  const R=(id,val,label,dis)=>{ const n=el('input',{type:'radio',name:'visit-at',id:id,value:val,disabled:!!dis}); n.addEventListener('change',upd); return el('label',{class:'lopt',for:id},n,el('span',null,label)); };
  const spot=()=>{ const k=(sec.querySelector('input[name="visit-at"]:checked')||{}).value; if(k==='me'&&geo.ll) return [+geo.ll[0].toFixed(6),+geo.ll[1].toFixed(6)]; if(k==='map'&&map){ const c=map.getCenter(); return [+c.lat.toFixed(6),+c.lng.toFixed(6)]; } if(k==='keep'&&old&&old.at) return old.at; return null; };
  function upd(){ const at=spot(); farN.textContent=at?'That is '+far(dist(at))+' from the Atlas pin. The pin on your map moves there when you save.':''; }
  const box=el('div',{id:'visit-form'},
    el('label',{class:'field'},el('span',{text:'What did you find?'}),chips),
    el('label',{class:'field',for:'visit-x',style:'margin-top:8px'},el('span',{text:'What is really there'}),tx),
    el('label',{class:'field',for:'visit-a',style:'margin-top:8px'},el('span',{text:'Access as you found it'}),ta),
    el('div',{class:'field',style:'margin-top:8px'},el('span',{text:'The true spot'}),
      R('visit-at-pin','pin','The pin is right, or I cannot say'),
      old&&old.at?R('visit-at-keep','keep','Keep the spot from this report'):null,
      R('visit-at-me','me','Where I am standing now',!geo.ll),
      map?R('visit-at-map','map','The middle of the map (move the map until the spot is dead centre)'):null,
      geo.ll?null:el('small',{class:'snote',style:'display:block',text:'For "where I am standing", tap Me under the map first.'}),farN),
    el('label',{class:'field',for:'visit-t',style:'margin-top:8px'},el('span',{text:'Date of the visit'}),td),
    el('div',{class:'row',style:'margin-top:10px'},
      el('button',{class:'btn pri',type:'button',id:'visit-save',onclick:()=>{ if(!verdict){ msg.textContent=' Choose what you found first.'; return; }
        const at=spot(), r={t:td.value||today,v:verdict,x:tx.value.trim(),a:ta.value.trim(),at:at};
        if(!U.visits[s.id]) U.visits[s.id]=[]; if(old) U.visits[s.id][visitOpen.i]=r; else U.visits[s.id].unshift(r);
        U.visits[s.id].sort((x,y)=>x.t<y.t?1:x.t>y.t?-1:0);
        if(['','todo','scouted','asked','ok',undefined].indexOf(U.status[s.id])>=0&&verdict!=='blocked') U.status[s.id]='visited';
        if(at&&dist(at)>4) movePin(s,at[0],at[1],'by a visit report');
        visitOpen=null; saveNow(); refresh(); select(byId(s.id)||s,true); banner('Visit report saved. Tap "Send to the public Atlas" on it to share it.',false,6000); }},'Save the report'),
      el('button',{class:'btn',type:'button',onclick:()=>{ visitOpen=null; renderDetail(s); }},'Cancel'),msg));
  sec.append(box); sec.querySelector(old&&old.at?'#visit-at-keep':'#visit-at-pin').checked=true;
  /* the choice "where I am standing" opens up as soon as the phone knows where it is */
  if(!geo.ll){ const t=setInterval(()=>{ const n=document.getElementById('visit-at-me'); if(!n){ clearInterval(t); return; } if(geo.ll){ n.disabled=false; clearInterval(t); } },700); }
  return sec; }
/* the reports as they go to Claude: each with the place's name and the Atlas's own pin, so the list reads on its own */
function visitExport(){ const out=[]; Object.keys(U.visits||{}).forEach(id=>{ const s=byId(id), b=BASE.find(x=>x.id===id)||s; if(!s||!U.visits[id].length) return;
    out.push({id:id,name:s.name,town:s.town||'',cat:s.cat,pin:[b.lat,b.lon],mine:!!s.mine,reports:U.visits[id]}); }); return out; }

/* ---------- trip ---------- */
let trip={real:null,t0:'',day:''};
/* Where the Atlas's own time estimate for a trip begins: the reader's position while it is on, otherwise the start place if one
   was chosen, otherwise nowhere (the estimate is then between the stops only). The route handed to Google Maps names no start at
   all, so Google begins at the phone's position and offers Start; and nothing goes back to anywhere (the owner, November 21, 2026:
   the way home is one tap in Google Maps, and a route that began at fixed coordinates only offered a preview). */
function tripFrom(){ const a=nearFrom(); if(a) return {lat:a[0],lon:a[1],name:'where you are',live:true}; if(homePicked()){ const H=homeObj(); return {lat:H.lat,lon:H.lon,name:H.name}; } return null; }
/* sunrise and sunset for a calendar day at a place (the NOAA sunrise equation; good to a couple of minutes) */
function sunTimes(day,lat,lon){ const d=new Date(day+'T12:00:00'), J=Math.floor(d.getTime()/86400000)+2440587.5, n=Math.ceil(J-2451545.0+0.0008), js=n-lon/360, M=rad((357.5291+0.98560028*js)%360);
  const C=1.9148*Math.sin(M)+0.02*Math.sin(2*M)+0.0003*Math.sin(3*M), lam=rad((M*180/Math.PI+C+180+102.9372)%360), jt=2451545.0+js+0.0053*Math.sin(M)-0.0069*Math.sin(2*lam);
  const dec=Math.asin(Math.sin(lam)*Math.sin(rad(23.44))), cw=(Math.sin(rad(-0.833))-Math.sin(rad(lat))*Math.sin(dec))/(Math.cos(rad(lat))*Math.cos(dec)); if(cw>1||cw<-1) return null;
  const w=Math.acos(cw)*180/Math.PI/360, T=j=>new Date((j-2440587.5)*86400000); return {rise:T(jt-w),set:T(jt+w)}; }
/* the day by the clock: when you reach each stop, when you are done, and whether that is before sunset */
function tripClock(pts,st){ const d0=new Date(), pad=n=>String(n).padStart(2,'0'), today=d0.getFullYear()+'-'+pad(d0.getMonth()+1)+'-'+pad(d0.getDate());
  if(!trip.day) trip.day=today; if(!trip.t0){ const q=new Date(Math.ceil((d0.getTime()+5*60000)/900000)*900000); trip.t0=pad(q.getHours())+':'+pad(q.getMinutes()); }
  const stay=+pref('tripStop')||45, start=new Date(trip.day+'T'+trip.t0+':00'), legs=[], off=pts.length-st.length; for(let i=1;i<pts.length;i++) legs.push(trip.real&&trip.real.legs&&trip.real.legs.length===pts.length-1?trip.real.legs[i-1]:roughMin(hav(pts[i-1].lat,pts[i-1].lon,pts[i].lat,pts[i].lon)).min);
  const at=[]; let t=start.getTime(); st.forEach((s,i)=>{ const k=i-1+off; if(k>=0) t+=legs[k]*60000; at.push(new Date(t)); t+=stay*60000; });      /* off is 1 when the list begins with a starting point, 0 when it is the stops alone */
  const last=st[st.length-1], lp=pos(last), sun=sunTimes(trip.day,lp.lat,lp.lon); let late=-1; if(sun) at.forEach((a,i)=>{ if(late<0&&a.getTime()+stay*60000>sun.set.getTime()) late=i; });
  return {at:at,end:new Date(t),sun:sun,late:late,stay:stay,real:!!(trip.real&&trip.real.legs)}; }
const hm=d=>d.toLocaleTimeString([],{hour12:H12(),hour:'numeric',minute:'2-digit'});
function tripStops(){ return U.trip.map(byId).filter(Boolean); }
function legMiles(pts){ let m=0; for(let i=1;i<pts.length;i++) m+=hav(pts[i-1].lat,pts[i-1].lon,pts[i].lat,pts[i].lon); return m; }
function bestOrder(){
  const H=tripFrom(), st=tripStops(); if(st.length<3){ return; }
  const P=st.map(dest), n=P.length, used=new Array(n).fill(false); let cur=H||P[0], ord=[];      /* with no starting point the first stop stays first */
  for(let k=0;k<n;k++){ let b=-1,bd=1e9; for(let i=0;i<n;i++){ if(used[i]) continue; const d=hav(cur.lat,cur.lon,P[i].lat,P[i].lon); if(d<bd){bd=d;b=i;} } used[b]=true; ord.push(b); cur=P[b]; }
  const len=o=>legMiles((H?[H]:[]).concat(o.map(i=>P[i])));
  let improved=true, guard=0;
  while(improved&&guard++<60){ improved=false;
    for(let i=0;i<n-1;i++) for(let j=i+1;j<n;j++){ const o2=ord.slice(0,i).concat(ord.slice(i,j+1).reverse(),ord.slice(j+1)); if(len(o2)+1e-6<len(ord)){ ord=o2; improved=true; } } }
  U.trip=ord.map(i=>st[i].id); save(); trip.real=null;
}
function gmapsLinks(){
  const P=tripStops().map(dest), out=[], f=p=>p.lat.toFixed(5)+','+p.lon.toFixed(5);
  for(let i=0;i<P.length;i+=10){ const seg=P.slice(i,i+10), way=seg.slice(0,-1).map(f).join('|');      /* ten stops a link: nine on the way and the last as the destination */
    out.push('https://www.google.com/maps/dir/?api=1&destination='+f(seg[seg.length-1])+(way?'&waypoints='+encodeURIComponent(way):'')+'&travelmode=driving'); }
  return out;
}
function renderTrip(){
  const v=$('#v-trip'); v.textContent=''; const st=tripStops(), H=tripFrom();
  const box=el('div',{class:'pad',style:'padding-block:12px'}); v.append(box);
  box.append(el('h2',{style:'font-size:22px',text:'Trip builder'}),el('p',{style:'color:var(--mute);margin:4px 0 10px',text:'Add places from their pages, put them in order, then hand the route to Google Maps for live traffic and turn-by-turn.'}));
  if(!st.length){ box.append(el('p',{class:'empty',text:'No stops yet. Open a place and choose "Add to trip".'})); return; }
  const ul=el('ol',{class:'stops'}), pts0=(H?[H]:[]).concat(st.map(dest)), ck=tripClock(pts0,st);
  st.forEach((s,i)=>{ const mv=d=>()=>{ const j=i+d; if(j<0||j>=U.trip.length) return; const a=U.trip; const t=a[i]; a[i]=a[j]; a[j]=t; trip.real=null; save(); renderTrip(); };
    ul.append(el('li',null,el('span',null,el('button',{type:'button',style:'background:none;border:0;padding:0;font-weight:600;text-align:left;color:var(--ink)',onclick:()=>select(s,true)},s.name),el('small',{text:[s.town,EFF[s.eff],ACC[s.acc]].filter(Boolean).join(' · ')}),el('small',{class:'stop-at'+(ck.late>=0&&i>=ck.late?' late':''),text:'there about '+hm(ck.at[i])})),
      el('span',{class:'mv'},el('button',{class:'btn sm',type:'button','aria-label':'Move up',disabled:i===0,onclick:mv(-1)},'↑'),el('button',{class:'btn sm',type:'button','aria-label':'Move down',disabled:i===st.length-1,onclick:mv(1)},'↓'),el('button',{class:'btn sm',type:'button','aria-label':'Remove',onclick:()=>{U.trip.splice(i,1);trip.real=null;save();refresh();}},'✕')))); });
  box.append(ul);
  const pts=pts0, r=roughMin(legMiles(pts)), frm=H?' from '+H.name:' between the stops';
  const sum=el('p',{id:'trip-sum',style:'margin:10px 0'});
  if(trip.real) sum.append(el('b',{class:'mono',text:fmtMin(trip.real.min)}),' driving'+frm+', '+miTxt(trip.real.mi)+' by road, before stops and traffic.');
  else if(pts.length<2) sum.append('One stop and no starting point yet: turn on Me, or add a second stop, for a drive time.');
  else sum.append(el('b',{class:'mono',text:'~'+fmtMin(r.min)}),' driving'+frm+', about '+miTxt(Math.round(r.mi))+'. Rough estimate from straight-line distance.');
  box.append(sum);
  /* the clock */
  const dayI=el('input',{type:'date',id:'trip-day','aria-label':'Day of the trip',onchange:e=>{ if(e.target.value){ trip.day=e.target.value; renderTrip(); } }}), t0I=el('input',{type:'time',id:'trip-t0','aria-label':'Leaving at',onchange:e=>{ if(e.target.value){ trip.t0=e.target.value; renderTrip(); } }});
  dayI.value=trip.day; t0I.value=trip.t0;
  const stS=el('select',{id:'trip-stop','aria-label':'Time at each stop',onchange:e=>{ setPref('tripStop',+e.target.value); renderTrip(); }},[20,30,45,60,90,120].map(m=>el('option',{value:String(m),text:fmtMin(m)+' at each stop'}))); stS.value=String(ck.stay);
  const clk=el('div',{id:'trip-clock'},el('div',{class:'row'},el('label',{class:'field'},el('span',{text:'Day'}),dayI),el('label',{class:'field'},el('span',{text:'Leave at'}),t0I)),el('div',{class:'row',style:'margin-top:6px'},stS),
    el('p',{style:'margin:8px 0 0'},'Done about ',el('b',{class:'mono',text:hm(ck.end)}),ck.sun?'. Sunset at the last stop is '+hm(ck.sun.set)+'.':'.',ck.real?'':' Times use rough drive estimates until you tap "Get real drive time".'));
  if(ck.late>=0) clk.append(el('p',{class:'pn trip-warn',text:(ck.at[ck.late].getTime()>ck.sun.set.getTime()?'You would reach '+st[ck.late].name+' after sunset.':'Sunset comes while you are at '+st[ck.late].name+'.')+' Leave earlier, shorten the stops or drop a stop.'}));
  box.append(clk);
  const real=el('button',{class:'btn',type:'button',disabled:pts.length<2,onclick:async()=>{ real.disabled=true; real.textContent='Checking…';
    try{ const c=pts.map(p=>p.lon.toFixed(5)+','+p.lat.toFixed(5)).join(';'); const j=await (await fetch('https://router.project-osrm.org/route/v1/driving/'+c+'?overview=false')).json(); if(j.code!=='Ok') throw 0;
      trip.real={min:Math.round(j.routes[0].duration/60),mi:Math.round(j.routes[0].distance/1609.34),legs:(j.routes[0].legs||[]).map(l=>l.duration/60)}; renderTrip(); }
    catch(e){ real.disabled=false; real.textContent='Routing service unreachable. Use Google Maps'; } }},'Get real drive time');
  box.append(el('div',{class:'row',style:'margin-top:10px'},el('button',{class:'btn',type:'button',disabled:st.length<3,onclick:()=>{bestOrder();renderTrip();}},'Shortest order'),real));
  const links=gmapsLinks(); const lr=el('div',{class:'row',style:'margin-top:10px'});
  links.forEach((u,i)=>lr.append(ext(u,links.length>1?'Google Maps, part '+(i+1):'Open route in Google Maps','btn pri'))); box.append(lr);
  if(links.length>1) box.append(el('p',{style:'color:var(--mute);font-size:12.5px',text:'Google Maps takes ten stops per route, so long trips are split.'}));
  const cp=el('button',{class:'btn sm',type:'button'},'Copy stop list'); cp.addEventListener('click',()=>copy(st.map((s,i)=>(i+1)+'. '+s.name+' ('+s.town+') '+ll(dest(s))).join('\n'),cp));
  box.append(el('div',{class:'row',style:'margin-top:10px'},cp,el('button',{class:'btn sm',type:'button',onclick:()=>{U.trip=[];trip.real=null;save();refresh();}},'Clear trip')));
  if(map&&!schematic) box.append(el('h3',{class:'lbl',style:'display:block;margin-top:16px',text:'Take the whole trip offline'}),offlineBox('trip:'+U.trip.join(','),st.map(pos),'Trip: '+st.map(x=>x.name).join(', ')));
  if(st.some(s=>s.acc!=='public')) box.append(el('p',{class:'pn',style:'margin-top:12px',text:'Heads up: '+st.filter(s=>s.acc!=='public').map(s=>s.name+' ('+ACC[s.acc].toLowerCase()+')').join('; ')+'.'}));
}

/* ---------- guide ---------- */
/* Backups, where the app gets its places, and offline storage: shown at the end of Settings. */
/* ---- things to try (the owner, December 5, 2026) ----
   After a new build, a short list in Settings of what changed and what to tap. Each has "Works" and "Does not work"; the marks are kept on
   the device (U.tried) and travel in the debug report, so a test on the phone leaves a record. The maintainer adds a line here with each
   change the owner should try, and takes it out once a report shows it marked (MAINTAINING.md). app:1 is a thing only the Android app has. */
const TRY=[
  {id:'far-flight',since:'0.1.361',what:'A tap in the list from far out no longer freezes the app',how:'Zoom out until you see a whole region (the 20-mile view or wider). Open the list and tap a place a long way off, such as the New York State Capitol. The map should fly there and settle, with the place\u2019s page open. On the way the pins may look up to twice their size, and no larger. Do it two or three times from different distances.'},
  {id:'try-tidy',since:'0.1.358',what:'This list tidies itself',how:'Mark something here "Works": it leaves the list for "Worked" at the foot of it, one line each, with Undo. What you have not tried, or what does not work, stays in sight. "Save debug report" is at the foot of the list too, so you need not go looking for it. The things you had already marked as working are gone from the list for good.'},
  {id:'list-icons',since:'0.1.354',what:'The list shows each place\u2019s icon',how:'Open the list of places: in front of each name is the icon of its kind, the same one its pin has on the map, solid for a place still standing, half filled for ruins, in outline when nothing is left. It was a star, a circle or a ring. The badges at the top of a place page and the list "Close by" have it too. Your own places stay diamonds.'},
  {id:'photo-of',since:'0.1.362',what:'A photo from one of your own pins: say which place it shows',how:'Open a pin of your own that stands near a place the Atlas has (a photo spot from a walk will do) and send a photo from it: "Send a photo" on its page, or "Send to the Atlas" on a walk photo\u2019s card. The box now asks which place the photo shows: the places within about 500 feet, nearest first, and "A place that is not on the Atlas yet". The nearest is already chosen when it is very near. Check that it offers the right buildings, pick one and send.'},
  {id:'star-pins',since:'0.1.354',what:'The best places stand out from far off',how:'Zoom out until the scale bar reads 50 mi: the pins are dots, but a place with four or five stars is still drawn as the icon of its kind, a five larger. Zoom out once more, to the numbered bubbles: a five keeps its icon on the edge of a bubble (Bannerman\u2019s Castle, on the Hudson above New York), and a tap on it opens it. Every other place is still there, as a dot or in a bubble. Settings, "Pins and bubbles: sizes and distances", has how large they are drawn, and whether places with four stars leave the bubbles too.'},
  {id:'bug-report',since:'0.1.355',what:'Report a bug',how:'Settings (More under the map, then the gear), "Report a bug": type a sentence about something that went wrong. A line under the box shows what goes with it: the version, the device, the screen and the settings you changed, and never where you are. "Send it" opens the form with it filled in; nothing is sent until you press Submit there.'},
  {id:'random-place',since:'0.1.372',what:'Random: a place you did not choose',how:'Tap Random in the bar under the map, beside Me. A place opens and the map goes to it; tap again for another, as often as you like. Places with more stars come up more often, and every rating still comes up. Choose a kind or a region in Filters first, and Random draws only from those. How far it leans is in Settings, under Map: \u201cRandom leans toward more stars\u201d.'},
  {id:'search-top',since:'0.1.377',what:'Searching: the matches show while you type',how:'On the phone, tap the search box above the list and type a few letters of a place you know. The list takes the whole screen while the keyboard is up, and the best matches sit right under the box, names with your words first. Tap one to open it. Done, or the phone\u2019s back button, puts the keyboard away and brings the map back with the matches kept. The search key on the keyboard does the same; it looks the words up as an address only when no place matches.'},
  {id:'star-tap',since:'0.1.369',what:'The bigger pins are easier to tap, and stay bigger one view closer',how:'Zoom out until the scale bar reads 50 mi and tap a larger pin a little off its middle, or on its edge beside a dot: it should open, not the dot. Then zoom in one step (20 or 30 mi on the scale bar): places with four or five stars should still be drawn larger than the icons round them. Both can be changed in Settings, under Map, in \u201cPins and bubbles: sizes and distances\u201d.'},
  {id:'kinds-seven',since:'0.1.364',what:'Seven more kinds with icons of their own',how:'Farms and ranches (a barn and silo), covered bridges (a roofed bridge), mills (a water wheel), mines and quarries (a pick and hammer), breweries and distilleries (a barrel), fire stations (a hydrant) and synagogues (a six-pointed star). Look at Lancaster County, Pennsylvania or Parke County, Indiana for covered bridges, and at any mill town. In Filters, "Houses & bridges", "Industry", "Civic" and "Churches" each open a row that narrows to them. Tell me which icons you would redraw.'},
  {id:'photo-place',since:'0.1.274',what:'Make a place from a photo',how:'More, then "Make a place from a photo". Tap a photo taken outdoors: the pin should land where it was taken. Try one with no location too.',app:1},
  {id:'kept-photos',since:'0.1.282',what:'A kept pin keeps its photos',how:'Record a short walk with a photo, name the photo\u2019s pin, then delete the walk. The pin should still show its photo.',app:1},
  {id:'pins-by-tip',since:'0.1.298',what:'Photo pins beside a place you sent in',how:'Stand near a place the Atlas has from your own tip, record a short walk, take a photo and stop. The photo\'s pin should be on the map, and the photo\'s card should say "Its pin", not "Make a pin here".',app:1},
  {id:'photo-marks',since:'0.1.309',what:'Mark one photo as a sign or an odd find',how:'On a place the Atlas has, tap "Add your photo" and pick two or three. Under each one is "Sign" and "Odd". Tap Sign under a plaque, a cornerstone or a house number (I read it; it is shown only if it is a good picture). Tap Odd under an odd find at that place. Then send. Also: a walk photo sent from its card should now arrive full size; the first one came through small.'},
  {id:'test-builds',since:'0.1.313',what:'Test builds: the switch, the TEST tag, and not being pulled off a test',how:'Settings, near the bottom, "Where the app gets its places": switch "Offer test builds too" on. Nothing happens until I put a test out for you. Then a box should say "A TEST build is out" and what it tries; install it. The app should now wear a small TEST tag in the top corner, and it should NOT ask you to update to a normal app while the test is still open. Send a debug report from the test build.',app:1},
  {id:'odd-inside',since:'0.1.307',what:'An odd find goes inside the place beside it',how:'Make a pin next to a place the Atlas has and mark it "Odd find". Tap "Send a photo": the box offers to put it inside that place, already ticked. Once I have looked at it, the photo is in that place\u2019s gallery, marked Odd find, with a small dot on the map when you zoom right in; tap the dot to open it. Your pin then says "Its photo is on the public Atlas, inside: \u2026".'},
  {id:'odd-keeps-pin',since:'0.1.305',what:'An odd find keeps its pin beside a landmark',how:'Mark a pin "Odd find" next to a place the Atlas has, and send it. Its pin should stay on the map, and its page should say "Sent \u2026 waiting to be researched", not "On the public Atlas". An ordinary pin sent from the same spot still steps aside for the place.'}];
const tryList=()=>TRY.filter(t=>NATIVE||!t.app), tryLeft=()=>tryList().filter(t=>!(U.tried||{})[t.id]);
/* Saving the debug report: from its own section of Settings, and from the foot of "Things to try", where the marks are made (the owner,
   December 26, 2026: "the way you get to the debug stuff is a little obnoxious"). */
function saveDebug(btn){ btn.disabled=true; dbgSave(); const d=new Date(), z=n=>String(n).padStart(2,'0');
  return debugReport().then(t=>sendFile('atlas-debug-'+d.getFullYear()+z(d.getMonth()+1)+z(d.getDate())+'-'+z(d.getHours())+z(d.getMinutes())+'.json',t,'application/json',btn)).catch(()=>banner('The report could not be made.',true,6000)).then(()=>{ btn.disabled=false; }); }
/* "Things to try". What is not tried yet comes first, then what does not work, each with what to tap. A thing marked "Works" leaves
   the list for a fold at the foot of the box, shut, one line each with a way back (the owner, December 26, 2026: "once stuff is
   marked as working, it should archive, because this list is just so long now"). The marks travel in the debug report, so the
   button that saves it is here too. */
function tryBox(){ const d=el('details',{class:'pad',id:'try-sec'}), sum=el('summary'), body=el('div',{class:'gb'}); d.append(sum,body); let doneOpen=false;
  const draw=()=>{ const T=U.tried||{}, all=tryList(), left=all.filter(t=>!T[t.id]), bad=all.filter(t=>T[t.id]&&T[t.id].r==='bad'), done=all.filter(t=>T[t.id]&&T[t.id].r!=='bad');
    sum.textContent='Things to try ('+left.length+' not tried'+(bad.length?', '+bad.length+' not working':'')+')'; body.textContent='';
    body.append(el('p',{text:left.length||bad.length?'New since your last builds. Try each on this device and mark it; the marks go into the debug report, so nothing has to be written down.':'Everything here has been tried and works. New things show up here after an update.'}));
    const set=(t,r)=>{ const m=(U.tried||{})[t.id]; if(!U.tried) U.tried={}; if(r) U.tried[t.id]={r:r,x:(m&&m.x)||'',t:new Date().toISOString()}; else delete U.tried[t.id]; dlog('try',t.id+': '+(r==='ok'?'works':r==='bad'?'does not work':'mark taken back')); save(); draw(); };
    left.concat(bad).forEach(t=>{ const m=T[t.id], row=el('div',{class:'tryrow','data-id':t.id,'data-mark':m?m.r:''});
      row.append(el('b',{text:t.what}),el('small',{class:'trysince',text:' · build '+t.since}),el('p',{class:'tryhow',text:t.how}));
      if(!m) row.append(el('div',{class:'row'},el('button',{class:'btn sm try-ok',type:'button',onclick:()=>set(t,'ok')},'Works'),el('button',{class:'btn sm try-bad',type:'button',onclick:()=>set(t,'bad')},'Does not work')));
      else { row.append(el('div',{class:'row'},el('span',{class:'trymark '+m.r,text:'✗ Does not work'}),el('button',{class:'btn sm try-ok',type:'button',onclick:()=>set(t,'ok')},'Works now'),el('button',{class:'btn sm try-undo',type:'button',onclick:()=>set(t,'')},'Undo')));
        const n=el('input',{type:'text',class:'try-note',placeholder:'What happened?',maxLength:200,autocomplete:'off','aria-label':'What happened'}); n.value=m.x||'';
        ['change','blur'].forEach(ev=>n.addEventListener(ev,()=>{ const v=n.value.trim(); if(U.tried[t.id]&&U.tried[t.id].x!==v){ U.tried[t.id].x=v; dlog('try',t.id+': "'+v+'"'); save(); } })); row.append(n); }
      body.append(row); });
    /* the debug report, one tap from where the marks are made; the same word of warning as in its own section */
    { const sv=el('button',{class:'btn sm',id:'try-dbg',type:'button'},'Save debug report'); sv.addEventListener('click',()=>saveDebug(sv));
      body.append(el('div',{class:'trydbg'},el('div',{class:'row'},sv),el('p',{text:'One file with these marks, the app’s diary, your settings and your last three walks. It holds where you walked: hand it only to somebody you would tell that.'}))); }
    if(done.length){ const f=el('details',{id:'try-done',class:'trydone',open:doneOpen},el('summary',{text:'Worked ('+done.length+')'})); f.addEventListener('toggle',()=>{ doneOpen=f.open; });
      done.forEach(t=>f.append(el('div',{class:'tryrow done','data-id':t.id,'data-mark':'ok'},el('span',{class:'trymark ok',text:'✓ Works'}),el('b',{text:t.what}),el('button',{class:'btn sm try-undo',type:'button',onclick:()=>set(t,'')},'Undo'))));
      body.append(f); } };
  draw(); d.open=tryLeft().length>0; return d; }
/* Everything this device has sent, in one folded list (Settings): each pin with where it stands, each place photos were sent for with
   what came of them. A row opens the pin or the place. Not there at all for somebody who has sent nothing. */
function sentBox(){ const P=Object.keys(U.sent||{}).map(id=>(U.custom||[]).find(x=>x.id===id)).filter(Boolean), F=Object.keys(U.sentPh||{}).filter(id=>(U.sentPh[id]||{}).n>0);
  if(!P.length&&!F.length) return null;
  const nph=F.reduce((a,id)=>a+U.sentPh[id].n,0), body=el('div',{class:'gb'});
  const d=el('details',{class:'pad',id:'sent-sec'},el('summary',{text:'What I\u2019ve sent ('+[P.length?P.length+' place'+(P.length===1?'':'s'):'',nph?phCount(nph):''].filter(Boolean).join(', ')+')'}),body);
  const ids=P.map(m=>m.id).concat(F.filter(id=>!P.some(m=>m.id===id)));      /* one row for a pin and its photos */
  ids.forEach(id=>{ const m=P.find(x=>x.id===id), x=m||BASE.find(q=>q.id===id)||(U.custom||[]).find(q=>q.id===id), t=phTally([id]);
    const pub=x&&x.mine?nearPub(x,!!(U.sent||{})[id],pinMade(id)):null, to=x?(byId(x.id)||pub||(x.mine?null:x)):null, name=cut(x?x.name:'A pin since deleted',40);
    const r=el('div',{class:'sentrow'},to?el('button',{class:'btn sm',type:'button',onclick:()=>{ closeSheet(); select(to,null); }},name):el('b',{text:name}));
    if(m) r.append(el('span',{class:'sstat '+(pub?'on':'wait'),text:pub?'On the public Atlas: '+pub.name:'Sent '+sentDay(U.sent[id])+' \u00b7 waiting to be researched'}));
    if(t) r.append(el('span',{class:'sstat',text:phSaid(t,true)}));
    body.append(r); });
  return d; }
function dataSections(v){
  const sec=(title,open,kids)=>{ const b=el('div',{class:'gb'}); kids.forEach(k=>k&&b.append(k)); return el('details',{class:'pad',open:open},el('summary',{text:title}),b); };
  const P=t=>el('p',{text:t});
  if(tryList().length) v.append(tryBox());
  { const sb=sentBox(); if(sb) v.append(sb); }
  /* "Report a bug": what went wrong, in the reader's words, sent the way a report about a place is (bugAbout() above says what goes with it) */
  { const x=el('textarea',{id:'bug-x',rows:'3',maxlength:'600',placeholder:'What did you do, and what happened?','aria-label':'What went wrong'}), about=el('p',{class:'mono',id:'bug-about',style:'font-size:12px'}), out=el('div',{id:'bug-out'});
    const sync=()=>{ const t=x.value.trim(); out.replaceChildren(); about.textContent=bugAbout(); if(t.length>=12) out.append(shareBox('bug',{text:t,about:bugAbout()})); };
    x.addEventListener('input',debounce(sync,200));
    const bsec=sec('Report a bug',false,[P('Something in the app not working, or looking wrong? Say what you did and what happened, and send it to whoever keeps the Atlas. For a place that is wrong, use "Report a problem with this place" on its page.'),x,
      P('Sent with it, so the fault can be found: the version of the app and of its places, the kind of device and browser, the size of the screen, and the settings you have changed. Never where you are, where you start, your own places or your walks.'),about,out]);
    bsec.id='bug-sec'; bsec.addEventListener('toggle',sync); sync(); v.append(bsec); }
  /* the debug report: with the other things about the app itself (it was in the Guide tab until December 5, 2026; the owner: "the debug thing
     should be in settings ... rather than guide") */
  { const cnt=el('p',{class:'mono',style:'font-size:12px'}), say=()=>{ cnt.textContent='The diary holds '+dbg.length.toLocaleString()+' line'+(dbg.length===1?'':'s')+(dbg.length?', the oldest from '+new Date(dbg[0][0]*1000).toLocaleString([],{month:'short',day:'numeric',hour:'numeric',minute:'2-digit'}):'')+'. It keeps the last 1,500.'; };
    const sv=el('button',{class:'btn sm',id:'dbg-save',type:'button'},'Save debug report'), cl=el('button',{class:'btn sm',id:'dbg-clear',type:'button'},'Empty the diary');
    sv.addEventListener('click',()=>saveDebug(sv));
    cl.addEventListener('click',()=>{ dbg=[]; dbgSave(); say(); });
    const dsec=sec('Debug report',false,[P('When something goes wrong, or looks wrong, this helps find out why. The app keeps a short diary of what it did and the reasons: which pictures made which pins and how far apart they were, what was opened, any fault. Nothing is sent by itself. "Save debug report" makes one file with the diary, your settings and your last three walks: the track, and where and when each picture was taken, but no pictures. An older walk comes too when it is the one showing on the map.'),
      P('It holds where you walked. Hand it only to somebody you would tell that.'),cnt,el('div',{class:'row'},sv,cl)]);
    dsec.addEventListener('toggle',say); say(); v.append(dsec); }
  /* signing what is sent: one switch, and the key's public half once it is on */
  { const box=el('div',{id:'sign-box'}), draw=()=>{ box.textContent=''; if(!pref('sign')) return;
      sigInit().then(S=>{ if(!pref('sign')) return; box.textContent=''; const cp=el('button',{class:'btn sm',id:'sign-copy',type:'button'},'Copy this device\u2019s public key'); cp.addEventListener('click',()=>copy(S.pub,cp));
          box.append(el('p',null,'This device\u2019s key: ',el('b',{id:'sign-key',class:'mono',text:S.id})),el('div',{class:'row'},cp),
            P('Give the public key, once, to whoever keeps the Atlas, so they know which reports are yours. The private half never leaves this device and is in no backup; removing the app or clearing its data makes a new key.')); },
        ()=>{ box.textContent=''; box.append(P('This device could not make a key, so nothing will be signed.')); }); };
    v.append(sec('Signing what you send',false,[P('Off unless you switch it on. With it on, what you send to the public Atlas from this device ends with one line of letters, a signature, so the Atlas can tell your reports from a stranger\u2019s. The signature is public and comes from the same key each time, so your reports can be seen to come from one device.'),
      el('label',{class:'lopt',for:'set-sign'},el('input',{type:'checkbox',id:'set-sign',checked:!!pref('sign'),onchange:e=>{ setPref('sign',e.target.checked); draw(); }}),el('span',null,'Sign what I send')),box,
      (()=>{ const n=el('input',{type:'text',id:'set-credit',maxLength:60,autocomplete:'off',placeholder:'A name or handle'}); n.value=pref('creditName')||''; n.addEventListener('change',()=>setPref('creditName',n.value.trim()));
        return el('label',{class:'field setrow',for:'set-credit'},el('span',{text:'Name to credit (optional)'}),n,el('small',{class:'snote',text:'Filled into the form\u2019s "Name to credit?" each time you send, signed or not. It is public once sent.'})); })()])); draw(); }
  /* your data */
  const out=el('textarea',{id:'bk-out',readOnly:true,style:'min-height:90px;font-family:var(--fm);font-size:11.5px'});
  const dump=()=>JSON.stringify(U);
  const b1=el('button',{class:'btn sm',type:'button'},'Copy backup'); b1.addEventListener('click',()=>{ out.value=dump(); copy(out.value,b1); });
  const b2=el('button',{class:'btn sm',type:'button',onclick:()=>{ out.value=dump(); try{ const a=el('a',{href:URL.createObjectURL(new Blob([out.value],{type:'application/json'})),download:'lost-hidden-atlas-backup.json'}); document.body.append(a); a.click(); a.remove(); }catch(e){} }},'Save backup file');
  const b3=el('button',{class:'btn sm',type:'button'},'Copy my additions for Claude'); b3.addEventListener('click',()=>{ const t=JSON.stringify({added:U.custom,movedPins:U.moved,notes:U.notes,progress:U.status,visits:visitExport(),spots:spotExport(),legos:legoExport(),stones:stoneExport()},null,1); out.value=t; copy(t,b3); });
  const inp=el('textarea',{id:'bk-in',placeholder:'Paste a backup here',style:'min-height:60px;font-family:var(--fm);font-size:11.5px'});
  const msg=el('span',{class:'note-saved'});
  const load=txt=>{ try{ const j=JSON.parse(txt); if(!j||typeof j!=='object'||!('status' in j)) throw 0; U=Object.assign(U0(),j); U.ui=Object.assign(U0().ui,j.ui||{}); if(!LD[U.ui.base]) U.ui.base='streets'; if(!U.me) U.me={}; sortMove(); aliasMigrate(); save(); applyTheme(); drawScale(); pushPrefs(); buildHome(); drawHome(); refresh(); msg.textContent='Restored.'; }catch(e){ msg.textContent='That does not look like an Atlas backup.'; } };
  const file=el('input',{type:'file',id:'bk-file',accept:'.json,application/json',onchange:e=>{ const f=e.target.files[0]; if(!f) return; const r=new FileReader(); r.onload=()=>load(String(r.result)); r.readAsText(f); }});
  const bkf=NATIVE?(()=>{ const m2=el('span',{class:'note-saved'}), b=el('button',{class:'btn sm',type:'button'},'Save a backup file now'); b.addEventListener('click',()=>{ m2.textContent=' Saving…'; backupFile().then(r=>{ m2.textContent=' Saved to '+r.where+'.'; },e=>{ m2.textContent=' '+((e&&e.message)||'Could not save.'); }); });
    return el('div',null,P('The app also saves a backup file by itself each time a field log ends: Download / Lost Hidden Atlas / atlas-backup.json on the phone. It stays there if the app is removed. To bring it back, use "Restore" below and pick that file.'),el('div',{class:'row'},b,m2)); })():null;
  v.append(sec('Your data and backups',false,[bkf,
    P('Your progress, notes, moved pins, added places and trip are saved in this browser on this device only. They do not sync. Back them up before you clear browser data, and restore on another device.'),
    el('div',{class:'row'},b1,LOCAL?b2:null,b3),out,
    el('label',{class:'field',for:'bk-in',style:'margin-top:10px'},el('span',{text:'Restore'}),inp),
    el('div',{class:'row',style:'margin-top:6px'},el('button',{class:'btn sm',type:'button',onclick:()=>load(inp.value)},'Restore from pasted text'),file,msg),
    P('To grow the master list, use "Copy my additions for Claude" and paste it into a chat. Claude can fold them into the Atlas with drive times and old-map overlays. It carries your visit reports too: what you found at each place and where it really is.')]));
  if(AT){ const info=el('p'), res=el('span',{class:'note-saved'}), addr=el('input',{type:'url',id:'at-base','aria-label':'Atlas address',autocomplete:'off'}); addr.value=AT.base;
    const show=()=>{ info.textContent='Place data: build '+AT.dataV+(AT.fromCache?', downloaded from the address below.':', as built into the app.')+(AT.pending?' Build '+AT.pending+' is downloaded and loads the next time the app starts.':''); };
    const run=()=>{ res.textContent=' Checking…'; return AT.check().then(r=>{ show(); res.textContent=r.state==='same'?' You have the latest.':' New data downloaded'+(r.places?' ('+r.places+' places)':'')+'.'; if(r.state!=='same') res.append(' ',el('button',{class:'btn sm',type:'button',onclick:()=>location.reload()},'Load it now')); },
      e=>{ res.textContent=' '+(navigator.onLine===false?'No signal.':'Could not read that address: '+((e&&e.message)||'no answer')+'.'); }); };
    show();
    v.append(sec('Where the app gets its places',false,[
      P('The app works with no signal using the places built into it. When it has a connection it looks for newer places, lines and leads at the address below and keeps them on the phone.'),
      info,el('div',{class:'row'},el('button',{class:'btn sm',type:'button',onclick:run},'Check for new places'),res),
      el('label',{class:'field',for:'at-base',style:'margin-top:10px'},el('span',{text:'Atlas address'}),addr),
      el('div',{class:'row',style:'margin-top:6px'},
        el('button',{class:'btn sm',type:'button',onclick:()=>{ if(!AT.setBase(addr.value)){ res.textContent=' That is not a web address.'; return; } addr.value=AT.base; run(); }},'Use this address'),
        el('button',{class:'btn sm',type:'button',onclick:()=>{ AT.setBase(AT.def); addr.value=AT.base; run(); }},'Back to the original')),
      NATIVE?(()=>{ const line=el('p',{class:'mono',style:'font-size:12px',text:'App status: reading…'}), cb=el('button',{class:'btn sm',type:'button'},'Copy app status'); let last='';
        AT.call('status').then(st=>{ last=JSON.stringify(Object.assign({data:AT.dataV,base:AT.base},st)); line.textContent='App '+(st.version||'?')+' · Android API '+st.android+' · '+st.phone+' · location '+(st.fine?'allowed':'NOT allowed')+(st.background?' (all the time)':'')+' · battery '+(st.battery?'unrestricted':'restricted')+' · photos '+(st.media||'?')+' · GPS '+(st.gps?'on':'OFF')+(st.recording?' · recording: '+st.fixes+' fixes, '+st.kept+' kept, last '+st.lastFixAgo+' s ago at '+Math.round(st.lastAccuracy)+' m':'')+(st.error?' · last error: '+st.error:''); },()=>{ line.textContent='App status could not be read.'; });
        cb.addEventListener('click',()=>copy(last||line.textContent,cb)); const nw=el('p',{id:'appnew-set',style:'font-size:12.5px'}); appNewSet(nw); if(Date.now()-APPNEW.at>APPREL.again) APPNEW.look();
        /* test builds: off unless the reader asks; turning it either way asks GitHub again at once */
        const beta=el('label',{class:'lopt',for:'set-beta'},el('input',{type:'checkbox',id:'set-beta',checked:!!pref('beta'),onchange:e=>{ setPref('beta',e.target.checked); APPNEW.look(); }}),el('span',null,'Offer test builds too',el('small',null,'Off: only finished releases. On: also a build that tries one unfinished change, when one is put out for testers. The box always says TEST, and a test build wears a TEST tag.')));
        return el('div',null,line,nw,beta,el('div',{class:'row'},cb)); })():null,
      P('Change the address only if the Atlas moves to a new home. The new site must be a copy of this one and must allow other sites to read it (the Access-Control-Allow-Origin header).')])); }
  /* where the places, the pictures of the ground and the lines come from: the credits their licences ask for, and the counts. It was "About this
     data" at the foot of the Guide tab until December 5, 2026, and listed every research batch by name: 7,550 words. */
  v.append(sec('Sources and credits',false,[
    P(BASE.length+' places, built '+D.built+'. '+BASE.filter(s=>s.tm).length+' have an old USGS map overlay. Pins: '+BASE.filter(s=>s.prec==='exact').length+' exact, '+BASE.filter(s=>s.prec==='site').length+' on site, '+BASE.filter(s=>s.prec==='area').length+' approximate.'),
    P('Drive times are by road with no traffic, so add a little. A place more than about 450 miles from your start, or with no road to it, shows a rough estimate marked ~.'),
    P(BASE.filter(s=>s.new).length.toLocaleString()+' of the places were added in '+BATCHES.length.toLocaleString()+' research batches. Their pins come from the source named in each pin note and many were not checked on imagery, so read the pin note before you drive.'),
    P('Histories come from the Lost & Hidden catalogue and its linked sources. "Lead" entries were not re-checked against a source. Hours, access rules and demolition schedules change, so confirm before you drive.'),
    P('Imagery: New York State ITS Geospatial Services (orthoimagery and LiDAR), MassGIS and the Vermont Center for Geographic Information (their own spring flights and LiDAR), RIGIS and the University of Rhode Island Environmental Data Center (Rhode Island March 2026 aerials and 2022 LiDAR), the New Jersey Office of GIS (2020 aerials), CT ECO at the University of Connecticut (spring 2023 aerials and LiDAR), NH GRANIT at the University of New Hampshire (2021 and 2022 aerials, LiDAR), the Pennsylvania Emergency Management Agency through PASDA at Penn State (2021 to 2023 aerials), the Maine GeoLibrary (aerials and LiDAR), the Kansas NG911 program through the Kansas Geological Survey (2024 aerials), USGS (topographic maps, The National Map, and the 3DEP ground model: it is the LiDAR layer in every state without its own, and the stone walls and LiDAR finds in Massachusetts were read from it), Esri and its data partners (streets and satellite). Rail and canal lines: OpenStreetMap contributors and OpenHistoricalMap (old lines), U.S. DOT North American Rail Network (lines in use); volunteer-mapped, so a missing line does not mean no line. Historic pockets: marker titles and positions from HMdb.org, the Historical Marker Database (hmdb.org), which the Atlas holds only in part for the busiest counties; National Register of Historic Places listings from the National Park Service, with positions corrected from Wikidata; town and village centres from OpenStreetMap contributors. The score shown on a pocket is a rough guide worked out by the Atlas, not a rating from any of these sources. Old lines are drawn for New York, the six New England states, New Jersey and Pennsylvania so far; other places have none yet. Public land: USGS Protected Areas Database (PAD-US), which can miss small local parks and lags new purchases. Owners and lot lines: NYS tax parcel file, NYS DEC and MassGIS property tax parcels; not every New York county shares owner names, and none of it is a survey. Leads: OpenStreetMap contributors, unchecked. Vanished places: U.S. Board on Geographic Names, Geographic Names Information System file of August 2021, unchecked. Old mines and quarries: U.S. Geological Survey Mineral Resources Data System, unchecked. Vector outline: Natural Earth. Routing: OSRM and OpenStreetMap contributors.')]));
  const stor=el('p',{text:'Checking…'}), sl=el('ul',{class:'links'});
  const fillStor=async()=>{ await tcScan(); let q=''; try{ const e=await navigator.storage.estimate(); if(e&&e.quota) q=' This browser allows the Atlas about '+mb(e.quota)+'.'; }catch(x){}
    stor.textContent='Saved for offline: '+TC.pinN+' tiles, '+mb(TC.pinSize)+'. Recently viewed: '+mb(TC.size)+' (oldest dropped past 150 MB).'+q;
    sl.textContent=''; Object.keys(U.saved).forEach(k=>{ const a=U.saved[k]; sl.append(el('li',{text:(a.label||k)+' · '+a.mb+' · '+new Date(a.at).toLocaleDateString()})); }); };
  const clr=el('button',{class:'btn sm',type:'button'},'Delete all saved map tiles'); let armed=false;
  clr.addEventListener('click',async()=>{ if(!armed){ armed=true; clr.textContent='Really delete them?'; setTimeout(()=>{armed=false;clr.textContent='Delete all saved map tiles';},4000); return; } await tcClear(); U.saved={}; save(); armed=false; clr.textContent='Delete all saved map tiles'; fillStor(); });
  const offSec=sec('Offline maps and storage',false,[P('The Atlas keeps a copy of every leaf-off, LiDAR, topo and lot-line tile it loads, so zooming back out or coming back to a place is instant. Areas you save from a place page or the trip are kept until you delete them.'),stor,sl,el('div',{class:'row'},clr),
    P('For offline use, open the Atlas from the downloaded file or your own web address, not the online copy in Claude. On iPhone, Safari may clear saved tiles if you do not open the Atlas for a few weeks; adding it to your Home Screen helps.')]);
  if(HOSTED){ const all=BASE.filter(x=>x.tm), ab=el('button',{class:'btn sm',type:'button'},'Keep every old map on this phone ('+all.length+' maps, about '+Math.round(all.length*0.031)+' MB)'), am=el('span',{class:'note-saved'});
    ab.addEventListener('click',async()=>{ ab.disabled=true; let ok=0,bad=0; for(let i=0;i<all.length;i+=6){ await Promise.all(all.slice(i,i+6).map(x=>(AT?topoSrc(x).then(u=>!!u):fetch(topoImg(x)).then(r=>r.ok,()=>false)).then(good=>{ if(good) ok++; else bad++; }))); am.textContent=' '+(ok+bad)+' of '+all.length; } am.textContent=' Done: '+ok+' kept'+(bad?', '+bad+' failed':'')+'.'; ab.disabled=false; });
    offSec.lastChild.append(el('p',{text:(AT?'The app opens with no signal: the place list, lines and leads are built in.':'This hosted copy keeps itself on the phone after the first visit, so it opens with no signal.')+' Old survey maps are fetched one place at a time as you open them; saving a place for offline keeps its old map too.'+(LX?' Old rail and canal lines are fetched one state at a time, when the map or a place page first goes there, and then kept; saving a place for offline fetches its state.':'')}),el('div',{class:'row'},ab,am)); }
  offSec.addEventListener('toggle',()=>{ if(offSec.open) fillStor(); }); v.append(offSec);
}
/* ---------- the Guide tab ----------
   Two pages (the owner, December 5, 2026: "the guide ... really needs the fat trimmed ... the legend needs to be like right at the top ... Less is
   more. A field handbook is fine ... second page. New York part, go away. No one wants that. Sources under settings").
   The first page is the legend and what the app does, a line or two a feature: keep it under 700 words (tools/guide_test.js). The second, the
   field handbook, is the long reading: how to find a ruin, reading LiDAR, old maps, research tools, access and safety. Nothing in either is about
   one state or province: the Atlas covers a continent, and a reader in Oregon has no use for another state's statute numbers. The credits and
   the counts ("About this data") are under Settings, "Sources and credits" (dataSections). It was 10,270 words, 7,550 of them a list of every
   research batch. */
let guideBuilt='', guidePage='main';
function renderGuide(){
  if(guideBuilt===guidePage) return; guideBuilt=guidePage;
  const v=$('#v-guide'); v.textContent=''; v.scrollTop=0;
  const sec=(title,open,kids)=>{ const b=el('div',{class:'gb'}); kids.forEach(k=>k&&b.append(k)); return el('details',{class:'pad',open:open},el('summary',{text:title}),b); };
  const P=t=>el('p',{text:t}), UL=a=>el('ul',null,a.filter(Boolean).map(t=>el('li',{text:t})));
  const links=list=>{ const d=el('div',{class:'tk'}); list.forEach(t=>d.append(el('div',null,ext(t[2],t[0]),el('span',{text:t[1]})))); return d; };
  const go=pg=>{ guidePage=pg; renderGuide(); };
  if(guidePage==='book'){ guideBook(v,sec,P,UL,links,go); return; }
  /* the legend, first and in view */
  const icons=!!pref('dots')&&pref('pinLook')!=='star';
  const cats=el('div',{class:'legend'}); Object.keys(CAT).forEach(k=>cats.append(el('span',null,icons?glyphEl(k,16):el('span',{class:'dot',style:'--c:'+CAT[k][1]}),CAT[k][0])));
  const ring=c=>el('span',{style:'flex:none;display:inline-block;width:11px;height:11px;border:2px dashed '+c+';border-radius:50%'});
  const shapes=el('div',{class:'legend',style:'margin-top:8px'},
    icons?el('span',null,glyphEl('house',16),'Solid: still standing'):el('span',null,el('span',{class:'dot star',style:'--c:#666'}),'Star: still standing'),
    icons?el('span',null,glyphEl('house',16,'ruin'),'Half filled: ruins or traces'):el('span',null,el('span',{class:'dot',style:'--c:#666'}),'Circle: ruins or traces'),
    icons?el('span',null,glyphEl('house',16,'gone'),'In outline: nothing left'):el('span',null,el('span',{class:'dot hollow',style:'--c:#666'}),'Ring: nothing left'),
    icons?el('span',null,el('span',{class:'dot',style:'--c:#666'}),'A dot: any of these, from farther out'):null,
    el('span',null,el('span',{class:'dot mine',style:'--c:#666'}),'Diamond: a place you added'),
    el('span',null,ring('#888'),'Dashed ring: the pin is approximate'),
    el('span',null,ring('#f59e0b'),'Amber ring: a walk passed it'),
    el('span',null,el('span',{style:'flex:none',text:'🔥'}),'Flame: it burned'),
    (()=>{ const x=el('span',null); x.innerHTML=HKSVG; x.append('Peak: a hike'); return x; })(),
    el('span',null,el('span',{style:'flex:none;color:var(--brown);letter-spacing:1px',text:'\u2605\u2605\u2605\u2605\u2605'}),'Stars, one to five: how exciting a place is to find'),
    el('span',null,el('span',{style:'flex:none;display:inline-block;width:9px;height:9px;border-radius:50%;background:'+CAT.curio[1]+';box-shadow:0 0 0 2px #fff,0 0 0 3px #999'}),'Small dot, zoomed right in: an odd find at a place'));
  v.append(el('div',{class:'pad guide-legend'},el('h3',{text:'Legend'}),cats,shapes,
    el('div',{class:'legend',style:'margin-top:8px'},Object.keys(LK).map(k=>el('span',null,el('span',{class:'sw'+(LK[k][2]?' dash':''),style:'--c:'+LK[k][1]}),LK[k][0])))));
  v.append(sec('Find places',false,[UL([
    'Search by name, town or any word. Filters narrows the map by kind, what is left, access, years, brick, architect and more.',
    'Near lists what is close to where you stand. Trip keeps the places you pick and puts them in driving order.',
    'Tap a pin or a row to open a place.'])]));
  v.append(sec('A place’s page',false,[UL([
    'Each pin says how sure it is: on the spot, within the site, or approximate.',
    '"Old map" on the layer bar lays the old USGS sheet over the place.',
    'The "⋯" button beside the name moves the pin or reports a problem.',
    '"I was here" records what you found and marks the true spot. "Send to the public Atlas" passes it on.'])]));
  v.append(sec('The map',false,[UL([
    'Leaf-off: spring air photos, where foundations show through bare trees.',
    'LiDAR: the bare ground. The Light button over the map changes the light direction.',
    'Compare swipes one layer against another. Public land and Owner? show whose ground it is.',
    'Random opens a place you did not choose, from those your filters allow. More stars make a place likelier.',
    'Old railroads, trolley lines and canals are drawn as lines: tap one to list the places along it.',
    'Push and hold anywhere for coordinates, links, and to add or move a pin.'])]));
  v.append(sec('Near me',false,[UL([
    'The Near tab lists what is within a few miles, each with an arrow and a distance. Tap a row for one big arrow to that spot.',
    'Set an alert distance and the phone buzzes once when you come that close. '+(NATIVE?'With the screen off it buzzes only while a field log is recording.':'In a browser it works only while this page is open.'),
    'Lead positions are rough: treat a buzz as "look around here".'])]));
  v.append(sec('Field log and photo pins',false,[UL([
    'Start a field log in the Log tab. It draws your walk and takes timed notes.',
    'In the Android app, photos taken on the walk become pins: pictures within 25 m share one. Open a pin to name it, move it, or split and join its pictures.',
    'With a walk on the map, an amber ring marks each place it passed. Tap the pin to mark it Visited.',
    'More on a walk shares it, its GPX track or its notes. Episode kit lays the walk out place by place for editing a video.'])]));
  v.append(sec('Add a place',false,[UL([
    'Tap "+ Add", put the cross on the spot and say what it is. No research needed: it is looked into later.',
    'Open its pin and tap "Send to the public Atlas". No name is ever shown.']),
    el('div',{id:'share-blank'},el('p',{class:'snote',style:'display:block;margin-top:8px',text:'Or send a place without a pin:'}),shareBox('lead',{place:'',where:'',text:'',source:'',access:''}))]));
  v.append(sec('Settings and backups',false,[P('Backups, offline maps, units, the debug report and the sources and credits are under the gear: tap More under the map, then the gear.'),
    el('p',null,el('button',{class:'btn sm',type:'button',onclick:()=>openSettings()},'Open Settings'))]));
  v.append(el('div',{class:'pad',style:'padding-block:14px'},el('button',{class:'btn',type:'button',id:'guide-book',onclick:()=>go('book')},'Field handbook'),
    el('p',{class:'snote',style:'display:block;margin-top:6px',text:'Finding ruins on LiDAR and old maps, research tools, access and safety.'})));
}
/* the field handbook: the Guide's second page */
function guideBook(v,sec,P,UL,links,go){
  v.append(el('div',{class:'pad',style:'padding-block:12px'},el('button',{class:'btn sm',type:'button',id:'guide-back',onclick:()=>go('main')},'← Back to the guide'),el('h3',{style:'margin-top:10px',text:'Field handbook'})));
  v.append(sec('Finding a ruin',true,[UL([
    'Lay the old USGS sheet over the map. Sheets from the 1890s to the 1930s draw the hotels, spurs and villages that are gone.',
    'Switch to Leaf-off. Foundations and cellar holes show through bare trees.',
    'Switch to LiDAR and zoom in. Walls, canal beds, rail grades and footings are straight lines no forest makes.',
    'Follow the lines. Stations, mills, hotels and locks sat beside railroads and canals: tap a line, then walk the rest of it on LiDAR.',
    'Check whose land it is before you go.']),
    el('p',{style:'margin-top:10px'},el('b',{text:'Five tells of a lost building: '}),D.tells.join(' '))]));
  v.append(sec('Reading LiDAR',false,[UL([
    'Tap Light over the map to change the light direction: a wall that hides under one light stands out under another.',
    'Look for what nature does not make: straight lines, right angles, level platforms, evenly spaced pits.',
    'A cellar hole is a small square pit, often beside an old road. A rail grade keeps an even slope through cuts and fills.',
    'Compare with Leaf-off and the old map. A shape that shows on all three is worth a walk.',
    'LiDAR finds on the Atlas are unchecked leads, and many turn out to be modern.'])]));
  v.append(sec('Old air photos and maps',false,[P('The Atlas streams what can be streamed: recent flights, LiDAR and scanned USGS sheets. For mid-century air photos every place page links to its own spot in Historic Aerials, under "Other maps and links".'),
    links(D.aerial.filter(t=>/^(Historic Aerials|USGS)/.test(t[0])))]));
  { const keep=['Sanborn fire insurance maps (Library of Congress)','Map Warper','David Rumsey Map Collection','Historical Marker Database','NPGallery (National Register)'];
    v.append(sec('Research tools',false,[links(D.toolkit.filter(t=>keep.indexOf(t[0])>=0).concat([
      ['Abandoned Rails','Histories of abandoned lines, to pair with the rail layer.','https://www.abandonedrails.com/'],
      ['OpenRailwayMap','Abandoned and razed lines as mapped by volunteers.','https://www.openrailwaymap.org/']]))])); }
  v.append(sec('Access and the law',false,[P('General information, not legal advice. Trespass law differs in every state and province: look it up before a trip.'),UL([
    'No buildings without permission. Never cross a fence or pass a posted sign without it.',
    'Never take anything. Carry nothing that looks like an entry tool.',
    'Leave as soon as you are asked. Stop filming, say honestly what you are doing, and go by the shortest way.',
    'Railroads in use are private property with their own police. Stay off them, and out of tunnels.',
    'Most empty lots are private. Look from the public way unless you have permission.',
    'On public land nothing leaves: no digging, no souvenirs. Filming for money and drones often need a permit, so check the unit’s own page.']),
    P('Every place page has "Whose land is it?", and a permission letter you can copy.')]));
  v.append(sec('Safety',false,[UL([
    'Never go alone. Leave a written plan: the site, where you parked, when you will check in.',
    'Expect no signal. Save the area offline from the bottom of the place page.',
    'Stay out of mines, adits, tanks and other confined spaces.',
    'Indoors, with permission: test floors near the walls, stay off roofs and stairs, and assume asbestos, lead paint and mold. Wear a P100 respirator, not a dust mask.',
    'Old industrial ground may be contaminated: check the state’s cleanup listings first.',
    'Blaze orange in hunting season. Tick check afterwards.',
    'Boots, gloves, a headlamp and a spare, a first-aid kit.'])]));
  v.append(sec('Owners and stories',false,[P('The town historian, the historical society and the assessor know where the ruins are and usually who owns them. Ask "what was here?", not "how do I get in?"'),
    P('When you publish, name public-land sites openly. For fragile private sites, name the region and not the route.')]));
  v.append(sec('Add places with your own Claude',false,[P('If you have Claude with Claude Code, it can research a town or county of your choosing and send its places in. Nothing reaches the map until the owner of the Atlas has looked at it.'),
    el('p',null,ext('https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/blob/main/CONTRIBUTING.md','How to add places with your own Claude','btn sm'))]));
}

function fitVisible(){ if(!map||!visible.length) return; const b=L.latLngBounds(visible.map(s=>{const p=pos(s);return [p.lat,p.lon];})); map.fitBounds(b.pad(0.15),{maxZoom:14}); }

/* ---------- wiring ---------- */
function buildHome(){
  const h=$('#home'); h.textContent='';
  if(!homePicked()) h.append(el('option',{value:'',text:'Not chosen yet'}));
  STATES.forEach(st=>{ const hs=HUBS.filter(x=>x.st===st.k); if(hs.length) h.append(el('optgroup',{label:st.name},hs.map(x=>el('option',{value:x.id,text:x.name})))); });
  HUBS.filter(x=>!x.st).forEach(x=>h.append(el('option',{value:x.id,text:x.name})));
  if(U.home.id==='custom') h.append(el('option',{value:'custom',text:(U.home.name||'My spot')+' ('+U.home.lat.toFixed(3)+', '+U.home.lon.toFixed(3)+')'}));
  h.append(el('option',{value:'pick',text:'Pick a spot on the map…'}));
  h.value=homePicked()?U.home.id:'';
}
$('#home').addEventListener('change',e=>{
  const v=e.target.value; if(v==='') return;
  if(v==='pick'){ const was=homePicked()?U.home.id:''; if(!map){ e.target.value=was; return; } pickingHome=true; stage.classList.add('adding'); $('#addbar').hidden=false; $('#addbar span').textContent='Click the map where you start from.'; e.target.value=was; return; }
  if(v==='custom') return;
  U.home={id:v,by:1}; save(); buildHome(); drawHome(); refresh(); if(sel) renderDetail(sel); { const H=homeObj(); if(map&&e.go) map.setView([H.lat,H.lon],10); }
});
/* The search box also goes to a spot (the owner, November 23, 2026: find a street in Google Maps, copy the coordinates, paste them
   here and be taken there). Coordinates, or a Google Maps link that carries them, move the map at once and are not a search of the
   places. Words still narrow the list as before, and a row under the box offers to look them up as a street, town or address:
   one question to OpenStreetMap's Nominatim, asked only on that tap or on Enter, never as you type (its rules forbid that). */
function readCoords(t){ t=String(t||'').trim(); if(!t) return null; let m, la, lo;
  if(/^https?:\/\//i.test(t)){ m=t.match(/!3d(-?\d+(?:\.\d+)?)!4d(-?\d+(?:\.\d+)?)/)||t.match(/[?&](?:q|ll|query|center|destination|viewpoint)=(-?\d+(?:\.\d+)?)(?:,|%2C)\s*(-?\d+(?:\.\d+)?)/i)||t.match(/@(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)/); if(!m) return null; la=+m[1]; lo=+m[2]; }
  else { m=t.match(/^\(?\s*(-?\d{1,2}\.\d+|-?\d{1,2})\s*°?\s*([NS])?\s*[,;\s]\s*(-?\d{1,3}\.\d+|-?\d{1,3})\s*°?\s*([EW])?\s*\)?$/i); if(!m) return null;
    if(m[1].indexOf('.')<0&&m[3].indexOf('.')<0) return null;                     /* "12 34" is not a place on the map */
    la=+m[1]; lo=+m[3]; if(m[2]&&/s/i.test(m[2])) la=-la; if(m[4]&&/w/i.test(m[4])) lo=-Math.abs(lo); }
  if(lo>0) lo=-lo;                                                                /* everything the Atlas covers is west of Greenwich */
  if(!isFinite(la)||!isFinite(lo)||!inMap(la,lo)) return null;
  return {lat:la,lon:lo}; }
let goMark=null, goSeq=0;
function goClear(){ if(goMark&&map) map.removeLayer(goMark); goMark=null; }
function goTo(la,lo,label,box){ if(!map) return; goClear(); ctxClose();
  if(box&&box.length===4&&isFinite(+box[0])&&Math.abs(box[1]-box[0])<0.5&&Math.abs(box[3]-box[2])<0.5) map.fitBounds([[+box[0],+box[2]],[+box[1],+box[3]]],{maxZoom:17,animate:false}); else map.setView([la,lo],Math.max(map.getZoom(),16),{animate:false});
  goMark=L.circleMarker([la,lo],{radius:11,color:'#ff2d95',weight:4,fillColor:'#ff2d95',fillOpacity:.15,className:'gomark',bubblingMouseEvents:false}).addTo(map);
  if(label) goMark.bindTooltip(label,{direction:'top',offset:[0,-10]});
  goMark.on('click',()=>onContext({latlng:L.latLng(la,lo)}));                     /* the small box: add it, send it, see it in other maps */ }
function goRow(html,fn){ const b=el('button',{class:'btn sm',type:'button'}); b.innerHTML=html; b.addEventListener('click',fn); return b; }
const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function goShort(name){ return String(name||'').split(',').map(x=>x.trim()).filter(x=>x&&!/^\d{5}(-\d{4})?$/.test(x)&&!/^(United States|Canada)$/i.test(x)&&!/^[A-Z]\d[A-Z] ?\d[A-Z]\d$/.test(x)).slice(0,4).join(', '); }
async function goLook(q){ const g=$('#goto'), my=++goSeq; g.replaceChildren(el('p',{class:'gonote',text:'Looking up "'+q+'"…'}));
  let j=null; try{ const b=map?map.getBounds():null, vb=b?'&viewbox='+[b.getWest(),b.getNorth(),b.getEast(),b.getSouth()].map(x=>x.toFixed(4)).join(','):'';
    const r=await fetch('https://nominatim.openstreetmap.org/search?format=jsonv2&limit=4&countrycodes=us,ca'+vb+'&q='+encodeURIComponent(q)); j=await r.json(); }catch(e){ j=null; }
  if(my!==goSeq) return;
  if(!j){ g.replaceChildren(el('p',{class:'gonote',text:'Could not look that up (no connection?). Pasted coordinates work without one.'})); return; }
  const hits=j.filter(x=>inMap(+x.lat,+x.lon));
  if(!hits.length){ g.replaceChildren(el('p',{class:'gonote',text:'Nothing found on the map for "'+q+'". Try adding the town and state, or paste coordinates.'})); return; }
  g.replaceChildren(...hits.map(x=>goRow(esc(goShort(x.display_name)),()=>goTo(+x.lat,+x.lon,goShort(x.display_name),x.boundingbox))),el('p',{class:'gonote',text:'Streets and towns from OpenStreetMap. The places below are the Atlas\'s own.'})); }
function goSync(v,auto){ const g=$('#goto'); goSeq++; const c=readCoords(v);
  if(!v){ g.hidden=true; g.replaceChildren(); goClear(); return false; }
  if(c){ g.hidden=false; g.replaceChildren(goRow('Go to <b>'+ll(c)+'</b>',()=>goTo(c.lat,c.lon,ll(c)))); if(auto) goTo(c.lat,c.lon,ll(c)); return true; }
  if(/^https?:\/\//i.test(v)){ g.hidden=false; g.replaceChildren(el('p',{class:'gonote',text:'That link carries no coordinates. In Google Maps, press and hold the spot, copy the two numbers it shows, and paste them here.'})); return true; }
  if(v.length<3){ g.hidden=true; g.replaceChildren(); return false; }
  g.hidden=false; g.replaceChildren(goRow('Find <b>'+esc(v)+'</b> on the map: street, town or address',()=>goLook(v))); return false; }
try{ window.__atlasKinds=()=>({all:Object.keys(CAT),cols:Object.keys(CAT).map(k=>CAT[k][1]),family:FAMILY}); }catch(e){}
try{ window.__atlasTry=()=>TRY; window.__atlasGo={bugText:bugText,stars:starWords,starSay:starSay,kinds:()=>window.__atlasKinds(),read:readCoords,brick:brickWords,fire:fireWords,sub:subBits,hike:hikeWords,effort:effortWords,rowBits:rowBits,sameTh:sameTh,pinDraw:pinDraw,pinIcon:pinIcon,lego:legoWords,stoneNote:stoneNote,nameParts:nameParts}; window.__atlasLegoExport=legoExport; window.__atlasStoneExport=stoneExport; }catch(e){}
/* The phone's record of every position fix for a walk (FixLine.java in the Android app): seconds,lat,lon,accuracy,speed,source,what[,keptLat,keptLon].
   fixSum() counts them: where they came from, what became of each, the accuracy the phone claimed, and jumps (15 m or more between two
   fixes at over 6 m a second: a person does not move like that). It cannot say where the reader really was; it says whether the phone's
   own fixes wandered, and how sure the phone said it was while they did (the owner, December 5, 2026: a walk drifted into a lake at "4 m"). */
function fixSum(text){ const F=[]; String(text||'').split('\n').forEach(l=>{ const p=l.split(','); if(p.length<7) return; const t=+p[0], la=+p[1], lo=+p[2]; if(!isFinite(t)||!isFinite(la)||!isFinite(lo)) return; F.push({t:t,la:la,lo:lo,acc:+p[3],spd:+p[4],src:p[5],why:p[6],kla:p.length>8?+p[7]:null,klo:p.length>8?+p[8]:null}); });
  const o={n:F.length,kept:0,src:{},why:{},acc:null,jumps:[],off:null,t0:F.length?F[0].t:0,t1:F.length?F[F.length-1].t:0}, A=[], O=[];
  F.forEach((f,i)=>{ o.src[f.src]=(o.src[f.src]||0)+1; o.why[f.why]=(o.why[f.why]||0)+1; if(f.why==='k'){ o.kept++; if(f.kla!=null) O.push(hav(f.la,f.lo,f.kla,f.klo)*1609.34); } if(f.acc>=0) A.push(f.acc);
    if(i){ const g=F[i-1], m=hav(g.la,g.lo,f.la,f.lo)*1609.34, dt=Math.max(1,f.t-g.t); if(m>=15&&m/dt>6) o.jumps.push({t:f.t,m:Math.round(m),s:f.t-g.t,acc:f.acc,src:f.src}); } });
  const mid=a=>{ const b=a.slice().sort((x,y)=>x-y); return b.length?b[b.length>>1]:null; };
  if(A.length){ const b=A.slice().sort((x,y)=>x-y); o.acc={med:mid(A),p90:b[Math.min(b.length-1,Math.floor(b.length*0.9))],max:b[b.length-1]}; }
  if(O.length) o.off={med:Math.round(mid(O)),max:Math.round(Math.max.apply(null,O))};
  return o; }
function fixWords(o){ if(!o||!o.n) return 'no fixes written down (a recording from before this was kept, or not made by the Android app)'; const SRC={g:'GPS alone',f:'the blended position',n:'the network',p:'another app\u2019s fixes',o:'an unnamed source'}, ks=Object.keys(o.src).sort((a,b)=>o.src[b]-o.src[a]);
  const from=ks.length===1?'all from '+(SRC[ks[0]]||ks[0]):ks.map(k=>o.src[k]+' from '+(SRC[k]||k)).join(', '), w=o.why, clock=t=>new Date(t*1000).toLocaleTimeString([],{hour:'numeric',minute:'2-digit',second:'2-digit'});
  return o.n+' fix'+(o.n===1?'':'es')+', '+from+(o.acc?'; the phone claimed '+o.acc.med+' m in the middle, '+o.acc.p90+' m for nine in ten, '+o.acc.max+' m at worst':'; no accuracy given')+'; '+o.kept+' kept'+(w.s?', '+w.s+' dropped as too close to the last point':'')+(w.a?', '+w.a+' dropped as too poor':'')+(w.f?', '+w.f+' held back by the smoothing':'')
    +(o.off?'; smoothing moved a kept point '+o.off.med+' m in the middle, '+o.off.max+' m at most':'')+'; '+(o.jumps.length?o.jumps.length+' jump'+(o.jumps.length===1?'':'s')+': '+o.jumps.slice(0,6).map(j=>j.m+' m in '+j.s+' s at '+clock(j.t)+(j.acc>=0?' (claimed '+j.acc+' m)':'')).join(', ')+(o.jumps.length>6?' and more':''):'no jumps'); }
/* the debug report: the diary, what made it, and the last three walks whole, with the walk shown on the map when that is an older one (track, notes, where and when each picture was taken and which
   pin it went to, the pins themselves), but no picture, not even a preview. It holds where the reader walked, and says so. */
function debugReport(){ const done3=(U.logs||[]).filter(l=>l!==rec&&!l.loose), seen=shownLog&&logById(shownLog), walks=done3.slice(0,3).concat(seen&&seen!==rec&&done3.indexOf(seen)>=3?[seen]:[]).map(l=>Object.assign({},l,{media:(l.media||[]).map(m=>{ const c=Object.assign({},m); delete c.th; return c; })})), ids=new Set(walks.map(l=>l.id));
  const o={atlas:'debug',v:2,made:new Date().toISOString(),where:NATIVE?'android':'web',ua:navigator.userAgent,screen:[innerWidth,innerHeight,+(window.devicePixelRatio||1).toFixed(2)],data:(AT&&AT.dataV)||null,
    set:U.set||{},sign:{on:!!pref('sign'),id:SIG.id,pub:SIG.pub},tried:{marks:U.tried||{},left:tryLeft().map(t=>t.id)},counts:{places:sites().length,mine:(U.custom||[]).length,walks:(U.logs||[]).filter(l=>!l.loose).length,moved:Object.keys(U.moved||{}).length,status:Object.keys(U.status||{}).length},
    diary:dbg,walks:walks,pins:(U.custom||[]).filter(x=>x.from&&x.from.ph&&ids.has(x.from.log)).map(x=>U.moved[x.id]?Object.assign({},x,{to:U.moved[x.id]}):x)};   /* to: where the reader moved the pin, beside where the camera stood */
  const done=()=>JSON.stringify(o);
  if(!NATIVE) return Promise.resolve(done());
  /* in the Android app: the phone's own status, and for each walk the fixes it wrote down (fx), which say what the saved track cannot */
  return Promise.all([AT.call('status').then(st=>{ o.phone=st; },()=>{})].concat(walks.map(w=>AT.call('fixes',{logId:w.id}).then(r=>{ if(r&&r.text) w.fx=r.text; },()=>{})))).then(done,done); }
try{ window.__atlasDbg={log:()=>dbg,add:dlog,save:dbgSave,report:debugReport,banner:m=>banner(m,true,2000),move:(id,lat,lon)=>{ movePin(byId(id),lat,lon,'by a test'); save(); },fixes:t=>{ const o=fixSum(t); o.words=fixWords(o); return o; }}; }catch(e){}
try{ window.__atlasSet=(k,v)=>setPref(k,v); }catch(e){}      /* for the tests: a setting changed as the Settings sheet changes it */
/* Searching on a phone (the owner, December 30, 2026: "when you go to use the search function, it doesn't actually show the results.
   You can't even see the top result when you're typing ... you have to scroll down ... I think you should be able to see the top result
   instead of filters while you're searching"). On an upright phone the keyboard has the lower half of the screen and the map the upper,
   so the matches were under the keyboard, and further down still with the Filters panel open. While the search box has the keyboard
   the list has the whole screen (".searching" in app.css): the map is hidden, not resized, so Leaflet is told nothing and redraws
   nothing; the Filters panel is shut for good, so the matches are not pushed down again afterwards; the tabs, Add, the start card and
   the Years row give up their room, and Done stands where Add was (Filters stays: it ends the search and opens its panel). It ends when the keyboard goes: Done, Enter,
   Escape, a place or another tab opened (showView), the box losing the keyboard, or the phone's back button, which puts the keyboard
   away and leaves the box in focus, so the page being as tall again as when the search began is the sign (searchVV, searchGone). Losing
   the keyboard waits a moment before it ends: a tap on a match takes the keyboard first, and the match must still be under the finger
   when the tap lands. A wide screen has the list beside the map and is left alone. Test: tools/search_test.js.
   The keyboard's opening must not be taken for its closing. The first version ended the search whenever the page was 100 px taller
   than its shortest, and on the owner's phone the search shut itself a tenth of a second after it began, taking the keyboard with it
   (his screen recording, December 30, 2026): that phone changes the page's height more than once while the keyboard comes up. So no
   single change of height ends anything. Each one only asks for a look a quarter of a second after the heights stop changing, and
   never within the first second. The look ends the search only if the page has been short during this search (a keyboard that takes
   room was there) and is now back near its full height: the tallest it has been at this width (vvNote), which is its height with no
   keyboard. A keyboard that takes no room from the page never ends anything, and Done is there for it. Turning the phone ends the
   search, because the heights then mean something else. */
const SEARCHKB=100, SEARCHFULL=80, SEARCHSETTLE=1000, SEARCHSTILL=250, SEARCHWAIT=300;      /* px short of its full height that says a keyboard has room from the page (an address bar coming or going is about half that); px short of full that still counts as back; ms after the search begins in which nothing is judged; ms the height must hold; ms a lost keyboard waits */
function vvH(){ return window.visualViewport?visualViewport.height:innerHeight; }
let vvFull=0, vvW=0;      /* the tallest the page has been at this width, and the width */
function vvNote(){ const w=innerWidth, h=vvH(); if(Math.abs(w-vvW)>50){ vvW=w; vvFull=h; if(SEARCH.on) searchEnd('turned'); } else if(h>vvFull) vvFull=h; }
function searchStart(){ clearTimeout(SEARCH.t); if(SEARCH.on||!(window.matchMedia&&matchMedia('(max-width:820px)').matches)) return;
  vvNote(); SEARCH.on=true; SEARCH.low=vvH()<=vvFull-SEARCHKB; SEARCH.t0=Date.now(); const d=$('#filters'); if(d.open){ d.open=false; syncFcount(); } $('#app').classList.add('searching'); $('#v-list').scrollTop=0; dlog('search','on '+Math.round(vvH())+' of '+Math.round(vvFull)); }
function searchEnd(why){ clearTimeout(SEARCH.t); clearTimeout(SEARCH.s); if(!SEARCH.on) return; SEARCH.on=false; $('#app').classList.remove('searching'); const q=$('#q'); if(document.activeElement===q) q.blur(); dlog('search','off '+(typeof why==='string'?why:'')+' '+Math.round(vvH())); }
function searchVV(){ vvNote(); if(!SEARCH.on) return; if(vvH()<=vvFull-SEARCHKB) SEARCH.low=true; clearTimeout(SEARCH.s); SEARCH.s=setTimeout(searchGone,Math.max(SEARCHSTILL,SEARCH.t0+SEARCHSETTLE-Date.now())); }
function searchGone(){ if(!SEARCH.on) return; const h=vvH(); if(h<=vvFull-SEARCHKB){ SEARCH.low=true; return; } if(SEARCH.low&&h>=vvFull-SEARCHFULL) searchEnd('keyboard'); }
vvNote();
if(window.visualViewport) visualViewport.addEventListener('resize',searchVV); window.addEventListener('resize',searchVV);
/* what is typed narrows the list a moment after the last key; Enter does it at once (qNow), so that it judges by what is in the box */
let qT=0;
function qNow(v){ clearTimeout(qT); const spot=goSync(v,true); F.q=spot?'':v; renderList(); syncMarkers(); syncFcount(); if(SEARCH.on) $('#v-list').scrollTop=0; if(F.q) wantAll(); qMore(); return spot; }
/* Words are looked for in names and towns at once, and in the write-ups as they are fetched (see "a place in two parts"). The list
   is drawn again when they are all in, and on the way only while the reader is still at the top of it. */
function qMore(failed){ const n=$('#q-more'), f=$('.findbar .field'), left=PB&&F.q&&DET.have.size<256;
  if(f) f.style.setProperty('--qp',left?Math.max(4,Math.round(DET.have.size/256*100))+'%':'0%');      /* a thin line under the box grows as the write-ups come in: it takes no room from the matches */
  if(n){ n.hidden=failed!==true; if(failed===true) n.textContent='Not every write-up could be fetched (no connection?). These matches are by name and town, and by the write-ups already here.'; } }
function wantAll(){ if(!PB||DET.have.size>=256||DET.want) return; DET.want=1; let last=Date.now();
  const again=()=>{ if(F.q){ renderList(); syncMarkers(); } };
  DET.step=()=>{ qMore(); if(Date.now()-last>2500&&$('#v-list').scrollTop<40){ last=Date.now(); again(); } };
  needAll().then(()=>{ DET.want=0; DET.step=null; qMore(); again(); },()=>{ DET.want=0; DET.step=null; qMore(true); again(); }); }
$('#q').addEventListener('input',e=>{ clearTimeout(qT); qT=setTimeout(()=>qNow(e.target.value.trim()),150); });
$('#q').addEventListener('focus',searchStart);
$('#q').addEventListener('blur',()=>{ if(SEARCH.on){ clearTimeout(SEARCH.t); SEARCH.t=setTimeout(()=>searchEnd('blur'),SEARCHWAIT); } });
$('#q-done').addEventListener('click',()=>searchEnd('done'));
/* The x in the box empties it in one tap (the owner, December 31, 2026: "I would like to clear the type box without having to open the
   keyboard"). It neither gives the box the keyboard nor takes it away: the press is kept from moving the focus, so a box that had the
   keyboard keeps it for the next words, and a box that had not stays as it was. */
$('#q-clear').addEventListener('mousedown',e=>e.preventDefault());
$('#q-clear').addEventListener('click',()=>{ $('#q').value=''; qNow(''); });
/* Enter puts the keyboard away and keeps the matches. It asks OpenStreetMap about the words only when no place matches them (the owner,
   December 30, 2026: "I generally end up hitting enter and then scrolling down and seeing, oh, it went and did a web search too"); the
   row under the box still looks them up when it is tapped. Pasted coordinates have already moved the map. */
$('#q').addEventListener('keydown',e=>{ if(e.key==='Escape'){ if(SEARCH.on){ e.preventDefault(); searchEnd('escape'); } return; } if(e.key!=='Enter') return;
  const v=e.target.value.trim(), spot=qNow(v); if(!spot&&v.length>=3&&!/^https?:\/\//i.test(v)&&!visible.length) goLook(v); searchEnd('enter'); e.target.blur(); });
/* the Filters button opens the panel under the search box and shows how many filters are on (the search box is not counted) */
$('#yrs-btn').addEventListener('click',()=>{ U.ui.yrs=!U.ui.yrs; save(); yearsBar(); });
$('#fclear').addEventListener('click',()=>{ clearF(); $('#q').value=''; goSync(''); refresh(); });      /* beside the count: clear without opening the panel and scrolling to its foot */
$('#filt-btn').addEventListener('click',()=>{ searchEnd('filters'); const d=$('#filters'); d.open=!d.open; syncFcount(); });      /* from a search it ends the search and opens the panel: searching had shut it */
$('#sort').addEventListener('change',e=>{ U.ui.sort=e.target.value; save(); renderList(); });
$('#sort').value=U.ui.sort||'stars';
document.querySelectorAll('.tabs button').forEach(b=>b.addEventListener('click',()=>{ const v=b.getAttribute('data-view'); if(v==='list'&&sel&&view!=='detail'){ showView('detail'); } else if(v==='list'){ if(sel) deselect(); else showView('list'); } else showView(v); }));
$('#add-here').addEventListener('click',()=>{ if(!geo.ll) return; if(spotting) spotDrop(geo.ll[0],geo.ll[1]); else placeAt(geo.ll[0],geo.ll[1]); });
$('#add-centre').addEventListener('click',()=>{ if(!map) return; const c=map.getCenter(); if(spotting) spotDrop(c.lat,c.lng); else if(adding) placeAt(c.lat,c.lng); });
$('#add-many').addEventListener('click',spotStart);
$('#spot-undo').addEventListener('click',()=>{ if(U.spots&&U.spots.length){ U.spots.pop(); saveNow(); drawSpots(); addBar(); } });
$('#add-place').addEventListener('click',()=>{ if(!map) return; tapStop(); asking=false; spotting=false; adding=true; stage.classList.add('adding'); $('#addbar').hidden=false; addBar(); });
$('#rec-next').addEventListener('click',()=>{ if(!rec) return; (rec.cuts=rec.cuts||[]).push(Math.round(Date.now()/1000)); saveNow(); banner('Next place: pictures from now on get a pin of their own.',false,3500); });
$('#rec-note').addEventListener('click',()=>{ const f=$('#rec-form'); f.hidden=!f.hidden; if(!f.hidden){ $('#rec-text').value=''; try{ $('#rec-text').focus(); }catch(e){} } });
$('#rec-form').addEventListener('submit',e=>{ e.preventDefault(); addNote($('#rec-text').value); $('#rec-form').hidden=true; });
{ const b=$('#rec-stop'); let armed=false; b.addEventListener('click',()=>{ if(!armed){ armed=true; b.textContent='Tap again to stop'; setTimeout(()=>{ armed=false; b.textContent='Stop'; },3500); return; } armed=false; b.textContent='Stop'; stopLog(); }); }
$('#add-cancel').addEventListener('click',()=>{ tapStop(); adding=false; spotting=false; pickingHome=false; asking=false; stage.classList.remove('adding'); $('#addbar').hidden=true; addBar(); syncBar(); });
$('#sheet-x').addEventListener('click',closeSheet); $('#sheet-set').addEventListener('click',()=>showSettings(sheetMode==='map'));      /* from Settings or the photo picker it is the way back */ $('#scrim').addEventListener('click',closeSheet);
document.addEventListener('keydown',e=>{ if(e.key==='Escape'){ if(!$('#sheet').hidden){ closeSheet(); } else if(adding||spotting||pickingHome||asking){ $('#add-cancel').click(); } else if($('#d-menu')&&!$('#d-menu').hidden){ menuShut(); } else if(view==='detail'&&sel&&!/^(INPUT|TEXTAREA|SELECT)$/.test((e.target.tagName||''))) backFromPlace(); } });
if(window.matchMedia('(min-width:821px)').matches) $('#filters').open=false;

buildHome(); buildFilters(); renderList(); $('#trip-n').textContent=tripStops().length; offMore();
if(pref('open')!=='last'&&LD[pref('open')]) U.ui.base=pref('open');
if(window.L){ initMap(); buildBar(); resumeLog(); pushPrefs(); }
else { $('#map').append(el('div',{class:'pad',style:'padding-block:40px;max-width:46ch;margin:auto',text:'The map library could not load, most likely because this device is offline. The list, place pages and links still work. Reload when you are back online.'})); $('#lbar').hidden=true; }
setTimeout(()=>{ if(pref('wikiPhotos')&&navigator.onLine!==false) phxLoad(); },2500);      /* photo details, once things are quiet */
/* sw.js opens the page from the copy kept on the device and fetches a newer build behind it (see sw.js). When the newer one has
     taken over, say so: the reader is looking at the build before it. version.json is asked of the site, not of the copy. */
  if(HOSTED&&!AT&&'serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')){ navigator.serviceWorker.register('sw.js').catch(()=>{});
    /* Is the copy kept on this device newer than the page on screen? The page asks the service worker that controls it which build
       it holds (sw.js answers 'atlas-v'): when one has just taken over, and once now. Until January 2, 2027 the page only listened
       for the takeover, from this line on, and asked the site's version.json then. On a slow phone with a quick connection the newer
       build was in and in control before this line was reached, nothing was heard, and the page said nothing (the long test on
       GitHub failed on it one run in three). Asking the worker needs no network and cannot be missed. */
    const swAsk=()=>{ const c=navigator.serviceWorker.controller; if(c){ try{ c.postMessage('atlas-v'); }catch(e){} } };
    navigator.serviceWorker.addEventListener('message',e=>{ const v=e.data&&e.data.atlasV; if(v&&D.v&&String(v)>String(D.v)) siteNew(); });
    navigator.serviceWorker.addEventListener('controllerchange',swAsk); swAsk(); }
  /* "Later" holds for three hours on this device, as the app's own update box does: the Atlas is rebuilt many times a day, and a
     reader who has said Later is not asked again in every tab. */
  const SITENEW={key:'atlas-sitenew-later',quiet:3*36e5};
  function siteNew(){ try{ if(Date.now()-(+localStorage.getItem(SITENEW.key)||0)<SITENEW.quiet) return; }catch(e){}
    let b=$('#sitenew'); if(!b){ b=el('div',{id:'sitenew',role:'status'}); document.body.append(b); }
    b.replaceChildren(el('span',{text:'Newer places are in.'}),el('button',{class:'btn sm pri',id:'sitenew-go',type:'button',onclick:()=>location.reload()},'Reload'),el('button',{class:'btn sm',type:'button',onclick:()=>{ b.hidden=true; try{ localStorage.setItem(SITENEW.key,String(Date.now())); }catch(e){} }},'Later')); b.hidden=false; }
  window.__atlasSiteNew=siteNew;
  if(AT&&PB) setTimeout(()=>{ needAll().catch(()=>{}); },4000);      /* in the app every file of data/p/ is on the phone: read them all, so the search and a day with no signal have every write-up */
/* the phone's Back button, in the app: close whatever is open; returning false lets Android put the app in the background */
window.atlasBack=()=>{
  { const pb=$('#photobig'); if(pb&&!pb.hidden){ pb.hidden=true; PZ.pts.clear(); clearTimeout(PZ.tapT); return true; } }
  if(!$('#sheet').hidden){ closeSheet(); return true; }
  if(adding||spotting||pickingHome||asking){ $('#add-cancel').click(); return true; }
  if(!$('#rec-form').hidden){ $('#rec-form').hidden=true; return true; }
  if(map&&map._popup&&map._popup.isOpen&&map._popup.isOpen()){ map.closePopup(); return true; }
  if($('#app').classList.contains('mapbig')){ $('#app').classList.remove('mapbig'); buildBar(); setTimeout(()=>map&&map.invalidateSize(),60); return true; }
  if(view==='detail'&&sel){ backFromPlace(); return true; }
  if(view==='near'&&NM.goal){ nmGoal(null); return true; }
  if(view!=='list'){ showView(sel?'detail':'list'); return true; }
  return false; };
/* in the app: look for newer places shortly after start, and again when a connection comes back */
if(AT){ const look=()=>AT.check().then(r=>{ if(r.state==='updated'){ banner('New places downloaded'+(r.places?' ('+r.places+' in all)':'')+'. Tap here to load them.',false); $('#banner').onclick=()=>location.reload(); } },()=>{});
  setTimeout(look,5000); window.addEventListener('online',()=>{ if(Date.now()-AT.checked>36e5) look(); });
  document.addEventListener('visibilitychange',()=>{ if(!document.hidden&&Date.now()-AT.checked>6*36e5) look(); }); }
/* in the app: is a newer app out? (The owner, December 8, 2026: "I open the app and think I'm updated, and then I forget and I
   go out".) GitHub is asked shortly after the app starts, and again when the app is brought back after a quarter of an hour;
   the website never asks. A release's tag is app-<number> and the app's own version 0.1.<number>; a pull request's test
   build is tagged app-test-<number>, names its pull request in its title and calls itself 0.1.<number>-test<pull request>
   (.github/workflows/app.yml). An offer puts a box at the top (#appnew: what is out, this app's number, a button to the
   download, Later) and a line in Settings; no offer, no answer or a refusal shows nothing. Later is kept for the run of the
   app (sessionStorage, so a reload to load new places does not bring the box back) and holds for three hours for that
   build; a still newer build is offered at once.
   TEST BUILDS (the owner, the same night: "as long as it's clear I'm updating to a beta ... by the time I got to test, I'd
   updated again and that didn't have the changes from the beta version. And then I mistested it"). The rules:
   - A normal app is offered a test build only with "Offer test builds too" on (pref beta, off unless switched on), only
     for an open pull request that carries the label beta, and only when no normal release has a higher number. The box
     calls it a TEST build and says what it tries (the pull request's title).
   - An app that is a test build wears a tag (#apptest) and is never offered a normal app that lacks its changes while
     its pull request is open. It is offered: a newer build of the same pull request; the newest normal release once the
     pull request is merged AND that release holds the merge (GitHub's compare says so); the newest normal release once
     the pull request is closed without a merge. Each box says which of the three it is. */
const APPREL={api:'https://api.github.com/repos/Mrroot3r/Lost-and-Hidden-Atlas/',from:'https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/releases/',apk:'lost-hidden-atlas.apk',label:'beta',again:15*6e4,quiet:3*36e5,key:'atlas-appnew-later'};
const APPNEW={at:0,state:'',mine:'',pr:0,n:0,v:'',url:'',kind:'',title:'',pull:'',norm:'',normUrl:'',look:null};
function appVer(v){ const m=/^(\d+(?:\.\d+)*)\.(\d+)(?:-test(\d+))?$/.exec(String(v||'')); return m?{v:m[0],pre:m[1],n:+m[2],pr:+(m[3]||0)}:null; }
/* one release in GitHub's answer: a normal one, or a test build with its pull request; anything else is nothing */
function appRel(j){ const t=String(j&&j.tag_name||''), m=/^app-(test-)?(\d+)$/.exec(t); if(!m) return null;
  const f=(Array.isArray(j.assets)?j.assets:[]).find(x=>x&&x.name===APPREL.apk&&String(x.browser_download_url||'').indexOf(APPREL.from+'download/')===0), pr=m[1]?+((/pull request #(\d+)/.exec(String(j.name||''))||[])[1]||0):0;
  if(m[1]&&(!pr||!f)) return null;
  return {n:+m[2],test:!!m[1],pr:pr,sha:String(j.target_commitish||''),url:f?f.browser_download_url:APPREL.from+'download/'+t+'/'+APPREL.apk}; }
function appGh(path){ const ac=typeof AbortController==='function'?new AbortController():null, t=ac&&setTimeout(()=>ac.abort(),10000);
  return fetch(APPREL.api+path,{cache:'no-store',headers:{Accept:'application/vnd.github+json'},signal:ac?ac.signal:undefined}).then(r=>{ if(!r.ok) throw new Error('HTTP '+r.status); return r.json(); }).then(j=>{ clearTimeout(t); return j; },e=>{ clearTimeout(t); throw e; }); }
/* what, if anything, to offer this app: {kind,rel,title} for an offer; pull (open, merged, dropped) and norm (the newest normal release above this build) for the line in Settings */
function appNewAsk(me){ const top=a=>a.reduce((b,x)=>!b||x.n>b.n?x:b,null);
  if(!me.pr&&!pref('beta')) return appGh('releases/latest').then(j=>{ const r=appRel(j); if(!r||r.test) throw new Error('not an app release'); return r.n>me.n?{kind:'release',rel:r}:{}; });
  return appGh('releases?per_page=40').then(list=>{ if(!Array.isArray(list)) throw new Error('not a list of releases');
    const rels=list.map(appRel).filter(Boolean), R=top(rels.filter(x=>!x.test&&x.n>me.n)), plain=R?{kind:'release',rel:R}:{};
    if(!me.pr){ const T=rels.filter(x=>x.test&&x.n>me.n&&(!R||x.n>R.n)); if(!T.length) return plain;
      return appGh('issues?labels='+APPREL.label+'&state=open&per_page=30').then(a=>{ const ok={}; (Array.isArray(a)?a:[]).forEach(x=>{ if(x&&x.pull_request&&x.state==='open') ok[x.number]=String(x.title||''); });
        const t=top(T.filter(x=>x.pr in ok)); return t?{kind:'test',rel:t,title:ok[t.pr]}:plain; }); }
    return appGh('pulls/'+me.pr).then(q=>{ const o={title:String(q&&q.title||''),norm:R};
      if(q&&q.state==='open'){ o.pull='open'; const t=top(rels.filter(x=>x.test&&x.pr===me.pr&&x.n>me.n)); if(t){ o.kind='testnewer'; o.rel=t; } return o; }
      if(q&&q.merged){ o.pull='merged'; if(!R||!q.merge_commit_sha||!R.sha) return o;
        return appGh('compare/'+encodeURIComponent(q.merge_commit_sha)+'...'+encodeURIComponent(R.sha)).then(c=>{ if(c&&(c.status==='ahead'||c.status==='identical')){ o.kind='merged'; o.rel=R; } return o; }); }
      o.pull='dropped'; if(R){ o.kind='dropped'; o.rel=R; } return o; }); }); }
function appNewQuiet(){ try{ const q=JSON.parse(sessionStorage.getItem(APPREL.key)||'null'); return !!q&&q.n===APPNEW.n&&Date.now()-q.t<APPREL.quiet; }catch(e){ return false; } }
const APPSAY={release:['A newer app is out: {v}.','Update'],test:['A TEST build is out: {v}.{t}','Install the test'],testnewer:['A newer build of the test you are on is out: {v}.','Update the test'],
  merged:['The test you are on is now part of the normal app, {v}.','Update'],dropped:['The test you are on was dropped. The normal app is {v}.','Update']};
function appNewWords(){ const s=APPSAY[APPNEW.kind]||APPSAY.release; return s[0].replace('{v}',()=>APPNEW.v).replace('{t}',()=>APPNEW.title?' It tries: '+cut(APPNEW.title,80)+'.':''); }
function appNewGo(id){ const a=ext(APPNEW.url,(APPSAY[APPNEW.kind]||APPSAY.release)[1],'btn sm pri'); if(id) a.id=id; return a; }
function appNewBox(){ let b=$('#appnew'); if(!APPNEW.n||appNewQuiet()){ if(b) b.hidden=true; return; }
  if(!b){ b=el('div',{id:'appnew',role:'status'}); document.body.append(b); }
  b.replaceChildren(el('span',{class:'appnew-t',text:appNewWords()+' This one is '+APPNEW.mine+'.'}),appNewGo('appnew-go'),
    el('button',{class:'btn sm',id:'appnew-later',type:'button',onclick:()=>{ try{ sessionStorage.setItem(APPREL.key,JSON.stringify({n:APPNEW.n,t:Date.now()})); }catch(e){} b.hidden=true; }},'Later'));
  b.hidden=false; }
/* a test build says so, on every screen, connection or not */
function appTestTag(){ if(!APPNEW.pr||$('#apptest')) return; const m=appVer(APPNEW.mine); document.body.append(el('div',{id:'apptest',title:'This app is a test build, '+APPNEW.mine+', of pull request #'+APPNEW.pr,text:'TEST build '+(m?m.n:'')})); }
/* the line in Settings, under the app's own number */
function appNewSet(n){ n=n||$('#appnew-set'); if(!n) return; const A=APPNEW, st=A.state, out=[];
  if(A.pr){ out.push('This is a TEST build, '+A.mine+', of pull request #'+A.pr+(A.title?': '+cut(A.title,80):'')+'. ');
    if(st==='newer') out.push(appNewWords()+' ',appNewGo());
    else if(st==='failed') out.push('Could not ask GitHub about it (no connection, or GitHub did not answer).');
    else if(A.pull==='open'&&A.norm) out.push('The normal app '+A.norm+' is newer, but it does not have this test’s changes. Stay on the test until you have tried it. ',ext(A.normUrl,'Leave the test for '+A.norm));
    else if(A.pull==='open') out.push('It is the newest build of this test.');
    else if(A.pull==='merged') out.push('Its changes were merged. The normal app that has them is not out yet.');
    else if(A.pull==='dropped') out.push('The test was dropped. The next normal app will replace it.'); }
  else if(st==='newer') out.push(appNewWords()+' ',appNewGo());
  else if(st==='same') out.push('This is the newest app.');
  else if(st==='failed') out.push('Could not ask whether a newer app is out (no connection, or GitHub did not answer).');
  n.replaceChildren.apply(n,out); }
if(NATIVE){ APPNEW.look=()=>{ APPNEW.at=Date.now();
    return AT.call('status').then(st=>{ const me=appVer(st&&st.version); if(!me) return;      /* a build with no release number has nothing to compare */
      APPNEW.mine=me.v; APPNEW.pr=me.pr; appTestTag(); const ver=r=>me.pre+'.'+r.n+(r.test?'-test'+r.pr:'');
      return appNewAsk(me).then(o=>{ o=o||{}; const r=o.rel||null; APPNEW.kind=r?o.kind:''; APPNEW.pull=o.pull||''; if(o.title!==undefined) APPNEW.title=o.title; APPNEW.norm=o.norm?ver(o.norm):''; APPNEW.normUrl=o.norm?o.norm.url:'';
        if(r){ APPNEW.n=r.n; APPNEW.v=ver(r); APPNEW.url=r.url; APPNEW.state='newer'; dlog('appnew',APPNEW.kind+' '+APPNEW.v+', this is '+APPNEW.mine); }
        else{ APPNEW.n=0; APPNEW.state='same'; }
        appNewBox(); appNewSet(); }); }).catch(e=>{ if(APPNEW.state!=='newer') APPNEW.state='failed'; dlog('appnew','could not ask: '+(e&&e.message||e)); appNewSet(); }); };
  window.__atlasAppNew=()=>APPNEW;
  setTimeout(APPNEW.look,3000); window.addEventListener('online',()=>{ if(APPNEW.state===''||APPNEW.state==='failed') APPNEW.look(); });
  document.addEventListener('visibilitychange',()=>{ if(!document.hidden&&Date.now()-APPNEW.at>APPREL.again) APPNEW.look(); }); }
/* a link to a place, opened by the Android app (MainActivity.java hands over what follows the # of the link): open that place.
   Returns false while the places are not loaded yet or when nobody has that id, and the app asks again. */
window.atlasOpen=function(id){ try{ id=decodeURIComponent(String(id||'').replace(/^#/,'')); }catch(e){ id=String(id||''); } const s=id&&(byId(id)||byId(ALIAS[id])); if(!s) return false; select(s,true); return true; };
if(pref('sign')) sigInit().catch(()=>{});
dlog('start',(NATIVE?'the Android app':'the web page')+', screen '+innerWidth+' by '+innerHeight+', '+sites().length+' places, '+(U.logs||[]).length+' walk'+((U.logs||[]).length===1?'':'s')+', '+(U.custom||[]).length+' of my own'+((AT&&AT.dataV)?', data '+AT.dataV:''));
if(NATIVE) try{ AT.call('status').then(st=>dlog('phone',JSON.stringify(st).slice(0,380)),()=>{}); }catch(e){}
(function fromHash(){ const id=decodeURIComponent((location.hash||'').replace(/^#/,'')); const s=id&&(byId(id)||byId(ALIAS[id])); if(s) select(s,true); })();      /* a link to a replaced id opens the entry that replaced it */
window.addEventListener('hashchange',()=>{ const id=decodeURIComponent((location.hash||'').replace(/^#/,'')); const s=id&&(byId(id)||byId(ALIAS[id])); if(s&&(!sel||sel.id!==s.id)) select(s,true); });
})();
