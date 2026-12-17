# Johnstown and Fulton County, New York (outside Gloversville): National Register listings and old buildings the Atlas
# did not yet have. Johnstown: the 1816 Benjamin Chamberlain House, the 1912-13 post office, Union Hall (1798 tavern),
# James Burk's Inn and the Elizabeth Cady Stanton markers. Northampton: the 1920 Sacandaga Park railroad station.
# Bleecker: the 1873 District No. 3 school. Caroga: the Wheelerville tannery site with its barn (the Nick Stoner Inn) and
# Vrooman's Hotel. Town of Johnstown: the Peck's Park schoolhouse. Ephratah: Saltsman's Hotel.
# Read from Wikipedia, the National Register records, the state's draft nomination for the Bleecker school, HMdb marker
# pages, the Pomeroy Foundation's marker pages, 44lakes.com (Fulton County tourism), the Town of Caroga's 2026 history
# summary, the Caroga Historical Museum, the Adirondack Explorer, carogalake.com, peckslake.com and saltsmans.com.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def HM(n, t): return ['Historical Marker Database: ' + t, 'https://www.hmdb.org/m.asp?m=' + n]

CAROGA = ['Town of Caroga: summary history (draft, July 2026)', 'https://townofcaroga.com/comprehensive_plan/summary-history_draft_07-18-2026.pdf']

BATCH={'key':'jfult_klov','label':'Johnstown and Fulton County, New York','added':'2026-12-17 15:49'}

