# December 6, 2026: six places taken from the leads queue (two names heard in videos, four leads from the leads list and the
# notes), each checked in sources opened for this batch: the Wisconsin Historical Society's property record for the Palm Tree
# Road Bridge; the Atlin Historical Society's own pages for the Atlin courthouse; the Lieutenant Governor's pages, the Canadian
# Register and Wikipedia for Government House in Victoria; the National Register record and form for Beallmore at Wellsburg;
# a canal photograph archive and an industrial-history blog for the Mad River aqueduct abutment at Dayton; two HMdb marker
# transcriptions and a 2002 news report for the Smallpox Island monument at West Alton. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_mjws','label':'Leads: a stone-arch bridge, a gold-rush courthouse, a vice-regal house, a Wellsburg mansion, a canal abutment and a lost island graveyard','added':'2026-12-06 03:52'}

PLACES=[
N('palm-tree-road-bridge-wi','Palm Tree Road Bridge','Marshfield (Fond du Lac County)','wi','landmark','standing',43.8143,-88.1647,'exact','public','drive','','c. 1900',
  "A nine-arch bridge of rubble limestone carrying Palm Tree Road over the Sheboygan River in the Town of Marshfield, built around 1900 by Alphonse Halter, who may also have designed it (the state's inventory gives 1900; the Register list gives 1901). It has more spans than any other stone-arch bridge left in Wisconsin, and its profile is close to the classic Roman pattern: an odd number of arches, the largest in the middle and the others stepping down in pairs. It went on the State Register in August 2022 and the National Register in December 2022.",
  look="Nine stone arches about 154 feet long with the approaches and about 16 feet wide. The middle span is just under 15 feet and the end pairs about 10 feet; all spring about 9 inches above the water. The ring stones are about 2 feet deep. The metal railings are replacements; the state's inventory says the rest survives as built.",
  hook="The longest run of stone arches on any bridge in Wisconsin, built by one immigrant mason on a back road.",
  accn="The bridge still carries Palm Tree Road, a town road (as OpenStreetMap maps it), just east of County Highway G (Main Street) south of St. Cloud; see it from the road. No parking lot: pull well off and mind traffic. The ground beside the bridge looks like a small park on the aerial, but who owns it was not checked; keep to the road.",
  links=[L('Wisconsin Historical Society: property record, Palm Tree Road Bridge','https://wisconsinhistory.org/Records/Property/HI27175'),
         L('National Register of Historic Places listings in Fond du Lac County','https://en.wikipedia.org/wiki/National_Register_of_Historic_Places_listings_in_Fond_du_Lac_County,_Wisconsin')],
  conf='mixed',brick='no',bcol='none',builder='Alphonse Halter',
  archw="Wisconsin Historical Society property record: architect field 'Alphonse Halter (Contractor)'; it says the bridge was built by Alphonse Halter around 1900",
  hours='',th=None,thn=None),
N('atlin-courthouse-bc','Atlin Courthouse','Atlin','bc','civic','standing',59.57346,-133.7025,'exact','open','walk','','1900–',
  "The courthouse of the Atlin gold rush, opened in August 1900 with recitations, songs and speeches. It was the largest government building in northern British Columbia, designed by Edward Garden, a young architect who had come with the stampeders, and held the courtroom and the offices of the Gold Commissioner and the Mining Recorder, with the Gold Commissioner's family living upstairs. It was abandoned in 1955 as too costly to heat; private owners moved it from Third Street to Second Street, directly behind where it first stood, leaving the concrete vault buried. The Atlin Historical Society came to own it, began restoring it in 1983, and in 2023 moved it onto a new raised basement on the dry side of the lot.",
  look="A building fifty feet square with a tower whose windows give the best view in town, being repainted in its first colours, cream and burgundy (2026), under a new metal roof (2025). Inside, a long stair in the central hall; the vault's steel door is still in the wall of the old recording office. The courtroom still sits as a court a day or two a month and holds the artists' co-operative gallery in summer; the Atlin Community Library is in the old Mining Recorder's office.",
  hook="A gold-rush courthouse that still holds court, moved twice to keep its feet dry.",
  accn="Owned by the Atlin Historical Society, a volunteer society. The library is inside, and the Atlin Courthouse Gallery opens in the courtroom each summer; neither's hours were found on the pages read, so ask locally or call the society. On Second Street between Pearl and Trainor; park on the street. Atlin is reached by the Atlin Road from the Alaska Highway in the Yukon.",
  links=[L('Atlin Historical Society: The Atlin Courthouse','https://ranunculus-mayflower-xgsw.squarespace.com/historical-sites/blog-post-title-one-3mw68'),
         L('Atlin Historical Society: Atlin Walking Tour','https://www.atlinhistoricalsociety.ca/what-when-how/walking-tours'),
         W('Atlin, British Columbia')],
  conf='',brick='no',bcol='none',arch='Edward Garden',
  archw="Atlin Historical Society walking tour: 'designed by Edward Garden, a talented young architect who came to Atlin with the gold rush stampeders'",
  apart='tarahne-atlin: the courthouse and the lake boat are two places in the same town',
  hours='?',th=None,thn=None),
N('government-house-victoria-bc','Government House, Victoria','Victoria','bc','landmark','standing',48.41846,-123.34243,'exact','open','walk','','1957–1959 (porte-cochère 1903)',
  "The official residence of the Lieutenant Governor of British Columbia, on a 14.6-hectare estate on the Rockland escarpment. Three houses have stood here: Cary Castle, built in 1859 and Government House from 1865, burned in May 1899; the house Francis Rattenbury and Samuel Maclure designed in its place opened in 1903 and burned on April 15, 1957, leaving only the stone porte-cochère. The present house was begun in December 1957 to follow the old design closely and opened on May 19, 1959; Wikipedia names John Laing & Sons as the builder. The estate became a National Historic Site in 2002.",
  look="A house of rusticated blue, grey and pink British Columbia granite trimmed with Haddington Island stone, under a steep two-storey roof of gables and dormers, with Tudor Revival touches; the main door is under the 1903 porte-cochère, the one piece that survived the fire. Around it, five service buildings called the Mews (1872 to 1903, one now a costume museum), a gardener's cottage of 1903, a chauffeur's cottage of 1929, some 5.7 hectares of gardens kept by volunteers, an old stand of Douglas fir and Garry oak woods.",
  hook="Burned twice and built a third time to look like the second; the door you walk through is the only piece of the 1903 house left.",
  accn="Run by the Office of the Lieutenant Governor, 1401 Rockland Avenue. The gardens and woodland paths are open to the public free of charge (closed when security needs it); the house is seen on free guided tours that must be booked in advance on the Lieutenant Governor's website, which lists the dates. The Friends of Government House Gardens Society runs paid garden tours. Rudi's Tea Room on the grounds. Opening times of the grounds were not read in full.",
  links=[L('Lieutenant Governor of BC: History of Government House','https://ltgov.bc.ca/history-of-government-house/'),
         L('Lieutenant Governor of BC: Tours','https://ltgov.bc.ca/tours/'),
         L('Canadian Register of Historic Places: Estate of the Lieutenant Governor','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=7807'),
         W('Government House (British Columbia)')],
  conf='',brick='no',bcol='none',builder='John Laing & Sons',
  archw="Wikipedia, Government House (British Columbia): the present house was 'completed on 19 May, two years later by John Laing & Sons'",
  hours='?',th=None,thn=None),
N('beallmore-wellsburg','Beallmore','Wellsburg','wv','landmark','standing',40.27817,-80.60686,'exact','view','drive','','1907',
  "A mansion built in 1907 for the banker Wiley Beall and his wife Edith, on Pleasant Avenue at the south end of Wellsburg. The Register form of 1986 calls it the best designed and built house of the Pleasant Avenue area and the region's finest example of the Neo-Classical and Neo-Colonial Revival. Beall ran his own bank, the Commerce Bank of Wellsburg, until state law ended private banks. The interior was restored after 1971. It is one of nine Pleasant Avenue properties listed together in 1986, with Greek Revival houses of the 1840s and 1850s and the Brooke Cemetery.",
  look="A two-and-a-half-storey house of pressed, glazed orange brick on a brick and stone foundation, fronted by a two-storey portico of four fluted Corinthian columns. The door has an elliptical fanlight and traceried sidelights between Ionic columns; above it a balcony on carved acanthus brackets and a swan's-neck pediment. Each window has a splayed stone lintel. The slate roof was replaced with shingles after a fire (before 1986). The form says the house is approached from the rear and screened by plantings, so little may show from the avenue.",
  hook="A banker's 1907 temple-front house with Corinthian columns, the grandest of Wellsburg's river-road mansions.",
  accn="A private home. Look only from Pleasant Avenue (West Virginia Route 2), and do not go onto the grounds. Street parking not checked.",
  links=[L('National Register record 86001069','https://npgallery.nps.gov/AssetDetail/NRIS/86001069'),
         L('National Register nomination form (PDF)','https://npgallery.nps.gov/GetAsset/72cb0ad2-2579-4046-8287-477ae69339c5')],
  conf='',brick='no',bcol='glazed',hours='',th=None,thn=None),
N('mad-river-aqueduct-abutment-dayton','Miami and Erie Canal: Mad River aqueduct abutment','Dayton','oh','canal','ruins',39.77257,-84.16533,'area','view','walk','canal','1913 (lost)',
  "The Miami and Erie Canal crossed the Mad River just above its mouth in Dayton on an aqueduct: a wooden trough carried on hinged timber arches that rested on stone piers, the same design used on the Whitewater Canal at Cleves. A photograph of March 1911 already shows it run down. The great flood of 1913 destroyed it and it was never rebuilt; later building near Dayton Children's Hospital covered the canal bed on that side.",
  look="One stone abutment of the aqueduct on the far bank of the Mad River, beside the paved bike path. The sources call it the southern abutment; one caption calls it the eastern.",
  hook="The last stones of a canal crossing that the 1913 flood took away.",
  accn="Beside the paved bike path along the Mad River, which a writer who went there calls easy access. Look from the path. Who manages the path at this point, and where best to park, were not checked; the pin is the position a writer gave, at the river bank on the aerial, and the stones themselves were not made out.",
  links=[L('Miami & Erie Canal and Cincinnati Subway: Mad River aqueduct, 1911 photograph','https://jjakucyk.com/transit/mecanal/slides/0258_Mad_River_Aqueduct.html'),
         L('Industrial History blog: Miami & Erie Canal Aqueduct over Mad River','https://industrialscenery.blogspot.com/2024/11/miami-erie-canal-aqueduct-over-mad.html'),
         W('Miami and Erie Canal')],
  conf='mixed',brick='?',hours='',th=None,thn=None),
N('smallpox-island-monument-west-alton','Smallpox Island Monument','West Alton','mo','burial','marker',38.88228,-90.18885,'exact','public','drive','','1863–1865 (monument 2002)',
  "During the Civil War Confederate prisoners at the Federal Military Prison in Alton, Illinois who caught smallpox were rowed across the Mississippi to a quarantine hospital of wooden shelters on an island, which came to be called Smallpox Island, and those who died were buried there in trench graves; the epidemic ran from 1863 to 1865. The graves were lost for seventy years until part of the burial ground was found in 1935 while the first Locks and Dam 26 were built. The island later merged into the Missouri bank and lies under the pool of the Melvin Price Locks and Dam. The Army Corps of Engineers raised this stone monument, dedicated in April 2002, as part of the new dam's work.",
  look="A stone monument naming the soldiers and civilians who died on the island (the 2002 report counts 233 soldiers and 16 civilians, one a woman), on Lock and Dam Road in the Lincoln-Shields Recreation Area by the Clark Bridge. The graves themselves are under water. Across the river at Alton a marker looks out over the spot, and a 1909 monument in the North Alton Confederate Cemetery marks 1,354 prisoners whose graves cannot be identified.",
  hook="A graveyard of prisoners that the river swallowed, remembered by the people who built the dam over it.",
  accn="The Army Corps of Engineers built the monument, and it stands in the Lincoln-Shields Recreation Area on Lock and Dam Road at West Alton, a public recreation area by the 2002 report and the Alton marker. Opening times not checked; obey the posted hours. A parking lot is at the end of the path to the monument.",
  links=[L('HMdb: Smallpox Island Monument','https://www.hmdb.org/m.asp?m=254967'),
         L('HMdb: Smallpox Island (the Alton marker)','https://www.hmdb.org/m.asp?m=133283'),
         L("Southeast Missourian (April 2002): Memorial will honor 'Smallpox Island'",'https://www.semissourian.com/news/memorial-will-honor-smallpox-island-71626')],
  conf='',brick='?',hours='',th=[38.88122,-90.18873],thn='Parking, Lock and Dam Road'),
]

PIN_NOTES={
 'palm-tree-road-bridge-wi':'Coordinate from the National Register list for Fond du Lac County (Wikipedia); the aerial shows the arched bridge over the river at the pin, mapped in OpenStreetMap as Palm Tree Road.',
 'atlin-courthouse-bc':'OpenStreetMap building for the Atlin Courthouse on 2nd Street.',
 'government-house-victoria-bc':'Wikipedia coordinate for Government House; on the house on the aerial.',
 'beallmore-wellsburg':'ArcGIS address point for 1500 Pleasant Avenue, Wellsburg; on a large house set back from the avenue on the aerial.',
 'mad-river-aqueduct-abutment-dayton':'The map position the Industrial History blog gives for the abutment ruins.',
 'smallpox-island-monument-west-alton':'HMdb position of the monument on Lock and Dam Road; the aerial shows the round monument plaza at the pin and the parking lot south of it.',
}
