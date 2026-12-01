# December 1, 2026: Kentucky, Bourbon County (Paris and the country round it). Claimed with tools/choose.py --thinnest; the
# county had no Atlas place but the Carnegie library. Facts from sources read in the session: the Park Service's National
# Register records and forms (tools/form.py), Wikipedia through tools/wiki_raw.py, and Duncan Tavern's own page.
from data_b import N
from data_ma import W

BATCH={'key':'ky_bbtn','label':'Kentucky: Bourbon County','added':'2026-12-01 19:35'}

NPS='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('duncan-tavern-paris','Duncan Tavern','Paris','ky','hotel','standing',38.21311,-84.25051,'exact','open','walk','','1788–',
  'Major Joseph Duncan built this stone tavern between 1786 and 1788, four years before Kentucky became a state. The National Register form calls it a 20-room building far finer than most taverns of its day. By the 1890s it was a boarding house, and over the next fifty years it declined into a tenement of thirteen families. In 1941 the Kentucky Society of the Daughters of the American Revolution bought the failing property for one dollar and saved it from demolition.',
  'A two-story stone block with a high basement and attic, a Georgian pediment toward the square, two dormers, double stone steps with iron rails and a Palladian window over the door. The form says a brick dining-room wing was added behind, with a matching Palladian window in its rear wall. The museum shows a 1790s taproom and two early-1800s parlors, and its own page says it holds two restored square grand pianos made before 1840. The form describes a secret panel in a cupboard in the right rear room.',
  'A 1788 stone tavern that went from slum tenement to museum for one dollar.',
  'Owned by the Kentucky Society, Daughters of the American Revolution, which runs it as the Duncan Tavern Historic Center, 323 High Street. Its own page lists museum tours Wednesday to Saturday, 10:30 a.m. to noon and 1:00 to 3:30 p.m., and asks visitors to call (859) 987-1788 to confirm or book. Other listings give different hours, so call ahead. Parking not checked.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/73000783'],['Duncan Tavern Historic Center','https://duncantavern.com/']],
  brick='?',hours='Museum tours Wednesday to Saturday, 10:30 a.m. to noon and 1:00 to 3:30 p.m. (call (859) 987-1788 to confirm)',
  builder='Major Joseph Duncan',archw='National Register record: built by Major Joseph Duncan'),

N('bourbon-county-courthouse-paris','Bourbon County Courthouse','Paris','ky','civic','standing',38.21321,-84.24981,'exact','view','walk','','1902–1905',
  'The Bourbon County Courthouse on the square in Paris was built in 1902 to 1905 in the Beaux Arts style to a design by Frank P. Milburn. The Park Service record gives only its style, architect and dates, and the photographs on its form carry no description.',
  'Beaux Arts civic architecture on the courthouse square, the heart of Paris\'s old centre. Interior not checked.',
  'A Beaux Arts courthouse of 1902 to 1905 on Paris\'s square.',
  'Public building of Bourbon County on the courthouse square; look from the square. Court and county office hours not checked, and parking not checked.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/74000851'],['Paris Courthouse Square Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/79000963']],
  brick='?',arch='Frank P. Milburn',archw='National Register record (architect and style)'),

