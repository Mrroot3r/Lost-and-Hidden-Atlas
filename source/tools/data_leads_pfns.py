# December 8, 2026: places taken from the leads queue, each checked in sources opened for this batch. Names heard in
# videos (Birmingham's Guarantee Land and Trust building, St. Mary's in Southbridge, St. Michael's Hospital in Newark)
# were tips only; every fact comes from the pages linked on each place.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_pfns','label':'Leads: a fire tower, a state-line canal, Africville and three city buildings','added':'2026-12-08 10:02'}

PLACES=[
N('mount-adams-fire-tower-newcomb','Mount Adams Fire Tower and observer\'s cabin','Newcomb','adk','landmark','standing',44.08687,-74.0255,'exact','public','hike','','1917–1971',
  "A steel Aermotor fire lookout on the summit of Mount Adams, above the old ironworks village of Adirondac. The Conservation Commission put a wooden tower here in 1912 and replaced it with the steel one in 1917; the observer's cabin below the summit followed in 1922, and Wikipedia calls it the oldest surviving observer's cabin in the state and one of the first of the standard design adopted that year. The tower was last used for fire spotting in the 1971 season. When the Open Space Institute bought the Tahawus tract from NL Industries in 2003, the plan to add the land to the High Peaks Wilderness would have meant removing the tower; instead the tower and cabin sites were kept back for restoration, and volunteers have since restored the tower. Listed on the National Register in 2006.",
  look="The restored steel tower on the summit, with a key in the cab naming the peaks in view (Adirondack Life, 2023), and the 1922 observer's cabin beside the trail on the way up. The sources do not agree on the figures: the Register summary on Wikipedia gives a 56-foot tower on a 3,250-foot summit, Wikipedia's article on the mountain a 47-foot tower on a 3,520-foot mountain. Whether the cab is open was not checked.",
  hook="A 1917 fire tower that was nearly taken down when its mountain became wilderness.",
  accn="The trail starts at a parking lot on Upper Works Road about 0.15 mile beyond the old McIntyre blast furnace (Town of Newcomb trail page). It crosses the Hudson on a suspension footbridge, passes Lake Jimmy and the observer's cabin, and turns left off the Allen Mountain trail at about 1.2 miles; the last half mile is very steep, with a stretch along the foot of a rock face (Adirondack Life). The town gives 4.76 miles round trip and 1,800 feet of climb. The surrounding land went to the state; the tower and cabin sites were kept by the Open Space Institute (Wikipedia). No fee or hours were found.",
  links=[W('Mount Adams Fire Observation Station'),W('Mount Adams (New York)'),
         L('Town of Newcomb: Mt. Adams','https://newcombny.gov/mt-adams'),
         L('Adirondack Life: Hiking Mount Adams (2023)','https://www.adirondacklife.com/2023/07/21/hiking-mount-adams/')],
  conf='mixed',brick='?',hours='',
  th=[44.08119,-74.05515],thn='East River parking area, Upper Works Road'),

N('newichawannock-canal-acton','Newichawannock Canal (the State Line Canal)','Acton','mes','canal','standing',43.56944,-70.97105,'site','view','drive','canal','1850s–1860s',
  "A hand-dug canal of the 1850s and 1860s that carries water from Great East Lake south into Horn Pond, at the head of the Salmon Falls River. The Great Falls Manufacturing Company of Somersworth, New Hampshire, about 25 miles downstream, bought the water rights at the lake and pond and built it to give its textile mills a steadier supply; work began in the 1850s and was not finished until the 1860s, partly because of the Civil War (Wikipedia). It was built only to store and send water, far from the mills it served. The canal is the state line: its east wall is in Acton, Maine, its west wall in Wakefield, New Hampshire. Listed on the National Register in 2014 as a historic district with its bridge.",
  look="Walls of rough split stone and fieldstone laid without mortar, about 12 feet apart and 8 to 16 feet high, running some 830 feet from the dam at the lake's outlet before turning to the inlet of Horn Pond (New Hampshire Magazine). An unmortared fieldstone arch of the same years carries Canal Road over it: a 12-foot span, 13 feet from the water to the keystone. Wikipedia also mentions spoil heaps of stone from the digging and a second canal under the water of the lake.",
  hook="A Civil War-era mill canal that is also the border between two states.",
  accn="Seen from Canal Road, which crosses the canal on the stone arch bridge. Who owns the canal walls and the land along them was not found, and the Register keeps the district's address restricted: look from the road and do not go onto private shore land. Roadside parking not checked.",
  links=[W('Newichawannock Canal'),
         L('National Register record: Great Falls Manufacturing Company Newichawannock Canal Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/14000460'),
         L('New Hampshire Magazine: A History Lesson on the Newichawannock Canal','https://www.nhmagazine.com/?p=7778')],
  conf='',brick='no',bcol='none',hours='',
  th=None,thn=None),

N('africville-halifax','Africville and the Africville Museum','Halifax','ns','town','marker',44.6744,-63.6194,'site','public','walk','','1849–1970',
  "A Black Nova Scotian community on the shore of Bedford Basin, with its own church, the Seaview African United Baptist Church, from 1849. The city put a prison, an infectious-disease hospital, a slaughterhouse and a sewage depository beside it while giving it no water or sewer service. Halifax voted in 1962 to relocate the residents, moved them mainly from 1964 to 1967 and demolished each house as it emptied; the church was bulldozed at night in November 1967 and the last house went in January 1970. The site became Seaview Memorial Park in the 1980s, was made a National Historic Site in 1996, and after the city's apology of 2010 took back the name Africville in 2011 (Wikipedia).",
  look="Open parkland on the water with a sundial monument, and the Africville Museum in a building made to recall the Seaview church, opened in September 2011 (Wikipedia). The museum gives tours and keeps an audio walking tour of the old community, reached by a code beside its door on days it is shut (the museum's own page). None of the old houses or the church survives.",
  hook="A community a city bulldozed, and the church it rebuilt to say so.",
  accn="Africville Park is a public park of the city of Halifax, created as Seaview Memorial Park and renamed in 2011 (Wikipedia). The Africville Museum is run by the Africville Heritage Trust; its own page gives tour hours of Monday to Friday 10 a.m. to 4 p.m. and says it is closed until January 4, 2027. Parking not checked.",
  links=[W('Africville'),L('Africville Museum (Africville Heritage Trust)','https://africvillemuseum.org')],
  conf='',brick='?',hours='Museum: Monday to Friday 10 a.m. to 4 p.m. (closed until January 4, 2027)',
  th=None,thn=None),

N('title-building-birmingham','Title Guarantee Loan and Trust Building (Title Building)','Birmingham','al','civic','standing',33.51655,-86.80654,'site','view','walk','','1903',
  "A nine-storey office block of 1903 at Third Avenue North and 21st Street, across from the Jefferson County Courthouse, built for the Title Guarantee Loan and Trust Company to designs by William Weston, with T. C. Thompson and Brothers as builders (Bhamwiki). It was Birmingham's second steel-framed skyscraper after the Woodward Building, made its own electricity for tenants and drew water from a well under its foundations; the city's first-order Weather Bureau station was on its eighth floor. Its deep cornice came off in 1956. Bought out of bankruptcy in 1983, it was cleaned and restored inside and out over the next two years. An old photograph caption calls the building on this corner, about 1906, the Guarantee Land and Trust Building.",
  look="A subdued Renaissance Revival front of brown brick, with recessed courses on the upper floors to look like rusticated stone, paired windows under brick jack arches, a brown terracotta ground floor and a round-arched central entrance; about 120 feet tall (Bhamwiki). The cornice is gone. Offices; interior not checked.",
  hook="Birmingham's second steel skyscraper, with its own power plant and well.",
  accn="A private office building at 2028–2030 3rd Avenue North (Bhamwiki). Look from the public sidewalks of 3rd Avenue North and 21st Street North. Street parking not checked.",
  links=[L('Bhamwiki: Title Building','https://www.bhamwiki.com/w/Title_Building'),
         L('Old Photo Gallery: Guarantee Land and Trust Building, Third Avenue and 21st Street, about 1906','https://oldphotogallery.com/?p=175805')],
  conf='',brick='no',bcol='dark',hours='',
  arch='William Weston',builder='T. C. Thompson and Brothers',archw='Bhamwiki, Title Building: architect William Weston; built by T. C. Thompson & Brothers.',
  th=None,thn=None),

N('st-michaels-hospital-old-building-newark','St. Michael\'s Hospital, old building','Newark','njn','inst','standing',40.74407,-74.17433,'site','view','walk','','1869–1888',
  "Newark's St. Michael's Hospital began in 1867 in a 13-bed house on Bleeker Street. The cornerstone of a purpose-built hospital designed by Jeremiah O'Rourke was laid in 1869 and it was finished in 1871 at Central Avenue and what is now Dr. Martin Luther King Jr. Boulevard (NJIT's Newark architecture archive); Jersey Digs says an expansion of 1888 left the building seen today. The medical centre moved on into newer buildings, and the old hospital stood vacant for years. In 2025 the state awarded $12 million in historic-property tax credits to turn it into 42 flats with shops on the ground floor, to be called Newark Commons (Jersey Digs, April and November 2025).",
  look="The 19th-century hospital block on the corner of Central Avenue and Dr. Martin Luther King Jr. Boulevard, under conversion when last reported. What original fabric survives inside was not checked.",
  hook="An 1871 Catholic hospital by Jeremiah O'Rourke, being turned into flats.",
  accn="Private property, 292–306 Dr. Martin Luther King Jr. Boulevard (Jersey Digs), with building work under way: look from the public sidewalks of Central Avenue and the boulevard. Street parking not checked.",
  links=[L('NJIT, Newark architecture archive: St. Michael\'s Hospital','https://dana-legacy.njit.edu/items/show/211'),
         L('Jersey Digs: St. Michael\'s Hospital Set for Residential Conversion (April 2025)','https://jerseydigs.com/st-michaels-hospital-conversion-newark/'),
         L('Jersey Digs: Newark\'s St. Michael\'s Redevelopment Nabs $12 Million Tax Credit (November 2025)','https://jerseydigs.com/st-michaels-redevelopment-newark/')],
  conf='',brick='?',hours='',
  arch="Jeremiah O'Rourke",archw="NJIT's Newark architecture archive: the 1869-71 building was designed by Jeremiah O'Rourke.",
  th=None,thn=None),

N('st-mary-church-southbridge','St. Mary Church, Southbridge','Southbridge','worc','worship','standing',42.08032,-72.03648,'site','view','walk','','1872',
  "The church of Southbridge's first Catholic parish, which began as St. Peter's in 1853 to serve the mixed immigrant workers of the Hamilton Woolen mills. When the French Canadians left to form their own parish and finished their church on Pine Street in 1870, the old parish moved its 1853 church aside and in 1872 built this clapboard Gothic Revival church on the original site, taking the name St. Mary's (Massachusetts Historical Commission form in the 1989 Register nomination of the old church). The old church was moved and became St. Mary's School. St. Mary's is now one of the churches of the Parish of Saint John Paul II (GCatholic).",
  look="A wooden Gothic Revival church of 1872; the 1989 survey form says it was still standing but altered by synthetic siding. Interior not checked.",
  hook="The 1872 church of a mill town's first Catholic parish.",
  accn="An active Catholic church of the Parish of Saint John Paul II on Hamilton Street (GCatholic gives 297 Hamilton Street; OpenStreetMap 247). Look from the street. The parish's own site refused the connection when this was written, so Mass times were not checked. Street parking not checked.",
  links=[L('GCatholic: Church of St. Mary, Southbridge','https://gcatholic.org/churches/usa-01/22949'),
         L("National Register nomination of St. Peter's Church / St. Mary's School (1989)",'https://npgallery.nps.gov/GetAsset/544cc4b1-211b-40e2-bc34-10f02c1a7def')],
  conf='',brick='no',hours='',
  th=None,thn=None),
]

PIN_NOTES={
 'mount-adams-fire-tower-newcomb':'The Wikipedia coordinate for the fire observation station on the summit; the parking point is OpenStreetMap\'s East River Parking Area on Upper Works Road.',
 'newichawannock-canal-acton':'The Wikipedia coordinate for the canal, where Canal Road crosses it on the stone bridge.',
 'africville-halifax':'The coordinate given with the lead: open grass in Africville Park on the aerial, about 200 m from the museum building by the parking lot.',
 'title-building-birmingham':'Address lookup for 2030 3rd Avenue North.',
 'st-michaels-hospital-old-building-newark':'Address lookup for 300 Dr. Martin Luther King Jr. Boulevard, near the corner of Central Avenue.',
 'st-mary-church-southbridge':'OpenStreetMap\'s mapped Saint Mary Church on Hamilton Street.',
}
