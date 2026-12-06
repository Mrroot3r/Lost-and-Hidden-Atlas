# December 6, 2026: six places from the leads queue (a scheduled leads session). Each began as a lead: a row in
# LEADS.md or an earlier session's note, a name heard in a video, or a mapped-ruin point; the lead and the video are
# tips only. Every fact below comes from the sources linked on each place, read on this day: the Manitoba Historical
# Society, the Province of Manitoba and the Canadian Register (Grey Nuns' Convent); the HMdb marker text, the Mining
# Journal and the Iron Ore Heritage Trail (Carp River kiln); the Virginia Department of Historic Resources page and
# Register nomination, and the Park Service record (Heflin's Store); the city Landmarks Preservation Commission
# designation report, Wikipedia and Untapped New York (Seaview Hospital); the Lowell Sun as reprinted by
# MassDevelopment, InsideLowell and the UMass Lowell Center for Lowell History (Smith Baker Center); the Noyac Civic
# Council's history page quoting Mike Bottini's trail guide (Trout Pond).
from data_b import N
from data_ma import W
BATCH={'key':'leads_kzvo','label':'Leads settled December 6, 2026 (evening)','added':'2026-12-06 22:52'}
MHS='http://www.mhs.mb.ca/docs/sites/greynunsconvent.shtml'
MB='https://www.gov.mb.ca/chc/hrb/mun/m107.html'
CRHP='https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=3885'
HMDB='https://www.hmdb.org/m.asp?m=278588'
MJ='https://www.miningjournal.net/news/front-page-news/2020/07/history-preserved-2/'
IOHT='https://ironoreheritage.com/?p=1246'
DHR='https://www.dhr.virginia.gov/historic-registers/030-0520/'
DHRF='https://www.dhr.virginia.gov/wp-content/uploads/2018/04/030-0520_Heflins_Store_2003_Final_Nomination.pdf'
NPS='https://npgallery.nps.gov/AssetDetail/NRIS/04000046'
LPC='https://s-media.nyc.gov/agencies/lpc/lp/1408.pdf'
UNT='https://untappedcities.com/2017/02/28/the-top-10-secrets-of-sea-view-hospital-on-staten-island/9/'
UNT2='https://untappedcities.com/2023/04/11/sea-view-hospital-staten-island/'
SUN='https://www.massdevelopment.com/news/hail-mary-pass-for-smith-baker-center-lowells-cathedral'
INL='https://insidelowell.com/smith-baker-center-purchase-is-complete/'
UML='https://libguides.uml.edu/early_lowell/Smith_Baker_Center'
NOY='https://noyac.org/history'
PLACES=[
N('grey-nuns-convent-st-francois-xavier','Grey Nuns\' Convent, St. Francois Xavier','St. Francois Xavier','mb','worship','standing',49.91277,-97.53989,'site','view','drive','',
  '1916',
  'The Grey Nuns came to St. Francois Xavier, then called White Horse Plains, in 1850 and opened a mission school for the Métis parish, six years after the order reached the Red River Settlement from Quebec. This two-storey wood-frame convent of 1916, their third in the parish, replaced one of about 1892 that burned in 1915; it held a school for Native children, the sisters\' rooms and a chapel. The nuns owned it until 1968, and since then it has been in private hands, for a time a restaurant (the Canadian Register lists the names Thee Olde Nunnery and Habitz Cafe & Lounge). The municipality designated it a heritage site in 1994.',
  look='A white clapboard building on a high concrete foundation, with stepped Tudor-style gable ends, a broad front bay with a painted wooden cross on its gable, tall plain sash windows, cedar shingles and corbelled brick chimneys. It sits back on a treed lot at Highway 26 and Rosser Road, beside St. Francois Xavier church and cemetery, and has a modern addition, partly cantilevered. Inside, by the Register\'s description, the main floor keeps a wide T-shaped hall and the former chapel with wooden cupboards and drawers, and the second floor its open dormitory; whether the public can go in now was not checked.',
  hook='The nuns\' convent on the White Horse Plains that became a restaurant.',
  accn='Privately owned (the Province\'s page). Look from Highway 26 or Rosser Road; whether it is open to the public now was not checked. Parking not checked.',
  links=[['Manitoba Historical Society: Grey Nuns Convent (St. Francois Xavier)',MHS],['Province of Manitoba: Municipal Heritage Site No. 107',MB],['Canadian Register of Historic Places: Grey Nuns\' Convent',CRHP]],
  brick='?'),
N('carp-river-furnace-kiln-marquette','Carp River Furnace charcoal kiln','Marquette','mi','industry','standing',46.51892,-87.38445,'site','public','walk','',
  '1874–1907',
  'John Burt built the Carp River blast furnace at the mouth of the Carp River in 1874; it burned in 1882, was put back in blast by Noah Gray and Charles Shaffer, and ran on and off until 1907, and the furnace works were taken down in 1916. Forty-three beehive kilns near here burned hardwood into charcoal for it. The last of them stood until a heavy wet snow brought it down in 2016. The Iron Ore Heritage Recreation Authority rebuilt it from its own sandstone, moved from the original spot in front of the city wastewater plant, and handed it to the City of Marquette in July 2020.',
  look='A rebuilt beehive charcoal kiln of its original sandstone, set above ground on a small plaza beside U.S. 41 and the Iron Ore Heritage Trail at the south entrance to Marquette, with the Carp River Furnace marker at South Lake Street and South Front Street. The sources read describe no remains of the furnace itself.',
  hook='The last of 43 charcoal kilns, fallen in 2016 and put back together stone by stone.',
  accn='City of Marquette, on the Iron Ore Heritage Trail (a public rail trail). The HMdb page gives the marker at South Lake Street and South Front Street (U.S. 41), near 1074 S Lake St. Parking not checked.',
  links=[['HMdb: Carp River Furnace',HMDB],['Mining Journal: History preserved (July 2020)',MJ],['Iron Ore Heritage Trail: Save a piece of the Marquette Iron Range\'s iconic past',IOHT]],
  brick='no',bcol='none'),
N('heflins-store-little-georgetown','Heflin\'s Store (Stover\'s Store)','Little Georgetown','va','civic','standing',38.82440,-77.73150,'area','view','drive','',
  '1845',
  'Charles Stover had the stonemason John M. Fry build this store in 1845 at the crossroads of the Thoroughfare Gap road and the road from Georgetown to The Plains and Warrenton. It was the village\'s first store, a store and house in one, built of local stone where wood or brick was usual, and it sold daily needs to farmers and travellers, and from 1852 to people using the nearby Manassas Gap Railroad. It sat above the Stover grist mill and sold the A. F. Stover and C. Stover flour. The nomination of 2003 calls it a general store and lists it as vacant; it was put on the National Register in 2004. Whether it still stands as described was not confirmed after the nomination.',
  look='A three-bay, one-and-a-half-storey rubble-stone building, gable end to the road, stuccoed white with some stone left showing, with a wood-shingle roof, a brick chimney at the rear and a stone cellar bulkhead. It faces east from the corner of a triangular lot between Blantyre Road (Route 628) and Georgetown Road. By the nomination, the ruins of Stover\'s stone grist mill lie half a mile east, below the miller\'s house, and the Church of Our Saviour and its cemetery are to the northeast.',
  hook='An 1845 country store built of mountain stone at a Fauquier crossroads.',
  accn='Private (the Virginia Department of Historic Resources notes that register properties are mostly private and asks visitors to respect owners\' privacy). Look from Blantyre Road; Blantyre Road in front is a dirt road by the nomination. No parking was found.',
  links=[['Virginia DHR: Heflin\'s Store',DHR],['National Register nomination (DHR copy)',DHRF],['National Register record 04000046',NPS],W('Heflin\'s Store')],
  arch='',builder='John M. Fry',archw='The Virginia DHR page and the Park Service record: Charles Stover hired the stonemason John M. Fry to build it in 1845.',
  conf='mixed',brick='?'),
N('seaview-hospital-staten-island','Seaview Hospital','Willowbrook','nyc','inst','standing',40.59167,-74.13278,'area','view','walk','',
  '1905–1938',
  'The city built Seaview, on the slope of Todt Hill along Brielle Avenue, as a hospital and sanatorium for tuberculosis, planned and built between 1905 and 1938; it was the largest and most costly municipal tuberculosis hospital of its day in the country, and was formally dedicated on November 12, 1913. Raymond F. Almirall designed the buildings and their layout. After years empty, parts reopened as the Sea View Hospital Rehabilitation Center & Home, a city nursing home and rehabilitation centre; other buildings became senior housing, a chapel and a museum, and some stand unused. With the Farm Colony across the avenue it was made a city historic district in 1985 and put on the National Register in 2005.',
  look='Colonial Revival and Tudor Revival buildings along a north-south axis on Brielle Avenue. The four women\'s pavilions of 1909 to 1911 on the east side, long four-storey blocks of reinforced concrete and hollow tile with smooth concrete walls and five-sided ward bays, were unoccupied in 2017 (Untapped New York); the four men\'s pavilions to the west were torn down. Their tops carried terra-cotta murals of doctors, nurses and patients made in Delft; some were saved and are shown in the lobby of the Robitzek Building.',
  hook='New York\'s great tuberculosis sanatorium, half nursing home and half empty pavilions.',
  accn='City property: an active hospital and nursing home campus run by NYC Health + Hospitals. Look from Brielle Avenue; empty buildings are closed. Whether visitors may walk the campus was not checked. Parking not checked.',
  links=[W('Seaview Hospital'),['NYC Landmarks Preservation Commission: New York City Farm Colony-Seaview Hospital Historic District designation report',LPC],['Untapped New York: The top 10 secrets of Sea View Hospital',UNT],['Untapped New York: Inside the abandoned Sea View Hospital',UNT2]],
  conf='mixed',brick='?',arch='Raymond F. Almirall',archw='Untapped New York and the Landmarks Preservation Commission report: the buildings and layout were the work of Raymond F. Almirall (the report names him for the women\'s pavilions of 1909 to 1911).',
  apart='nyc-farm-colony-ruins: the Farm Colony is the poorhouse on the west side of Brielle Avenue; Seaview is the tuberculosis hospital on the east side, a separate institution in the same historic district.'),
N('smith-baker-center-lowell','First Congregational Church (Smith Baker Center)','Lowell','nshore','worship','standing',42.64602,-71.31510,'exact','view','walk','',
  '1884–1885',
  'The First Congregational Church built its first church on this land at Merrimack Street and Maiden Lane in 1827; lightning took its steeple in 1874. The present red-brick High Victorian Gothic church followed, for 1,300 people, with an auditorium-style sanctuary; the Lowell Sun gives 1884 and the Center for Lowell History 1885. The city bought it in 1975 and it became the Council on Aging\'s Smith Baker Center; it has stood empty since 2002, and in 2024 councillors called for it to be torn down. A community group, the Lowell Center for the Arts, bought it in August 2026 to save it and turn it into an arts centre.',
  look='A four-storey red-brick Gothic church with corner cupolas at 412 Merrimack Street, across from City Hall and the Pollard Memorial Library. Inside, by the Center for Lowell History, the sanctuary is a single auditorium, and a small triangular window reads "George Winslow Born 1803 Died 1884"; the building is closed and was not seen inside.',
  hook='Lowell\'s "cathedral" across from City Hall, empty since 2002 and saved in 2026.',
  accn='Owned by the Lowell Center for the Arts since August 2026; empty and closed. Look from Merrimack Street. In 2024 the city banned parking on the west side along Cardinal O\'Connell Parkway because pieces were falling from the front; keep clear of the walls.',
  links=[['Lowell Sun (via MassDevelopment): Hail Mary pass for Smith Baker Center',SUN],['InsideLowell: Smith Baker Center purchase is complete (August 5, 2026)',INL],['Center for Lowell History: The First Congregational Church / Smith Baker Center',UML]],
  conf='mixed',brick='yes',bcol='red'),
N('trout-pond-noyack-coops','Trout Pond mill pond and squab-farm ruins','Noyack','nyc','industry','ruins',40.98960,-72.34910,'site','public','walk','',
  '1700s–1905',
  'A dam of earth and stone was raised on the brook here in the early 1700s, the town historian believed, making a mill pond for a grist mill owned by Charles Rugg, for whom Ruggs Path is named; a fulling mill worked the stream as early as 1686. Mills ran until 1881, when heavy rain overtopped the dam; the dam and the stone bridge on Noyac Road were mended but the mill was not. George Thompson then stocked the pond with trout and ran it as the Oak Grove Trout Pond resort, and in 1905 F. E. Mellinger bought it to raise ducks and squab pigeons, 5,000 pigeons at one time, before a forest fire swept the land. The town bought the pond and 33 acres in 1983 as Trout Pond Town Park.',
  look='The concrete foundation of the pigeon coops, which the trail guide says can still be seen just south of Ruggs Path, and the dam with its spillway at the north end of the pond, dropping ten feet toward Mill Creek. Woodland trails go round the pond and the brooks that feed it.',
  hook='A colonial mill pond turned trout resort turned squab farm, now a town park.',
  accn='Trout Pond Town Park, Town of Southampton. Trails round the pond off Noyac Road and Ruggs Path; dogs on town trails must be under control (the town\'s dog rules). Park hours and parking were not checked on the town\'s own page.',
  links=[['Noyac Civic Council: Noyac\'s history (Trout Pond, from Mike Bottini\'s Trail Guide to the South Fork)',NOY]],
  conf='mixed',brick='no',bcol='none'),
]
PIN_NOTES={
 'grey-nuns-convent-st-francois-xavier':'The Manitoba Historical Society\'s coordinate, looked at on the aerial.',
 'carp-river-furnace-kiln-marquette':'The HMdb position of the Carp River Furnace marker at South Lake and South Front streets; the rebuilt kiln stands on the trail plaza by U.S. 41; the bare-ground LiDAR shows a mound in the road loop at the river mouth by the pin.',
 'heflins-store-little-georgetown':'Worked out from the nomination\'s UTM boundary corners (the store is in the northeast corner of the triangular lot), looked at on the aerial and on bare-ground LiDAR: the store could not be picked out under the trees, so the pin marks the lot\'s ground, not the building.',
 'seaview-hospital-staten-island':'Wikipedia\'s point for the hospital campus; the pin marks the campus, not one building.',
 'smith-baker-center-lowell':'The address point for 412 Merrimack Street.',
 'trout-pond-noyack-coops':'An OpenStreetMap mapped-ruin point named Trout Ponds, on town land among the park trails; the bare-ground LiDAR shows a small rectangular footing right at the point, which fits the trail guide\'s coop foundation "just south of Ruggs Path"; the leaf-off aerial shows only woods.',
}
