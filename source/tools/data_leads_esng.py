# December 6, 2026: four places from the leads queue (a scheduled leads session). Each began as a lead: a row in
# LEADS.md or a name heard in a video; the lead and the video are tips only. Every fact below comes from the sources
# linked on each place, read on this day: the HMdb text of the City of Lowell's marker and Clio (Ayer laboratory);
# the PhillyHistory blog and OCF Realty's history column (Manufacturers' Club); the Pomeroy Foundation's marker
# page, eriecanal.org and the Tug 44 canal pages (Lock 61); Wikipedia and the City of Chesapeake's park listing
# (Dismal Swamp Canal at Deep Creek).
from data_b import N
BATCH={'key':'leads_esng','label':'Leads settled December 6, 2026 (night)','added':'2026-12-06 23:59'}
HMAY='https://www.hmdb.org/m.asp?m=117899'
CLIO='https://theclio.com/tour/1100/5/reverse'
PHB='https://blog.phillyhistory.org/index.php/2016/01/the-audacious-cantilevered-disappearing-cornice'
OCF='https://www.ocfrealty.com/?p=1941330'
WGP='https://www.wgpfoundation.org/historic-markers/lock-61/'
ECO='https://www.eriecanal.org/MacedonPalmyra.html'
TUG='https://www.tug44.org/canal.history/erie-lock-61/'
WDS='https://en.wikipedia.org/wiki/Dismal_Swamp_Canal'
CHS='https://www.visitchesapeake.com/listing/deep-creek-lock-park/160/'
PLACES=[
N('ayer-laboratory-lowell','J. C. Ayer & Company Laboratory','Lowell','nshore','industry','standing',42.64470,-71.31190,'site','view','walk','',
  '1859–1917',
  'J. C. Ayer & Company, founded in the 1840s, was one of Lowell\'s largest patent-medicine makers, selling to the whole country and spending heavily on advertising; at its peak Ayer\'s Almanac went out in more than 25 million copies a year in 21 languages. The company had its headquarters and laboratory in this Italianate building, with a second one behind it on Middle Street, from 1859 until 1917. In 1871 alone the laboratory employed 150 people. Later tenants were a Studebaker car dealer, union offices and an electrical supply firm, and in 2004 the upper floors were made into homes.',
  look='The Italianate block on Market Street at Palmer Street, with the city\'s 2016 marker in front of it. The upper floors are flats.',
  hook='Where America\'s best-selling patent medicines were mixed.',
  accn='Privately owned, with homes upstairs. Look from Market Street and Palmer Street in downtown Lowell; the marker is on the sidewalk.',
  links=[['HMdb: J.C. Ayer & Company Laboratory (City of Lowell and Lowell Historic Board marker, 2016)',HMAY],['Clio: J.C. Ayer & Company Laboratory',CLIO]],
  brick='?'),
N('manufacturers-club-philadelphia','Manufacturers\' Club building','Philadelphia','pae','civic','standing',39.94963,-75.16470,'site','view','walk','',
  'c. 1912',
  'The Manufacturers\' Club began with the city\'s textile makers and by 1912 had 1,800 members from every industry. It bought the site of the old Hotel Bellevue at the northwest corner of Broad and Walnut, pulled down after the hotel merged into the Bellevue-Stratford across Walnut Street, and after a competition the architects Simon and Bassett, with the builders Irwin & Leighton, put up a ten-storey steel-framed clubhouse in the Italian Renaissance manner, faced in Green River limestone. It held a mahogany lobby, a library, an auditorium for 1,200, guest rooms and a banquet hall on the eighth floor. The huge cornice, one of the biggest in the city, was later taken off. The club moved out to Fort Washington in 1925 (it became the Manufacturers\' Golf Club), and the upper floors became offices and condominiums.',
  look='A tall limestone building on South Broad Street at Walnut, next to the Union League, with paired Corinthian columns at the old entrance and carved winged figures and heraldry on the corners. The cornice is gone, so the top stops flat. Shops on the ground floor.',
  hook='A manufacturers\' palace on Broad Street that lost its giant cornice.',
  accn='Private offices and homes above shops. Look from Broad and Walnut streets in Center City.',
  links=[['PhillyHistory Blog: The Audacious, Cantilevered, Disappearing Cornice',PHB],['OCF Realty: Delorean Time Machine, Banana Republic on Broad Street (2012)',OCF]],
  arch='Simon & Bassett',builder='Irwin & Leighton',archw='PhillyHistory Blog: the club signed on Simon and Bassett and builders Irwin & Leighton after a competition',
  brick='no'),
N('erie-canal-lock-61-macedon','Enlarged Erie Canal Lock 61 (Upper Macedon Lock)','Macedon','cny','canal','ruins',43.07192,-77.29939,'site','view','drive','',
  '1842–1918',
  'The Upper Macedon double lock was finished in 1842, when the Erie Canal was being enlarged for bigger boats; with Lock 60 a mile east it lifted boats of up to 240 tons where the first canal had taken 30. When the Barge Canal was finished in 1918 its Lock 30 took over, just to the north across the road, and old Lock 61 was kept as a spillway for it. It is not otherwise kept up. West of the lock and Route 31F/350 an untouched stretch of the enlarged canal survives.',
  look='Very little shows: the stone lock lies a few feet behind the roadside marker, hidden by trees and brush, with a building and water gates set across it and a strong flow of water rushing through. One writer thought the south chamber lies under a factory parking lot.',
  hook='An 1842 double lock that still carries the canal\'s overflow.',
  accn='Not kept as a park and owner not confirmed. The Town of Macedon\'s marker is on the shoulder of Route 350 just north of Route 31; look from the road and do not go past the gates. Lock 30 of the working canal is across the road.',
  links=[['William G. Pomeroy Foundation: Lock 61 marker',WGP],['eriecanal.org: Traces of the Erie Canal in Macedon and Palmyra',ECO],['The Travels of Tug 44: Erie Lock 61',TUG]],
  brick='?'),
N('dismal-swamp-canal-deep-creek','Dismal Swamp Canal at Deep Creek Lock','Chesapeake','va','canal','standing',36.74640,-76.33970,'site','public','walk','',
  '1805',
  'The Dismal Swamp Canal took about twelve years to dig through the swamp and opened in 1805, the oldest man-made canal in the United States still working; 22 miles long, it linked the Elizabeth River at Deep Creek with the sounds of North Carolina, which had no other good way to market. It is on the National Register and is a National Historic Civil Engineering Landmark. Here at its northern end the Army Corps of Engineers\' lock holds the fresh water of the canal apart from the salt water of Deep Creek. The city\'s Deep Creek Lock Park, 25 wooded acres, is named for it.',
  look='The lock and the start of the canal, watched from an observation tower in the park; foot trails and a raised walkway cross a tidal marsh.',
  hook='The oldest working man-made canal in the country, seen from its first lock.',
  accn='The lock is the Army Corps of Engineers\' and the park around it the city\'s (the city\'s park page): Deep Creek Lock Park, City of Chesapeake, 300 Luray Street, with foot trails, picnic shelters, a canoe put-in and an observation tower over the locks. Park in the lot off Luray Street. Fishing needs a licence. Hours were not on the page read.',
  links=[['Wikipedia: Dismal Swamp Canal',WDS],['City of Chesapeake (Visit Chesapeake): Deep Creek Lock Park',CHS]],
  th=[36.74594,-76.34134],thn='Deep Creek Lock Park lot, Luray Street',
  brick='no',bcol='none'),
]
PIN_NOTES={
 'ayer-laboratory-lowell':'Between the HMdb marker position (Market and Palmer streets) and Clio\'s point for 167-189 Market Street, about 30 m apart; looked at on the aerial.',
 'manufacturers-club-philadelphia':'Philadelphia Public Art gives 39.9495, -75.164525 for the carvings, which falls in the Broad and Walnut crossing; moved about 23 m onto the building at the northwest corner, between the Union League to the north and the old Stock Exchange at 1409-1411 Walnut to the west, read off the leaf-off aerial.',
 'erie-canal-lock-61-macedon':'The Pomeroy Foundation\'s position of its Lock 61 marker on Route 350; the lock is a few feet behind it (Tug 44). Looked at on the aerial.',
 'dismal-swamp-canal-deep-creek':'Between the two lock gates OpenStreetMap maps at Deep Creek; looked at on the aerial. The trailhead is a mapped lot in Deep Creek Lock Park.',
}