PLACES=[
N('chamberlain-house-johnstown','Benjamin Chamberlain House','Johnstown','mohawk','landmark','standing',43.00425,-74.37227,'exact','view','drive','','1816',
  'A Federal-period brick house built in 1816 at the corner of South Market and Clinton Streets, two and a half stories under a gable roof, three bays by four, with a long two-story rear wing of four bays. Inside it has a side-hall plan. It was listed on the National Register in 1999 for its architecture.',
  look='The front is a blind arcade: brick arches carried on brick pilasters, with stepped parapets on the gable ends. Interior not checked.',
  hook='An 1816 house whose front is a row of brick arches.',
  accn='A private house at 100 South Market Street, at the corner of Clinton Street. Look from the sidewalk.',
  links=[W('Benjamin Chamberlain House'), NR('99000989','Chamberlain, Benjamin, House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('johnstown-post-office-ny','Johnstown post office (US Post Office)','Johnstown','mohawk','civic','standing',43.00711,-74.37391,'exact','open','drive','','1912–1913',
  'A Classical Revival post office designed in the office of James Knox Taylor, Supervising Architect of the Treasury, and built in 1912 and 1913 (the Register record gives 1912 and 1914 as its years). It was enlarged in 1965 and 1966 and is still the city\'s post office.',
  look='The first part is a one-story limestone building, five bays by seven, on a granite foundation, with a portico of four Doric columns carrying an entablature and tall round-arched windows. The 1965–66 addition is at the back. The lobby is open in post office hours; interior not checked.',
  hook='',
  accn='A working United States Postal Service post office at 14 North William Street, across from the courthouse. Post office hours were not checked. Street parking.',
  links=[W('United States Post Office (Johnstown, New York)'), NR('88002337','US Post Office--Johnstown')],
  conf='mixed', th=None, thn=None, brick='?', hours='?',
  arch='James Knox Taylor', archw='National Register record (Taylor, James Knox; US Treasury Department) and Wikipedia'),

N('union-hall-johnstown','Union Hall','Johnstown','mohawk','hotel','standing',43.00656,-74.36699,'exact','open','drive','hotels','1798',
  'A tavern built in 1798 by Captain Jean Baptiste Vaumane de Fon Claire, who had been an officer in the French army under Louis XVI, and a haunt of the frontiersman Nick Stoner; the state put up a marker for it in 1935. The county tourism page says Joseph Bonaparte, Napoleon\'s brother, came often to race horses in Johnstown, and that the building still serves its first purpose.',
  look='The old tavern, now the Union Hall Inn restaurant, on Union Place, between East Main and East State Streets. The 1935 state marker stands outside. Interior not checked.',
  hook='A 1798 tavern built by one of Louis XVI\'s officers, still serving dinner.',
  accn='A privately run restaurant at 2 Union Place. Open to customers; hours were not read from the restaurant\'s own page (a state tourism listing says lunch and dinner Tuesday to Saturday).',
  links=[HM('49975','Union Hall'), ['44 Lakes (Fulton County tourism): Union Hall','https://44lakes.com/?p=18724']],
  conf=None, th=None, thn=None, brick='?', hours='?',
  builder='Jean Baptiste Vaumane de Fon Claire', archw='State marker (1935): erected 1798 by Capt. Jean Batiste Vaumane de Fon Claire; the county tourism page spells him Jean Baptiste Vaumane de Fon Clair'),

N('james-burk-inn-johnstown','James Burk\'s Inn (Younglove house)','Johnstown','mohawk','hotel','standing',43.00253,-74.37376,'site','view','drive','hotels','1765 or about 1796; moved about 1788',
  'The county tourism page says this house was built in 1765 for Sir William Johnson\'s surveyor Robert Pickens at 5 South William Street, one of the first ten houses Johnson put up (a belief, it says), and was moved here in 1788 to make room for another tavern. It was James Burk\'s inn until 1812, then the home of the bootmaker Isaiah Younglove and his family until the 1920s; a 1920s booklet of the Knox Gelatine company instead calls the Younglove homestead the former Black Horse tavern, built about 1796. The Johnstown D.A.R. bought it in 1925 for its chapter house, and the Johnstown Historical Society has owned it since 2014.',
  look='A small house on the corner of South William and Montgomery Streets whose lean-to, the tourism page says, was the bootmaker\'s shop, and the 1936 state marker: "Moved here about 1788. Lot formerly Sir Wm Johnson\'s. Village called John\'s Town. Younglove home 1812–1926. D.A.R. Chapter House 1926." The D.A.R. assembly room is still used for meetings and events. Interior not checked.',
  hook='Perhaps one of Sir William Johnson\'s first houses, moved here in 1788.',
  accn='Owned by the Johnstown Historical Society, 200 South William Street; it opens for the society\'s events (contact the society; no opening hours were found). Look from the street otherwise.',
  links=[HM('76652','James Burk\'s Inn'), ['44 Lakes (Fulton County tourism): James Burk Inn','https://44lakes.com/?p=39615'], ['Fulton County NYGenWeb: Johnstown (1920s Knox Gelatine booklet)','https://fulton.nygenweb.net/Turnpike/Johnstown.html']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('stanton-birthplace-johnstown','Elizabeth Cady Stanton\'s birthplace and her father\'s law office','Johnstown','mohawk','curio','marker',43.00653,-74.37263,'site','view','walk','','1815',
  'Elizabeth Cady Stanton, who led the fight for women\'s rights, was born in 1815 in the Cady home that stood on this corner; a bank stands there now, and a state and D.A.R. marker of 1937, rededicated in 1975, is fixed to it. A Pomeroy Foundation marker of 2017 a short way west says her father, Daniel Cady, practised law here, and that the complaints of his women clients set her on her fight; in 1854 she read him her speech to the legislature in his Johnstown office.',
  look='The 1937 marker on a stone pilaster of the bank at 51 West Main Street, facing North Market Street, and the 2017 marker at 218 Route 67. The county tourism page says the bank holds a tribute and objects of hers, sponsored by the Elizabeth Cady Stanton Hometown Association. The Cady house itself is gone.',
  hook='Where Elizabeth Cady Stanton was born and first heard what the law did to women.',
  accn='The markers are on privately owned bank and office buildings, seen from the public sidewalks at Main and Market Streets downtown; the inside of the bank is open in banking hours (not checked). HMdb calls the bank a Bank of America, the tourism page Berkshire Bank.',
  links=[HM('59062','Elizabeth Cady Stanton'), ['Pomeroy Foundation: Suffrage Pioneer','https://wgpfoundation.org/historic-markers/suffrage-pioneer'], ['44 Lakes: Elizabeth Cady Stanton cell phone tour','https://www.44lakes.com/?p=30551']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('sacandaga-railroad-station','Sacandaga Railroad Station','Northampton','adk','rail','standing',43.21727,-74.18563,'exact','view','drive','stations','1920',
  'Built in 1920 by the Fonda, Johnstown and Gloversville Railroad to serve Sacandaga Park, the railroad\'s resort on the Sacandaga River. In the 1950s it was turned into a stable. Wikipedia calls it a rare non-residential building left from the park\'s heyday; it was listed on the National Register in 2003.',
  look='A long one-story wooden station, 125 by 30 feet, under a hipped roof with small louvered dormers, broad eaves and exposed rafter ends, in the Shingle Style, on a concrete slab. Interior not checked.',
  hook='The last station of the railroad\'s lakeside amusement resort.',
  accn='At 136 McKinley Avenue in Sacandaga Park, town of Northampton. Owner not checked; treat it as private and look from the road.',
  links=[W('Sacandaga Railroad Station'), NR('03000094','Sacandaga Railroad Station')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  apart='sacandaga-park: the station is a separate listed building at the edge of the old resort ground'),

N('bleecker-district-3-school','Bleecker District No. 3 School (the Old School Museum)','Bleecker','adk','civic','standing',43.12041,-74.36631,'exact','open','drive','','1873',
  'The town\'s common school district No. 3 built this one-room school in 1873, for $917.57, replacing one of 1853; it was called the Factory or Tannery School after the tannery and sawmill round it. It taught the children of Bleecker until August 1956, when the district voted 27 to 12 to close it, the last of the town\'s six district schools, and was sold in 1969 for $50 to the district clerk, Frances Brink. It became the Old School Museum in 1993 and is on the National Register.',
  look='A white clapboarded one-story schoolhouse on a fieldstone foundation, with a woodshed and privy ell (the girls\' two-hole privy is still inside). The classroom keeps its hardwood floor, beaded wainscot, chalkboards, globe lights, desks, books and pianos. A Pomeroy Foundation marker of 2014 stands in front.',
  hook='A one-room school with its desks, pianos and two-hole privy still in place.',
  accn='The Old School Museum, privately owned, at 112 Lily Lake Road. The draft Register nomination names a Christmas open house and an ice cream social; no regular hours were found. Look from the road otherwise.',
  links=[['New York State: draft Register nomination, Bleecker District No. 3 School','https://www.parks.ny.gov/documents/shpo/national-register/BleeckerDistrictNo3SchoolBleeckerFultonCo.pdf'], ['Pomeroy Foundation: District No. 3','https://wgpfoundation.org/historic-markers/district-no-3']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='?'),

N('wheelerville-tannery-caroga','Wheelerville tannery site and the Nick Stoner Inn','Caroga','adk','industry','traces',43.15728,-74.48707,'site','view','drive','','1865–1888',
  'William Claflin and Jonathan Wheeler bought the land in 1865 and built a hemlock-bark tannery here; the Caroga museum says it turned out 8,000 hides a month, the largest in the state, and with its sawmills employed 150 people. Claflin closed it in 1888, when the hemlock ran short. Its company store became the clubhouse and town hall of the Nick Stoner golf course, begun in the 1920s, and burned in 2020; the big barn built for the tannery\'s horses and oxen is the Nick Stoner Inn.',
  look='The old tannery barn, now the Nick Stoner Inn, overlooking the golf course; the Town of Caroga\'s marker "Site of Wheelerville Tannery" on Route 29A; and, the Adirondack Explorer says, overgrown troughs in the woods near the golf course. A 1929 statue of Nick Stoner by Joseph Polia stands at the course.',
  hook='The largest tannery in the state, now a golf course with the oxen barn turned into a restaurant.',
  accn='The Nick Stoner Inn is a privately owned restaurant and bar at 1810 State Highway 10 (the Ward family); the golf course is the town\'s. The troughs\' exact place and owner were not found: do not go looking on private ground. Restaurant hours not checked.',
  links=[HM('136983','Site of Wheelerville Tannery'), ['Caroga Historical Museum: William Claflin','https://www.carogamuseum.org/?p=758'], ['Adirondack Explorer: leather-making and tourism in Caroga Lake','https://adirondackexplorer.org/?p=304626'], CAROGA, ['carogalake.com: History of Caroga Lake','https://carogalake.com/caroga-lake-history.html']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('vroomans-hotel-caroga','Vrooman\'s Hotel','Caroga','adk','hotel','standing',43.14171,-74.48803,'site','open','drive','hotels','1907',
  'Ed Vrooman, whose Lake View House of the late 1890s burned in 1904, made Nate Oathout\'s farmhouse on the shore of Caroga Lake into a hotel in 1907. The town\'s 2026 history calls it a restaurant and bar since 1908 and "Caroga\'s oldest commercial gathering place."',
  look='The old farmhouse-turned-hotel on the shore, still a restaurant and bar. Interior not checked.',
  hook='',
  accn='A privately run restaurant and bar on Caroga Lake; hours not checked.',
  links=[CAROGA, ['carogalake.com: History of Caroga Lake','https://carogalake.com/caroga-lake-history.html']],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('pecks-park-schoolhouse-johnstown','Peck\'s Park schoolhouse','Town of Johnstown','mohawk','civic','standing',43.0951,-74.43181,'site','open','drive','','late 1850s–1959',
  'John Peck, who ran a tannery and a sawmill at Peck\'s Lake, built this one-room school for his own children and his workers\' (peckslake.com says probably in the late 1850s, and that he kept it up for 25 years). Electricity came in 1938 and classes went on until 1959; the Peck family kept the desks and furnishings, and in 1995 gave the use of the building to the Peck\'s Park Historical Society, which restored it.',
  look='A small schoolhouse, yellow at first and now red, with its old desks inside. peckslake.com says the stone foundations of Peck\'s tannery are well preserved half a mile downstream of the lake\'s outlet, and that bits of the mule railroad used to build the 1910–11 earthen dam can still be seen; neither was located here.',
  hook='',
  accn='The Peck\'s Park Historical Society museum at 104 Peck\'s Lake Road; voluntary contribution. The county tourism page gives June to September, Wednesdays and Saturdays 1 to 4 p.m.; not read from the society\'s own page.',
  links=[['44 Lakes (Fulton County tourism): Peck\'s Park Historical Society and Museum','https://www.44lakes.com/things_to_do/pecks-park-historical-society-and-museum/'], ['peckslake.com: Peck\'s Lake history','https://peckslake.com/?p=2442']],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('saltsmans-hotel-ephratah','Saltsman\'s Hotel','Ephratah','mohawk','hotel','standing',43.0009,-74.54258,'site','view','drive','hotels','early 1800s; Apollo Hall 1813',
  'Peter Schram kept a tavern here in the early 1800s, on the stage road from Johnstown to Canajoharie and Little Falls, and built Apollo Hall, its ballroom, in 1813. The Saltsman family ran it for five generations, as a hotel until before the Second World War and as a restaurant after; Franklin Roosevelt, Nelson Rockefeller, Owen D. Young and Helen Thomas were guests. Jim and Tammie Subik bought it from Raymond Saltsman Jr. in 1979.',
  look='The old hotel at the crossing of Routes 10 and 67, with a marker: "Built by Peter Schram, in early 1800. Established as the Apollo Ballroom." Inside, the owners\' page says, are photographs of its heyday and much taxidermy, among them a raccoon holding the toothpicks in the bar.',
  hook='A stagecoach tavern where FDR dined, with a raccoon guarding the toothpicks.',
  accn='Privately owned; its own website (undated) says "temporarily closed" and that the property is for sale. Look from the road.',
  links=[['Saltsman\'s Hotel: history','https://saltsmans.com/history.htm'], ['44 Lakes: Saltsman\'s Hotel marker','https://www.44lakes.com/?p=30024']],
  conf=None, th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'chamberlain-house-johnstown':'OpenStreetMap building at 100 South Market Street (nom.py), 45 m from the Wikipedia point; the leaf-off aerial shows it on the corner house.',
 'johnstown-post-office-ny':'ArcGIS address point for 14 North William Street (PointAddress); the aerial shows it on the square building on North William Street. Wikipedia gives 43.00722, -74.37417.',
 'union-hall-johnstown':'OpenStreetMap point of the Union Hall restaurant, 2 Union Place (nom.py), on the building at the point where the two streets meet on the leaf-off aerial; the 1935 marker is at 43.00638, -74.36730.',
 'james-burk-inn-johnstown':'OpenStreetMap building at 200 South William Street (nom.py); the leaf-off aerial shows it at the street corner but does not settle which house it is, so precision is site. The 1936 marker is at 43.00293, -74.37408.',
 'stanton-birthplace-johnstown':'ArcGIS address point for 51 West Main Street, the bank that carries the 1937 marker; the pin is the HMdb marker point (43.00653, -74.37263), on the corner building on the aerial; the 2017 marker is at 43.00638, -74.37476.',
 'sacandaga-railroad-station':'ArcGIS address point for 136 McKinley Avenue (PointAddress); the leaf-off aerial shows a long narrow north-south building at the pin, as the station\'s 125 by 30 feet would be. Wikipedia gives 43.21694, -74.18583.',
 'bleecker-district-3-school':'Coordinate given in the draft Register nomination (43.120412, -74.366307), 112 Lily Lake Road; the leaf-off aerial shows a small building beside the road there.',
 'wheelerville-tannery-caroga':'ArcGIS address point for the Nick Stoner Inn, 1810 State Highway 10, on a large building beside the golf course on the leaf-off aerial; the tannery marker is at 43.15835, -74.48703 (HMdb).',
 'vroomans-hotel-caroga':'ArcGIS place point for Vroomans Hotel near Vrooman Road; the leaf-off aerial shows it on a large building beside the road above the lake shore. A second point of that name lies 330 m south-east, so precision is site.',
 'pecks-park-schoolhouse-johnstown':'ArcGIS address point for 104 Peck Lake Road (PointAddress), on a small building by the road on the leaf-off aerial.',
 'saltsmans-hotel-ephratah':'ArcGIS and OpenStreetMap points for Saltsman\'s Hotel at Routes 10 and 67 (both within 25 m), on the large building at the road junction on the leaf-off aerial.',
}
