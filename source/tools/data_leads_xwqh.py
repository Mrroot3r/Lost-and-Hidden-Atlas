# Leads queue, December 9, 2026: places from the leads list and video names, each from sources read for it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_xwqh','label':'Leads: a Key West tower, a Seattle printer\'s block, a Lincoln club, a B&O viaduct, a Roswell mill ruin','added':'2026-12-09 00:52'}

NRIS='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[

N('west-martello-tower-key-west','West Martello Tower (Key West Garden Club)','Key West','fl','fort','ruins',24.54732,-81.78611,'site','open','walk','forts','1861–1866',
  'A brick Civil War fort on the south shore of Key West, built as an outlying support for Fort Zachary Taylor. It had a central tower, a casemated wall on the landward side and casemate batteries facing the sea, but only one tier of those was built and no guns were mounted; work stopped in November 1866, by when it was already out of date. Later concrete gun emplacements were built on the seaward casemates, parts of the central tower were pulled down, and the exposed brick decayed. The Key West Garden Club has kept a garden in the ruins since before its Register listing in 1976.',
  'The broken brick walls of the fort, with small vaulted casemates in the landward wall that the garden club uses for displays, and an inner courtyard in what was the dry moat, planted as a tropical garden. The way in is through a breach in the outer wall (Register form, 1976).',
  'A Civil War fort that never fired a shot, now a garden by the sea.',
  'Owned by Monroe County (Register form) and kept by volunteers of the Key West Garden Club, whose own page says it is open to the public daily, 9:30 a.m. to 5 p.m. The tower is on Atlantic Boulevard at Higgs Beach, between Reynolds and White Streets. Parking not checked.',
  [W('West Martello Tower'),['National Register record 76000602',NRIS+'76000602'],['Key West Garden Club','https://keywestgardenclub.com/']],
  arch='Joseph G. Totten',archw='National Register record 76000602 names Brig. Gen. Joseph G. Totten as architect',
  brick='?',hours='Daily 9:30 a.m. to 5 p.m.'),

N('lowman-and-hanford-building-seattle','Lowman and Hanford Building','Seattle','wa','civic','standing',47.60246,-122.33374,'site','view','walk','','1892–1902',
  'A seven-storey office block on Pioneer Place, built for the Lowman and Hanford Stationery and Printing Company, which James Lowman and Clarence Hanford ran in Pioneer Square from 1885. After the fire of 1889 the firm built twice: a printing plant it moved into in 1890, and this building, designed by Emil DeNeuf as four storeys and finished at the end of 1892, with three more storeys added by 1902. The district Register form gives those dates; the Pacific Coast Architecture Database lists 616 First Avenue as the firm\'s second building, of 1890, so the dates are not settled.',
  'The First Avenue front of orange-beige pressed brick, with a storefront under a long sign reading "Lowman and Hanford", four tall bays topped by round arches, and piers with ornamental capitals (district Register form). It is the only street front. Interior not checked.',
  'A printer\'s block on the square where Seattle burned.',
  'A private building at 616 First Avenue, on Pioneer Place in the Pioneer Square–Skid Road Historic District. Seen from the street and the square; no public access to the interior was found.',
  [['National Register form: Pioneer Square–Skid Road Historic District (updated)','https://npgallery.nps.gov/pdfhost/docs/nrhp/text/70000086.PDF'],
   ['Pacific Coast Architecture Database: Lowman and Hanford building no. 2','https://pcad.lib.washington.edu/building/6148'],
   ['Seattle Now & Then: Lowman and Hanford','https://pauldorpat.com/archivepage/seattle-now-then-lowman-and-hanford']],
  conf='mixed',arch='Emil DeNeuf',archw='Pioneer Square–Skid Road district Register form, entry for 616 1st Ave: architect Emil DeNeuf',
  brick='no',bcol='buff',hours=''),

N('lincoln-commercial-club-building','Lincoln Commercial Club Building','Lincoln','ne','civic','standing',40.81479,-96.70506,'site','view','walk','','1911–1913',
  'The clubhouse of the Lincoln Commercial Club, the city\'s business association, formed in 1894. The site at 11th and P Streets was chosen in 1910, Berlinghof and Davis drew the design, a $72,000 building contract was let in March 1911, and the club dedicated the building in April 1913, with nearly 1,500 members. The club became the Lincoln Chamber of Commerce in 1920 and stayed into the 1950s. A mid-century remodelling took off the cornice and a balcony and blocked the arched dining-room windows; work from the late 1980s reopened the arches and storefronts, and the ballroom and a new cornice have since been restored.',
  'The five tall arched windows of the old dining room, about 20 feet high and nearly 70 by 100 feet inside, whose coffered ceiling has large plaster rosettes and a cornice studded with light bulbs (Lincoln Today, 2022). Interior seen only at events; opening times not checked.',
  'A booster club\'s palace, stripped and then put back.',
  'Private building at 11th and P Streets, downtown Lincoln. Seen from the street. The pin is the address 1128 P Street from an address lookup; the corner it stands on was not confirmed in a source.',
  [['Lincoln Today: "Lincoln Commercial Club" – What Was (and Is) It?','https://www.lincolntoday.co/?p=1643']],
  conf='mixed',arch='Berlinghof and Davis',archw='Lincoln Today, 2022: "Berlinghof & Davis, architects" of the 1910 design',
  brick='?',hours=''),

