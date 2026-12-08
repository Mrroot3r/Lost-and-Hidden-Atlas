# December 8, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: the Keenan Building in Pittsburgh, the Hotel Clark in Los Angeles, the 1926-1928 Caddo Parish
# Courthouse in Shreveport, Robidoux Pass near Gering, the Van Buren County Road 2E Bridge in Arkansas, the Japanese
# memorial in the Slocan cemetery, and the Enlarged Erie Canal's Oriskany Creek aqueduct piers. Sources opened:
# Wikipedia as raw text, National Register records and forms (Park Service copies), the National Park Service's
# place page, HMdb, the Canadian Register, the American Canal Society's Erie Canal sheet, and the articles linked.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_akgv','label':'Leads settled: the Keenan Building, the Hotel Clark, the Caddo Parish Courthouse, Robidoux Pass and three more','added':'2026-12-08 22:52'}
PLACES=[
N('keenan-building-pittsburgh','Keenan Building (Midtown Towers)','Pittsburgh','paw','civic','standing',40.44259,-80.00020,'site','view','walk','','1907–1908',
  "An 18-storey office tower at Liberty Avenue and Seventh Street, the first skyscraper on Liberty Avenue, begun in 1907 for Thomas J. Keenan Jr., a newspaperman who had owned the Pittsburgh Press, and opened the next year. Its dome was sheathed in gold-coloured tiles, and the outside carried bas-reliefs of the mayor, the governor, the president and Stephen Foster. It stayed an office building until 1971, when it became subsidised housing under the name Midtown Towers. A seven-alarm fire in May 2017 killed one resident, and the new owner gutted and renovated the inside (Pittsburgh Magazine, 2018).",
  look="The domed top, long since painted red (the aerial shows the red dome on the corner), still crowns the tower and is easy to pick out from the street. Interior not checked; it is apartments.",
  accn="Apartments at 643 Liberty Avenue, downtown. Look from the street. Street parking and downtown garages; none checked.",
  links=[L('Pittsburgh Magazine: Gilded Glory, the Keenan Building (2018)','https://www.pittsburghmagazine.com/multistories-gilded-glory-the-keenan-building/'),L('Pittsburgh Post-Gazette: The T.J. Keenan Building (2014)','https://newsinteractive.post-gazette.com/thedigs/2014/07/07/the-t-j-keenan-building/')],
  conf='mixed',brick='no',bcol='maybe',arch='Thomas Hannah',archw="Pittsburgh Magazine (2018): 'Built: 1907; Architect: Thomas Hannah'."),
N('hotel-clark-los-angeles','Hotel Clark','Los Angeles','ca','hotel','standing',34.04946,-118.25095,'site','open','walk','','1914',
  "An eleven-storey, 555-room hotel on South Hill Street near Pershing Square, built by the developer Eli P. Clark and opened in 1914. It later became a low-rent apartment building; tenants won a harassment suit over evictions in 1979, and a later eviction suit ended in a $1.7 million settlement. A company owned by the People's Republic of China bought it in 1988 meaning to make a Chinese business and cultural centre, kept the historic front and rebuilt the inside. The Chetrit Group bought it in 1999 and began remodelling in 2012, and after many pauses it reopened as a hotel in September 2026 (Wikipedia; a September 2026 travel-news report says it soft-opened on September 29 with 348 rooms planned).",
  look="The 1914 street front on Hill Street; Wikipedia says the inside was redone in the 1980s and the original interior is not kept. A working hotel with a restaurant, Votana.",
  accn="A working hotel at 426 South Hill Street, run by OTH Hotels and Resorts. Downtown garages nearby; none checked. Lobby and restaurant hours not checked.",
  links=[W('Hotel Clark'),L('Deep Arrival: Hotel Clark soft-opens (2026)','https://deeparrival.com/news/hotel-clark-downtown-los-angeles-soft-opening-2026/')],
  conf='mixed',brick='?',hours='?'),
N('caddo-parish-courthouse-1928-shreveport','Caddo Parish Courthouse (1926–1928)','Shreveport','la','civic','standing',32.51218,-93.74971,'site','view','walk','','1926–1928',
  "The third courthouse on the square at Texas and McNeil streets: the first, of 1855 to 1860, served as Louisiana's Confederate statehouse during the Civil War, and the second was built in 1890 to 1891. The present one went up from 1926 to 1928 to designs by Edward F. Neild's firm, Neild and Somdal, an eight-storey building of white limestone and concrete in a Classical Revival manner with Moderne touches. A Confederate memorial of 1905 stood on the Texas Street side. In the late 1950s the basement housed Shreveport's first Boy Scout troop for African American boys (Northwestern State University's regional folklife tour; courthouses.co).",
  look="The limestone courthouse filling the block. Interior not checked; it is the working parish courthouse.",
  accn="The working Caddo Parish courthouse at 501 Texas Street, downtown. Look from the street; whether visitors may walk in, and when, not checked. Street parking downtown; not checked.",
  links=[L('Northwestern State University: Caddo Courthouse, 501 Texas Street','https://www.nsula.edu/regionalfolklife/aamct/pages/02.html'),L('American Courthouses: Caddo Parish','https://courthouses.co/?p=9161')],
  conf='mixed',brick='no',arch='Neild and Somdal',builder='Glassell-Wilson Company',archw="Northwestern State University's tour: 'The Neild & Somdal architectural firm designed the present building'; courthouses.co names Edward F. Neild as architect and the Glassell-Wilson Company as contractor."),
N('robidoux-pass-gering','Robidoux Pass','Gering','ne','landmark','marker',41.81477,-103.85333,'site','view','drive','','1843–1851',
  "A gap through the Wildcat Hills west of Scotts Bluff, used by fur-trade caravans from about 1830 and by thousands of Oregon and California emigrants until 1851, when most switched to the shorter Mitchell Pass. A Robidoux of St. Joseph, Missouri, kept a trading post with a blacksmith shop at the pass, where wagons could be mended. None of the buildings remain. Early travellers noted several burials here; two can still be seen, among them the 'Dunn' grave, one of only seven marked burial sites along the Oregon Trail (National Park Service). A National Historic Landmark since 1961.",
  look="The gap itself, which Robidoux Road runs through, a 1994 Oregon-California Trails Association marker on the north side of the road, and two graves. Where the graves are was not checked.",
  accn="The pass is on private land; the National Park Service says the public may still visit and asks visitors to respect the owners' wishes and rights. The marker is on Robidoux Road, on the right going west, about 9 miles west of Gering. Stay on the road unless the owners say otherwise.",
  links=[W('Robidoux Pass'),L('National Park Service: Robidoux Pass','https://www.nps.gov/places/robidoux-pass.htm'),L('HMdb: Robidoux Pass marker','https://www.hmdb.org/m.asp?m=99133'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/66000450')],
  brick='no'),
N('van-buren-county-road-2e-bridge','Van Buren County Road 2E Bridge','Scotland','ar','landmark','standing',35.51139,-92.69806,'site','public','drive','','1940',
  "A small three-span bridge carrying County Road 2E over a tributary of Driver's Creek, built in 1940 by the Works Progress Administration. Its two piers and two abutments are stone and concrete and the deck is a concrete bed under gravel and asphalt; the longest span is 12 feet. It was listed on the National Register in 1995 as a well-kept example of the open masonry bridges of that time.",
  look="The stone and concrete piers and abutments, best seen from the creek banks at the road.",
  accn="County Road 2E is a Van Buren County public road; the bridge is about 1.2 miles northwest of the end of State Highway 389 (Register form). Pull off only where the shoulder allows; the creek banks beside the road were not checked for ownership.",
  links=[W('Van Buren County Road 2E Bridge'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/95000570'),L('National Register nomination (1995)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/95000570_text')],
  brick='no',bcol='none',builder='Works Progress Administration',archw="National Register form: 'Architect/Builder: Works Progress Administration'; 'Constructed in 1940 under the auspices of the Works Progress Administration'."),
N('slocan-cemetery-japanese-memorial','Japanese Canadian memorial, Slocan cemetery','Slocan','bc','curio','standing',49.76038,-117.46670,'area','public','walk','','1944',
  "During the Second World War Slocan City and the camps round it (Bay Farm, Popoff, Lemon Creek) held Japanese Canadians removed from the coast. In 1944 the Slocan Buddhist Mission Society put up a memorial in the village cemetery to at least nine Japanese Canadians cremated there before the New Denver crematorium was built; the Canadian Register calls it the only physical trace of the internment left in Slocan City. It took the form of a wooden pillar with Japanese inscriptions on a rock cairn inside a fence. It was mended in 1969 and 1986, and when fence and pillar had rotted it was rebuilt and rededicated in 2018 (Slocan Valley Historical Society).",
  look="At the back (east end) of the village cemetery: a fenced plot with a stone cairn and a wooden pillar lettered in Japanese, the pillar a 2018 replacement.",
  accn="The Village of Slocan cemetery, 704 Arlington Road at the south-east end of the village: take Main Street or Harold Street south to Arlington Road, turn left, and the cemetery is about 500 m on the right (Waymarking). Hours not checked; parking not checked.",
  links=[L('Canadian Register: Slocan Extension','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=23237'),L('Slocan Valley Historical Society: Buddhist memorial refurbishment','https://slocanvalleyhistory.ca/our-projects/buddhist-memorial-refurbishment/'),L('Discover Nikkei: The story of Slocan\'s Japanese monument','https://5dn.org/en/journal/2016/2/18/slocans-japanese-monument/'),L('Waymarking: Slocan Village Cemetery','https://www.waymarking.com/waymarks/WMK21V_Village_Of_Slocan_Cemetery_Slocan_British_Columbia')],
  brick='no',bcol='none'),
N('oriskany-creek-aqueduct-enlarged-erie','Oriskany Creek Aqueduct piers (Enlarged Erie Canal)','Oriskany','mohw','canal','traces',43.15630,-75.32993,'site','view','drive','canal','',
  "Where the Enlarged Erie Canal crossed Oriskany Creek on an aqueduct, east of the village of Oriskany. The American Canal Society's survey of the Erie Canal lists the aqueduct as now carrying Oriskany Boulevard, Route 69, on its piers: the road crosses the creek on the old canal piers. When the aqueduct was built and when it was turned over to the road were not checked.",
  look="The old aqueduct piers under the Route 69 crossing of Oriskany Creek. What can be seen of them from the road was not checked.",
  accn="Route 69 (Oriskany Boulevard) is a public highway; look from the road, and pull off only where it is safe. The creek banks were not checked for ownership.",
  links=[L('American Canal Society: Erie Canal sheet (aqueducts)','https://americancanalsociety.org/wp-content/uploads/2019/08/Erie-Canal3.pdf')],
  conf='mixed',brick='?'),
]
PIN_NOTES={
 'keenan-building-pittsburgh':'Address point for 643 Liberty Avenue from the ArcGIS geocoder; on the aerial it falls on the corner building with the red dome.',
 'hotel-clark-los-angeles':'Address point for 426 South Hill Street from the ArcGIS geocoder; Wikipedia gives nearly the same point.',
 'caddo-parish-courthouse-1928-shreveport':'Address point for 501 Texas Street from the ArcGIS geocoder.',
 'robidoux-pass-gering':'The position HMdb gives for the 1994 Robidoux Pass marker on Robidoux Road (41 48.886 N, 103 51.2 W).',
 'van-buren-county-road-2e-bridge':'Wikipedia coordinate for the bridge, from the National Register list; the aerial shows County Road 2E crossing a tree-covered creek there, the bridge itself hidden by trees.',
 'slocan-cemetery-japanese-memorial':'Waymarking coordinate for the Slocan Village Cemetery (N 49 45.661 W 117 28.044); on the aerial that point is the road junction north of the cemetery, so the pin was moved about 90 m into the cemetery ground; the memorial is at its back (east) end, so the pin marks the area.',
 'oriskany-creek-aqueduct-enlarged-erie':'The coordinate the American Canal Society gives for the Oriskany Creek aqueduct (43 09 22.66 N, 75 19 47.76 W); OpenStreetMap maps an "Enlarged Erie Canal Aqueduct" ruin within a few metres, and the aerial shows the Route 69 bridge over the creek there.',
}
