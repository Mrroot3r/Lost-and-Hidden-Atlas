// The year a place dates from, as the app reads it from the place's dates (yearOf() in src/app.js). No browser, no network.
//   node tools/year_test.js        run it after changing yearOf(), then tools/places_test.js for the year filter itself
// 0: no year known. A negative number: the dates open "before 1900" or "by 1800", so only the latest year it can be is known;
// such a place answers "up to a year" and is in no range that has a first year. The full test run of December 25, 2026 found a
// store dated "before May 1906" listed under 1900 to 1915: a month stood between the word and the year, and it was read as 1906.
const fs=require('fs'), path=require('path');
const src=fs.readFileSync(path.join(__dirname,'..','src','app.js'),'utf8');
const i=src.indexOf('const YEAR=new Map();'), j=src.indexOf('function activeCount()');
let fails=0, n=0;
const ok=(name,cond,detail)=>{ n++; console.log((cond?'ok   ':'FAIL ')+name+(detail!==undefined&&!cond?'  ['+String(detail).slice(0,240)+']':'')); if(!cond) fails++; };
ok('yearOf() can be read out of app.js',i>0&&j>i);
const yearOf=new Function(src.slice(i,j)+'; return yearOf;')();
let k=0; const y=t=>yearOf({id:'p'+(k++),years:t});
const table=(name,rows)=>{ const bad=rows.filter(r=>y(r[0])!==r[1]).map(r=>JSON.stringify(r[0])+' gave '+y(r[0])+', not '+r[1]); ok(name,bad.length===0,bad.join('; ')); };
table('a plain year, a span, a decade and a century give the first year',[['1764',1764],['c. 1750–1924',1750],['1840s',1840],['18th century',1700],['1892; rebuilt 1921',1892]]);
table('dates that open with what ended the place give none',[['razed 1962',0],['flooded 1950s',0],['demolished 1971',0],['',0]]);
table('"before" a year is the year before at the latest, and "by" a year is that year',[['before 1900',-1899],['pre-1900',-1899],['by 1861; statue 1905',-1861],['before 1900–after 1946',-1899]]);
table('a month, or a month and a day, between the word and the year: that year at the latest',[['before May 1906; filling station by 1929',-1906],['by March 1935',-1935],['before March 3, 1911',-1911],['by Sept. 1888',-1888]]);
table('"about", "c." and "the" between the word and the year',[['by about 1877',-1877],['by c. 1850',-1850],['before about 1840',-1839],['before the 1920s',-1919],['before the 1850s; chapel 1857',-1849],['by the 1920s',-1929],['before the early 1890s',-1889]]);
table('opening "before" or "by" with no year to follow gives no year, whatever years come later',[['before the Revolution; restored after 1928',0],['before World War II; date not known',0],['before 1300',0]]);
table('a word that only begins with "by" is not that word',[['Byron 1890',1890],['bypass 1931',1931]]);
console.log(fails?fails+' FAILED':'year test: '+n+' checks passed'); process.exit(fails?1:0);