N('bloomington-viaduct-md','Bloomington Viaduct','Bloomington','md','rail','standing',39.47722,-79.06806,'site','view','drive','','1851; 1916',
  'A sandstone railway bridge of three round arches, each 56 feet across, built by the Baltimore and Ohio Railroad in 1851 to carry its main line west from Cumberland over the North Branch of the Potomac into what is now West Virginia. In 1864 McNeill\'s Rangers took Bloomington and a train of Union troops and were getting ready to blow up the bridge when reinforcements came; the marks of the attempt showed on its south face until 1916, when a reinforced-concrete bridge of the same shape was built against that side to carry two more tracks. It is the only such masonry arch bridge in Garrett County, the Register form says.',
  'The three stone arches on the upstream (north) face; the 1916 concrete copy hides the south face.',
  'A B&O stone bridge that Confederate raiders nearly blew up.',
  'Owned and used by CSX Transportation on a busy main line: stay off the tracks and the bridge. The Register record places it on the Potomac just south of Maryland Route 135 at Bloomington; a viewing spot from a public road was not confirmed.',
  [W('Bloomington Viaduct'),['National Register record 76000996',NRIS+'76000996']],
  builder='Baltimore and Ohio Railroad',archw='National Register record 76000996 and form: built by the Baltimore and Ohio Railroad Company in 1851',
  brick='no',bcol='none',hours=''),

N('ivy-mill-ruins-roswell','Ivy Mill ruins','Roswell','ga','industry','ruins',34.00679,-84.34502,'area','public','walk','burned','',
  'The Ivy Woolen Mill was set up by Thomas Edward King and James Roswell King, sons of Barrington King, at the mouth of Vickery Creek (Big Creek) on the Chattahoochee, as part of the Roswell mills. It made wool cloth for Confederate uniforms, the "Roswell Grey". When Union troops came in July 1864 the mill was flying a French flag, its French superintendent claiming neutrality; it was burned to the ground with the two cotton mills on July 6 (marker of the Georgia Civil War Commission).',
  'A couple of stone walls of the mill near the mouth of Big Creek, best seen in winter when the leaves are down (National Park Service). A sign on the boardwalk from the park tells the mill\'s story.',
  'The mill that flew a French flag to save itself, and burned anyway.',
  'In the Vickery Creek unit of the Chattahoochee River National Recreation Area (National Park Service), next to the City of Roswell\'s Riverside Park at 575 Riverside Road. The pin is the park\'s lot; a boardwalk runs west from the park to a view of the walls. Stay on the boardwalk. Hours not checked.',
  [['NPS: Ivy Mill ruins','https://www.nps.gov/places/ivy-mill-ruins-place.htm'],
   ['HMdb: The Roswell mills marker','https://www.hmdb.org/m.asp?m=284173'],
   ['National Parks Planner: Vickery Creek historic ruins','https://npplan.com/parks-by-state/georgia/at-a-glance-chattahoochee-river-national-recreation-area/park-units-chattahoochee-river-national-recreation-area/vickery-creek-chattahoochee-river-national-recreation-area/historic-ruins-vickery-creek-unit-of-the-crnra/']],
  conf='mixed',th=[34.00679,-84.34502],thn='Riverside Park lot, 575 Riverside Road',
  brick='no',bcol='none',hours=''),
]

PIN_NOTES={
 'west-martello-tower-key-west':'Coordinate from the Wikipedia article, which fell on the beach edge; moved about 40 m north onto the tree-covered fort seen on the aerial.',
 'lowman-and-hanford-building-seattle':'Address lookup of 616 1st Ave, Seattle; on the aerial it falls on a block of tall buildings on the west side of Pioneer Place, and the building itself was not picked out.',
 'lincoln-commercial-club-building':'Address lookup of 1128 P St, Lincoln; the pin falls on P Street by the 11th Street corner on the aerial, and which corner building is the club was not settled.',
 'bloomington-viaduct-md':'Coordinate from the Wikipedia article; on the aerial it is on the river just upstream of the railway crossing, which is the viaduct.',
 'ivy-mill-ruins-roswell':'The Riverside Park lot (OpenStreetMap); the ruins are west of it near the mouth of Big Creek.',
}