N('paris-depot-paris','Paris Depot','Paris','ky','rail','standing',38.20689,-84.25157,'exact','open','walk','','1882–',
  'The Louisville and Nashville Railroad built the present depot in 1882, on the site of the Kentucky Central line\'s station; the first train from Lexington reached Paris on December 22, 1853. The building was enlarged in 1904 and again in 1911. Passenger service ended in 1968, and the railroad gave the depot to the city, which made it a senior center. It held a restaurant in the 1980s and 1990s. After years of neglect, the Poynter family bought the land from CSX in 2017 and the building from the city for $1, on the condition that it be restored (Wikipedia).',
  'A late-Victorian railroad depot beside the tracks, listed on the National Register in 1973. Wikipedia says it was renovated in the 2010s and converted to a restaurant. Interior not checked.',
  'A railroad depot of 1882, a senior center for decades, now a restaurant.',
  'Privately owned since 2017 (Wikipedia) and used as a restaurant; a visitor goes in as a customer. Hours not checked, since no page of the operator was read. Parking not checked.',
  [W('Paris Depot'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/73000785']],
  brick='?',hours='?'),

N('paris-cemetery-gatehouse','Paris Cemetery Gatehouse','Paris','ky','burial','standing',38.20198,-84.26275,'exact','public','walk','','c.1847–',
  'A Tudor-style gate and lodge at the entrance of Paris Cemetery, designed by John McMurtry of Lexington. The Park Service form dates it about 1847 and describes brick; Wikipedia says the gatehouse is granite, was added in 1862, and that the cemetery was incorporated in 1847. The form\'s own plaque reads "Paris Cemetery, Incorporated, January 30, 1837", so the sources do not agree on the dates or on the material.',
  'Per the form, a three-bay Tudor arcade joins two lodges of one and a half stories, with a battlemented parapet, beveled merlons and cast-iron pinnacles on four piers. The large central arch lets carriages through, the smaller arches are for walkers, and iron gates and a long Victorian iron fence go with it. Marble plaques over the small arches carry the words quoted above and a verse from Hebrews. Beyond the gate are graves of prominent Kentuckians, marble angels and obelisks.',
  'A battlemented Tudor gate of about 1847 at the front of Paris\'s cemetery.',
  'Paris Cemetery is owned by the Paris Cemetery Company, on South Main Street (US 68 Business). The gate stands open to the road; cemetery hours not checked. Parking not checked.',
  [W('Paris Cemetery'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/78001301']],
  brick='?',arch='John McMurtry',archw='National Register form: designed by John McMurtry of Lexington',
  stone='Paris Cemetery, Incorporated, January 30, 1837',stonew='National Register form quotes the marble plaque over one of the small arches'),

N('colville-covered-bridge','Colville Covered Bridge','Millersburg','ky','landmark','standing',38.32444,-84.20333,'exact','view','drive','','1877–',
  'A 124-foot Burr-truss covered bridge of 1877 over Hinkston Creek, about four miles northwest of Millersburg. Wikipedia counts it one of 13 covered bridges left of more than 400 in Kentucky. Its builders used yellow poplar, then thought nearly indestructible when kept dry under a roof. It was listed on the National Register in 1974.',
  'The bridge is 18 feet wide and stands 28 feet above the creek, with multiple king-post trusses and panel posts about 10 feet apart, set in farm country. Wikipedia says traffic on it is mainly local residents and farm vehicles.',
  'One of Kentucky\'s last 13 covered bridges, over Hinkston Creek.',
  'On the public Colville Pike, so it is seen and crossed from the road; a one-lane bridge on a farm road, so park off the roadway. Owner not checked.',
  [W('Colville Covered Bridge'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/74000850']],
  conf='mixed',brick='no',bcol='none'),

N('cane-ridge-meeting-house','Cane Ridge Meeting House','Paris','ky','worship','standing',38.21264,-84.11919,'exact','open','drive','','1791–',
  'A log meeting house of 1791, one of the oldest church buildings in Kentucky and the largest one-room log structure. In 1801 the local Presbyterian congregation hosted a frontier revival here that Wikipedia says drew nearly 10,000 people. In 1804 ministers signed "The Last Will and Testament of the Springfield Presbytery" here; the Disciples of Christ, the Churches of Christ and the Christian Churches trace their start to that movement.',
  'In the 1930s a stone memorial building was put up around the original log house, which can be seen inside it. Wikipedia says the church is still used for worship. AAA notes a small museum and a pioneer cemetery on the grounds.',
  'The log church that held a revival of 10,000 in 1801, now sheltered inside a stone case.',
  'Address 1655 Cane Ridge Road, about nine miles east of Paris. Directory listings give conflicting hours (9 a.m. to 5 p.m., days not stated) and one says a curator gives guided tours by appointment; the site\'s own page could not be opened, so call before going. Parking not checked.',
  [W('Cane Ridge Meeting House'),['Cane Ridge Rural Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/02001463']],
  brick='no',bcol='none',hours='?'),

N('coopers-run-baptist-church','Cooper\'s Run Baptist Church','Shawhan','ky','worship','standing',38.25365,-84.27343,'exact','view','drive','','1803–',
  'The congregation was organized in 1787, and this two-story, three-bay stone church was built in 1803, an early stone church. It was listed on the National Register in 1983 with other early stone buildings of central Kentucky. The form for it is a photograph sheet with almost no text, so details beyond Wikipedia\'s are not checked.',
  'An early stone church. Interior not checked.',
  'A Baptist congregation of 1787 and its stone church of 1803.',
  'Owned by the congregation; look from the road. Services and visiting hours not checked. Parking not checked.',
  [W('Cooper\'s Run Baptist Church'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/83002559']],
  brick='no',bcol='none'),

N('johnstons-inn-paris','Johnston\'s Inn','Paris','ky','hotel','standing',38.22046,-84.35074,'exact','view','drive','','1811–',
  'A tavern is said to have stood here by 1790, kept by Captain Robert Johnston and his wife Peggy, a veteran of the Revolution; a map of 1784 already marks "Capt. Johnston\'s". Their son William made the inn famous. The Park Service record gives 1811 as its significant date. William Johnston gave it to his daughter and son-in-law in 1827 and moved to Missouri, but was brought back to be buried in an unmarked grave in the orchard. The Clay family owned it from 1832 and the Hayden and Parrish families after 1956 and 1961.',
  'A two-story Federal-style building with brick walls laid in Flemish bond on a fieldstone foundation, a five-bay main block, a three-bay ballroom wing, two doors with bold Federal detail, and a cemetery enclosed by a low stone wall to the southwest. The form notes that the windows are now vinyl replacements and a "ghost" of an early porch shows above the first-story windows. The inn lies in the Cooper\'s Run Rural Historic District, about five miles west of Paris on the Georgetown-Paris Pike.',
  'A tavern on the old Georgetown road that opened in the 1790s and is a farmhouse today.',
  'A private property on 32 acres, listed for its one-acre yard only. Look from the pike and do not enter. Parking not checked.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/08000209']],
  brick='?'),

N('airy-castle-paris','Airy Castle','Shawhan','ky','landmark','standing',38.29569,-84.27622,'site','view','drive','','1872–',
  'George W. Bowen, a Civil War veteran, landowner, stock grower and distiller, built this Victorian country villa in 1872 on a hilltop about five miles north of Paris and named it Airy Castle. The Park Service form calls it a large Italianate villa with touches of French Second Empire and perhaps Tudor Revival, reportedly designed by Bowen himself. An 1873 newspaper said that from its belvedere you could see the church spires of Paris and the monuments of Battle Grove Cemetery near Cynthiana.',
  'Two main stories over a high basement with a huge attic, wide eaves on paired openwork brackets, and porches, bays and gables different on each side. The form says the interior is remarkably intact, with bold unpainted woodwork, plaster ceilings, some frescoed ceilings and original "German Silver" hardware, and that a servants\' quarters and a stable-barn from an 1882 lithograph survive.',
  'A hilltop Italianate villa of 1872 that its builder called a castle.',
  'Private; look from the public road and do not enter. Owner not checked; parking not checked. Red-brown brick walls (seen in a photograph on Wikimedia Commons).',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/76000845']],
  brick='yes',bcol='red',arch='George W. Bowen',archw='National Register form: reportedly designed by Bowen himself',builder='George W. Bowen'),

N('loudoun-hall-paris','Loudoun Hall','Paris','ky','landmark','standing',38.09625,-84.22012,'exact','view','drive','','1812–1850',
  'The Grimes family left Loudoun County, Virginia, in 1798 for Bourbon County, where they first built a two-story log house that burned in 1925. Sylvester Grimes then built a four-room Federal brick house, dated 1812, and his son John added a five-bay frame Greek Revival block in 1850, making the brick part an ell. The Grimeses raised shorthorn cattle, and the form says descendants still owned and farmed 350 of the original 750 acres.',
  'The Federal rooms keep chair rails and incised mantels, though one room was taken down, porches were added and the roof raised. The Greek Revival block shows monumental effect from one classical order and little ornament.',
  'A Federal brick farmhouse of 1812 with a Greek Revival front of 1850, still on its cattle farm.',
  'Private farm, remaining in the Grimes family at the time of the form; look from the road and do not enter. Owner now not checked; parking not checked.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/78001303']],
  brick='some',builder='Sylvester Grimes (1812 brick house); John Grimes (1850 addition)',archw='National Register form: built by Sylvester Grimes, addition by his son John'),
]

PIN_NOTES={
 'duncan-tavern-paris':'The National Register point sits on the tavern at High Street and Main.',
 'bourbon-county-courthouse-paris':'The National Register point fell on the street beside the courthouse; the pin was moved onto the domed building on the aerial.',
 'paris-depot-paris':'The National Register point fell about 75 m east of the depot; the pin was moved onto the red-roofed depot beside the tracks on the aerial, matching Wikipedia\'s coordinate.',
 'paris-cemetery-gatehouse':'The National Register point, moved a few metres onto the gate lodges beside South Main Street on the aerial.',
 'colville-covered-bridge':'Wikipedia\'s coordinate; the National Register point lies about 40 m north, off the creek.',
 'cane-ridge-meeting-house':'The Wikipedia coordinate, on the stone building that covers the log meeting house.',
 'coopers-run-baptist-church':'The National Register point, on the church.',
 'johnstons-inn-paris':'The National Register point, on the inn.',
 'airy-castle-paris':'The National Register point fell in a farmyard. The pin was moved to the largest house of the group west of it, which is the likeliest match to the villa in photographs, but the house is not certain.',
 'loudoun-hall-paris':'The National Register point, on the house.',
}
