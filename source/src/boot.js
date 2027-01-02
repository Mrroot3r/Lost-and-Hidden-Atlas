/* Start-up for the Android app. The website does not use this file.
   1. Picks the newest place data on the phone: the copy built into the app, or a newer one downloaded earlier.
   2. Starts the Atlas (app.js).
   3. Gives app.js three helpers through window.ATLAS: data refresh from the Atlas address, old survey maps that are
      fetched once and then kept, and calls to the phone's background field-log recorder. */
(function(){
'use strict';
var DEF='https://mrroot3r.github.io/Lost-and-Hidden-Atlas/';
function norm(u){ u=String(u||'').trim(); if(!/^https?:\/\/[^\s\/]+/i.test(u)) return ''; return u.replace(/[#?].*$/,'').replace(/index\.html$/i,'').replace(/\/*$/,'/'); }
var base=DEF; try{ base=norm(localStorage.getItem('atlas-base'))||DEF; }catch(e){}
var tag=document.getElementById('d-sites'), bundled={}; try{ bundled=JSON.parse(tag.textContent); }catch(e){}
var cap=window.Capacitor, native=!!(cap&&cap.isNativePlatform&&cap.isNativePlatform()&&cap.nativePromise);
var DATA='atlas-data', TOPO='atlas-topo', SITES='atlas-sites.json', urls={}, started=false;
var A=window.ATLAS={def:DEF,base:base,pb:bundled.pb||'',pbBuilt:bundled.pb||'',bundledV:bundled.v||'',dataV:bundled.v||'',fromCache:false,native:native,pending:'',checked:0};
function store(n){ return ('caches' in window)?caches.open(n):Promise.reject(new Error('no storage')); }
function get(u){ return fetch(u,{cache:'no-store'}).then(function(r){ if(!r.ok) throw new Error('http '+r.status); return r; }); }

/* the address the app reads places from; changing it takes effect at the next check */
A.setBase=function(u){ var n=norm(u); if(!n) return false; A.base=n; A.pending=''; try{ if(n===DEF) localStorage.removeItem('atlas-base'); else localStorage.setItem('atlas-base',n); }catch(e){} return true; };

/* calls into the phone: FieldLog.start, stop, points, status, share ... (see FieldLogPlugin.java) */
A.call=function(method,options){ return native?cap.nativePromise('FieldLog',method,options||{}):Promise.reject(new Error('This only works in the Android app.')); };

/* data/lines.json and data/leads.json: a downloaded copy if there is one, otherwise the copy built into the app.
   The historic pockets (data/pock/: an index, each state's discs in a file named with a stamp, and its detail in <state>.json), and the vanished places and old mines (data/vanished/, data/mines/: an index and one file per
   state, each named with a stamp of its content), that are in neither place are fetched from the Atlas address and kept.
   So is the leads' second file (data/leads/native-<stamp>.json), which the page asks for only when a reader switches it on.
   So are the places outside the Atlas's rule (data/off/<stamp>.json), built into the app with the data it was built with and fetched again with newer data.
   The stone-walls layer (data/walls.json and data/walls/<cell>.json) is always asked for at the Atlas address first. */
A.fetch=function(path){ var p=path.split('?')[0], pock=/^data\/(pock|vanished|mines|leads|dt|off|p)\//.test(p),      /* p: the write-ups of the places, 256 files each named with a stamp of its content (tools/make.py) */ walls=/^data\/(walls|photos\.json$)/.test(p);      /* and the photo details (data/photos.json), which are not built in either */
  function local(){ return fetch(p).then(function(r){ if(pock&&!r.ok) throw new Error('not built in'); return r; }); }
  function kept(){ return store(DATA).then(function(c){ return c.match(p); }).then(function(r){ if(!r) throw new Error('not kept'); return r; }); }
  function remote(){ return get(A.base+p).then(function(r){ return store(DATA).then(function(c){ return c.put(p,r.clone()); }).then(function(){ return r; },function(){ return r; }); }); }
  if(walls) return remote().catch(kept);        /* stone walls are not built into the app: the newest from the Atlas address, or the copy kept from last time when there is no signal */
  if(!pock) return A.fromCache?kept().catch(local):local();
  return (A.fromCache?kept().catch(local):local().catch(kept)).catch(remote); };

/* after new data arrives: fetch again the pocket detail of each state whose stamp changed, but only where this phone already
   has that state's detail (built into the app, or kept from a visit there). Any other state is fetched by A.fetch when the
   map is first zoomed in there; the discs' files carry their stamp in their name, so those never go stale. */
function pockSync(c,b,fresh){ if(!fresh) return Promise.resolve();
  return fresh.clone().json().then(function(nw){ return A.fetch('data/pock/index.json').then(function(r){ return r.ok?r.json():{}; }).catch(function(){ return {}; }).then(function(cur){
    var ks=Object.keys(nw.s||{}).filter(function(k){ return nw.s[k].h&&(!cur.s||!cur.s[k]||cur.s[k].h!==nw.s[k].h); }), i=0;
    function next(){ if(i>=ks.length) return null; var p='data/pock/'+ks[i++]+'.json';
      return Promise.all([c.match(p),fetch(p).then(function(r){ return r.ok; },function(){ return false; })]).then(function(have){ return (have[0]||have[1])?get(b+p).then(function(r){ return c.put(p,r); }):null; }).then(next,next); }
    return next(); }); }).catch(function(){}); }

/* one old survey map: fetched from the Atlas address the first time it is needed, then kept on the phone */
/* at: the address of the shelf that holds the picture (app.js, "The old maps' shelves"), or nothing for the Atlas's own topo/ folder.
   The picture is kept under the place and its stamp, wherever it came from. */
var topoWait={};      /* a picture being fetched: the map and the place page ask for the same one at the same moment, and it is fetched once */
A.topo=function(id,v,at){ var key=id+'?'+(v||''); if(urls[key]) return Promise.resolve(urls[key]); if(topoWait[key]) return topoWait[key];
  var remote=(at||A.base)+'topo/'+id+'.webp'+(v?'?'+v:''), k='https://atlas.invalid/topo/'+encodeURIComponent(id)+'?'+(v||'');
  var p=store(TOPO).then(function(c){ return c.match(k).then(function(hit){ return hit||get(remote).then(function(n){ return c.put(k,n.clone()).then(function(){ return n; },function(){ return n; }); }); }); })
    .then(function(r){ return r.blob(); }).then(function(b){ urls[key]=URL.createObjectURL(b); delete topoWait[key]; return urls[key]; },function(e){ delete topoWait[key]; throw e; });
  topoWait[key]=p; return p; };

/* The places come in two parts since January 2027: the page's own data, and their write-ups in data/p/ (tools/make.py). Newer
   data is taken only whole: every file of data/p/ that the new data names and that is neither built into the app nor kept from
   before is fetched and kept first, six at a time, and one failure gives the whole update up (the files already fetched stay
   and are not fetched again). Files that neither the data in use nor the new data names are thrown away. */
function partName(pb,i){ var b=('0'+i.toString(16)).slice(-2); return 'data/p/'+b+'-'+pb.substr(i*8,8)+'.json'; }
function partsSync(c,b,j){ var pb=j&&typeof j.pb==='string'&&j.pb.length===2048?j.pb:''; if(!pb) return Promise.resolve();
  var i=0, keep={}, cur=A.pb||'', built={}, own=String(A.pbBuilt||'').length===2048?A.pbBuilt:'';      /* own: the files built into the app, known from its own page's table, so none is read just to see that it is there */
  for(var n=0;n<256;n++){ keep[partName(pb,n)]=1; if(cur) keep[partName(cur,n)]=1; if(own) built[partName(own,n)]=1; }
  function next(){ if(i>=256) return null; var p=partName(pb,i++); if(built[p]) return Promise.resolve().then(next);
    return c.match(p).then(function(have){ return have?null:get(b+p).then(function(r){ return c.put(p,r); }); }).then(next); }
  return Promise.all([next(),next(),next(),next(),next(),next()]).then(function(){ return c.keys(); }).then(function(ks){
    return Promise.all(ks.map(function(k){ var p=new URL(k.url).pathname.replace(/^\//,''); return (/^data\/p\//.test(p)&&!keep[p])?c.delete(k):null; })); }); }

/* look for newer place data at the Atlas address; resolves {state:'same'|'updated'|'ready', v, places} or rejects when offline.
   The places are in a file beside the page since January 2, 2027, data/sites.js: one statement that puts their text, written as a
   string, into the page's d-sites block (tools/sitesjs.py). version.json says which way a site gives out its places (form) and
   the build's stamp (stamp); a site with another form is left alone, as if it had nothing newer, so an app never takes data
   it cannot read. (v and w, which older apps compare, are kept at '0' there for the same reason.) */
var FORM=3;
A.check=function(){ var b=A.base;
  return get(b+'version.json').then(function(r){ return r.json(); }).then(function(ver){ ver.v=(ver.form===FORM&&ver.stamp)?String(ver.stamp):'';
    A.checked=Date.now(); var out={state:'same',v:A.dataV,remote:ver.v};
    if(!ver.v||ver.v===A.dataV||!(ver.v>A.bundledV)) return out;
    if(ver.v===A.pending){ out.state='ready'; out.v=ver.v; return out; }
    return Promise.all([get(b+'data/sites.js?v='+encodeURIComponent(ver.v)).then(function(r){ return r.text(); }),get(b+'data/lines.json'),get(b+'data/leads.json'),get(b+'data/pock/index.json').then(function(r){ return r; },function(){ return null; }),get(b+'data/vanished/index.json').then(function(r){ return r; },function(){ return null; }),get(b+'data/mines/index.json').then(function(r){ return r; },function(){ return null; })]).then(function(rs){
      var m=null; try{ var t=rs[0], a=t.indexOf('='), z=t.lastIndexOf(';'); if(t.indexOf('document.getElementById("d-sites").textContent=')===0&&z>a) m=[t,JSON.parse(t.slice(a+1,z))]; }catch(e){}
      if(!m||typeof m[1]!=='string') throw new Error('That address does not hold an Atlas.');
      var j=JSON.parse(m[1]); if(!j||!j.sites||j.sites.length<50||j.v!==ver.v) throw new Error('The Atlas at that address is mid-update. Try again in a minute.');
      return store(DATA).then(function(c){ return partsSync(c,b,j).then(function(){ return pockSync(c,b,rs[3]); }).then(function(){ return c.put('data/lines.json',rs[1]); }).then(function(){ return c.put('data/leads.json',rs[2]); }).then(function(){ return rs[3]?c.put('data/pock/index.json',rs[3]):null; }).then(function(){ return rs[4]?c.put('data/vanished/index.json',rs[4]):null; }).then(function(){ return rs[5]?c.put('data/mines/index.json',rs[5]):null; })
        /* the places outside the Atlas's rule that go with this data (data/off/<stamp>.json): kept beside it, so the switch finds them without a signal; if they cannot be had now, A.fetch asks again when the switch is used */
        .then(function(){ var p=j.off&&j.off.h?'data/off/'+j.off.h+'.json':''; return p?get(b+p).then(function(r){ return c.put(p,r); }).then(null,function(){ return null; }):null; })
        .then(function(){ return c.put(SITES,new Response(m[1],{headers:{'content-type':'application/json'}})); }); })
        .then(function(){ A.pending=ver.v; out.state='updated'; out.v=ver.v; out.places=j.sites.length; return out; }); }); }); };

/* forget downloaded data and go back to what the app was built with */
A.reset=function(){ return store(DATA).then(function(c){ return c.delete(SITES); }).then(function(){ A.pending=''; }); };

function start(){ if(started) return; started=true; var s=document.createElement('script'); s.src='app.js'; document.body.appendChild(s); }
var guard=setTimeout(start,2500);
store(DATA).then(function(c){ return c.match(SITES); }).then(function(r){ return r?r.text():null; }).then(function(txt){
  if(!txt||started) return; var j=JSON.parse(txt);
  if(j&&j.sites&&j.v&&j.v>A.bundledV){ tag.textContent=txt; A.dataV=j.v; A.fromCache=true; A.pb=j.pb||''; }
}).catch(function(){}).then(function(){ clearTimeout(guard); start(); });
})();
