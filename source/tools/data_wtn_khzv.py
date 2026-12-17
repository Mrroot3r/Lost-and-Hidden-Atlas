# Watertown and Jefferson County, New York: National Register listings the Atlas did not yet have, from the Thousand Islands
# shore (Alexandria Bay, Clayton, Thousand Island Park, Cape Vincent, La Fargeville), Sackets Harbor, Brownville and Evans
# Mills, and two offshore lighthouses in Lake Ontario (Galloo Island and East Charity Shoal).
# Read from Wikipedia and the National Park Service's Register records (the forms themselves are not digitised for these).
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'wtn_khzv','label':'Watertown and Jefferson County, New York','added':'2026-12-17 16:59'}

PLACES=[
N('cornwall-brothers-store-alexandria-bay','Cornwall Brothers\' Store','Alexandria Bay','nny','civic','standing',44.33806,-75.91972,'site','open','walk','','1866',
  'A store built in 1866 on the Alexandria Bay waterfront, a massive two- to two-and-a-half-story building of coursed rubble stone, three bays by seven. From the 1930s it served a run of federal uses: the village post office, the U.S. Customs and Immigration offices and the Coast Guard. It is now a non-profit museum of Alexandria Bay and North Country history.',
  look='The stone store itself, its coursed rubble walls little changed on the outside. Wikipedia says entry to the museum is free; what the rooms hold inside was not checked.',
  hook='A Civil War-era stone store that spent half a century as a border post.',
  accn='A free museum at 2 Howell Place by the village docks (Wikipedia). No page of whoever runs it was read, so its days and season are not known here; park in the village.',
  links=[W('Cornwall Brothers\' Store'), NR('75001191','Cornwall Brothers\' Store')],
  conf=None, th=None, thn=None, brick='no', hours='?',
  arch='Andrew Cornwall; John Walton', archw='National Register record: Architects "Cornwall, Andrew" and "Walton, John"'),

N('holland-library-alexandria-bay','Holland Library','Alexandria Bay','nny','civic','standing',44.33666,-75.91802,'exact','view','walk','','1899',
  'The author Dr. Josiah Gilbert Holland, a summer resident of Alexandria Bay, founded the village library, which was kept in the Westcott Block until that building burned in 1894. Money was raised for a building of its own, finished in 1899 and named for him: a two-story hipped-roof library in a plain local version of the Richardsonian Romanesque. It was a library until 1998, when the Alexandria Bay Chamber of Commerce moved in.',
  look='A compact building about 40 by 44 feet of Theresa-Alexandria Bay red sandstone, with a hipped roof. It is the Chamber of Commerce office; the inside was not checked.',
  hook='A library of the local red sandstone, named for the author who summered here.',
  accn='The Alexandria Bay Chamber of Commerce at 7 Market Street. Look from the street; its office hours were not read.',
  links=[W('Holland Library'), NR('02001330','Holland Library')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='J. B. Reed', archw='National Register record: Architects "Reed, J.B."'),

N('church-of-saint-lawrence-alexandria-bay','Church of Saint Lawrence (Episcopal)','Alexandria Bay','nny','worship','standing',44.33637,-75.92110,'exact','view','walk','','1889–1891',
  'An Episcopal church begun in 1889 in the Shingle Style: a wood-frame church three bays by four on a massive raised stone foundation. Entry porch, nave and chancel are flanked by two matching octagonal wings, one housing the organ pipes and the other the sacristy. The Register record names the architects William P. Wentworth and Albert Bachman.',
  look='Shingled walls on a heavy stone base, with the two eight-sided wings on either side of the chancel. The interior was not checked.',
  accn='The church stands at 7 Fuller Street, at Sisson Street. Look from the street; no service times were read.',
  links=[W('Church of Saint Lawrence'), NR('97000442','Church of Saint Lawrence')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='William P. Wentworth; Albert Bachman', archw='National Register record: Architects "Wentworth, William P." and "Bachman, Albert"'),

N('thousand-island-park-historic-district','Thousand Island Park Historic District','Wellesley Island','nny','town','standing',44.28833,-76.02583,'area','view','drive','','1875–1920',
  'The Rev. J. F. Dayan founded Thousand Island Park in 1875 as a Methodist summer camp meeting on the southwest tip of Wellesley Island, a Chautauqua-like colony round its Tabernacle. Tents on wooden platforms gave way to cottages, and by 1890 there were nearly 600 cottages and 7,000 summer people, landing by steamer at the Pavilion. A fire in 1912 burned the Columbian, the last great hotel, 99 cottages and the business district; about 200 more cottages were later pulled down. In 1895 the Swami Vivekananda spent seven weeks in a cottage here, now the Vivekananda Cottage of the Ramakrishna-Vivekananda Center.',
  look='Streets of Victorian summer cottages: small Gothic "tent" cottages with gingerbread trim grown from the tent platforms, and Gothic Revival, Eastlake, Stick, Shingle and Queen Anne houses, with bungalows built after the 1912 fire. The Pavilion on the river and the Tabernacle at the head of the Park are the landmarks. The building at the four corners burned in 2014 and its smaller replacement opened in 2017.',
  hook='A Methodist tent city that turned into 300 gingerbread cottages, where Vivekananda spent a summer.',
  accn='A seasonal community run by the Thousand Island Park Corporation, reached by County Route 100 from Interstate 81 exit 51 (Wikipedia). The cottages are private homes: look from the streets. Wellesley Island State Park adjoins it to the east.',
  links=[W('Thousand Island Park, New York'), NR('82001177','Thousand Island Park Historic District')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('clayton-historic-district','Clayton Historic District','Clayton','nny','town','standing',44.24194,-76.08944,'area','public','walk','','1854–1925',
  'The heart of Clayton by the St. Lawrence, listed in 1985 and enlarged in 1997: the buildings along James Street (203 to 215 and 200 to 326) and Riverside Drive (500 to 544 and 507 to 537), dated 1854 to 1925 and mostly Italianate and Romanesque in the Register record. Inside it is the separately listed Capt. Simon Johnston House at 507 Riverside Drive, an Italianate house of 1880 to 1882 that the record credits to Albert Kenyon. The village is also home to the Antique Boat Museum and the Clayton Opera House.',
  look='Two streets of nineteenth- and early twentieth-century commercial blocks and houses facing the St. Lawrence. Which buildings are which, and their materials, were not checked here.',
  accn='The streets are the village\'s public streets and the buildings along them are privately owned; park on the street or in the village lots by the river.',
  links=[W('Clayton Historic District (Clayton, New York)'), NR('85002368','Clayton Historic District'), NR('82003358','Johnston, Capt. Simon, House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('fairview-manor-clayton','Fairview Manor (Longue Vue Manor)','Clayton','nny','landmark','standing',44.22268,-76.12161,'area','ask','drive','','1937',
  'A summer retreat built in 1937 for Carl Zimmerman on the St. Lawrence below Clayton, a European castle or manor house with a French flavour. It was later Our Lady of Fairview and then the Fairview Manor Restaurant and Lodge, and by 2011 it had been shut for years, overgrown and falling into disrepair. In 2014 new owners bought 7.6 acres with the manor, the chapel and nearby cottages and restored it, with a composite roof in place of the original slate and new windows copying the old.',
  look='The French eclectic manor house, its chapel and guest cottages on the river front. Wikipedia says the interior was renovated in keeping with its history; it was not seen here.',
  hook='A 1937 riverside castle that sat empty for eight years.',
  accn='Private property, not a public site. No source read says whether it can be seen from the road; do not go onto the grounds.',
  links=[W('Fairview Manor'), NR('07000866','Fairview Manor')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('st-vincent-of-paul-church-cape-vincent','St. Vincent of Paul Catholic Church','Cape Vincent','nny','worship','standing',44.12444,-76.34000,'area','view','walk','','1858',
  'A Catholic church of 1858 in Cape Vincent. It is Gothic Revival, of limestone, with a later side wing, and belongs to the Diocese of Ogdensburg.',
  look='A one-story gabled limestone church with a three-stage tower: a limestone base, a wooden middle stage and a domed cupola with a round finial and a plain cross. A modern side wing is attached. The interior was not checked.',
  accn='On Kanady Street in the village. Look from the street; no Mass times were read.',
  links=[W('St. Vincent of Paul Catholic Church'), NR('85002477','St. Vincent of Paul Catholic Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('first-presbyterian-cape-vincent','First Presbyterian Society of Cape Vincent (United Church)','Cape Vincent','nny','worship','standing',44.12782,-76.33500,'site','view','walk','','1832',
  'A limestone Federal-style meeting house of 1832, now the United Church of Cape Vincent. A wood-frame narthex and tower with Gothic Revival touches were added in 1884, and the main block was rebuilt inside and out in 1882, 1892 and 1914; a meeting hall followed in 1959.',
  look='The one-and-a-half-story limestone main block behind its wooden two-and-a-half-story tower front. The interior was not checked.',
  accn='At 260 East Broadway. Look from the street; no service times were read.',
  links=[W('First Presbyterian Society of Cape Vincent'), NR('12001258','First Presbyterian Society of Cape Vincent')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('general-sacket-house-cape-vincent','General Sacket House','Cape Vincent','nny','landmark','standing',44.12167,-76.33111,'area','view','drive','','1872–1875',
  'A 25-room Second Empire house built from 1872 to 1875 for Brigadier General Delos B. Sacket, named in the Register record, which credits the design to Fred A. Johnson. It is three stories and three bays wide, with a two-story rear wing.',
  look='A mansard roof pierced by round-headed dormers over the three-story main block, and the original two-story carriage house on the property. The interior was not checked.',
  accn='A private house on James Street (the record gives 4407 James Street). Look from the road.',
  links=[W('General Sacket House'), NR('85002464','Sacket, General, House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Fred A. Johnson', archw='National Register record: Architects "Johnson, Fred A."'),

N('roxy-hotel-cape-vincent','Roxy Hotel','Cape Vincent','nny','hotel','standing',44.12750,-76.33778,'site','view','walk','','1894',
  'A red brick hotel of 1894 that Wikipedia says has stayed in use as a hotel and a centre of the village\'s tourist trade ever since. It has a three-story main block eight bays long and a two-story side wing of four bays. Michael Treanor restored it in 2011 with 16 rooms and an Irish pub, Monaghan\'s.',
  look='The red brick main block and lower wing on Broadway. Whether the hotel and pub are open now was not checked.',
  accn='At 310 Broadway. Look from the street; no page of the hotel was read.',
  links=[W('Roxy Hotel (Cape Vincent)'), NR('85002472','Roxy Hotel')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours=''),

N('elisha-camp-house-sackets-harbor','Elisha Camp House','Sackets Harbor','nny','landmark','standing',43.94864,-76.11769,'exact','view','walk','','1808–1815',
  'A Federal house of about 1808 to 1815 in Sackets Harbor, named for Elisha Camp; the Register record names Barnabus Waterman as its architect. Wikipedia calls it a remarkably well preserved example of an elegant Federal dwelling.',
  look='Two and a half stories of red brick with flat geometric carving, Adamesque ornament, Palladian windows and elliptical fanlights. The interior was not checked.',
  accn='A private house at 310 General Smith Drive. Look from the street; the battlefield and the Union Hotel are a few minutes\' walk west.',
  links=[W('Elisha Camp House'), NR('73001196','Camp, Elisha, House')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Barnabus Waterman', archw='National Register record: Architects "Waterman, Barnabus"'),

N('st-pauls-church-brownville','St. Paul\'s Church (Episcopal)','Brownville','nny','worship','standing',44.00445,-75.98135,'site','view','walk','','1820',
  'An Episcopal church built about 1820 and consecrated in 1828. It is a timber-framed Federal church whose walls are native limestone coated in stucco. Its last service was held on November 7, 2021.',
  look='Stuccoed limestone walls and a tall steeple: a square base under a three-stage eight-sided spire. Closed since 2021; the interior was not checked.',
  accn='At 210 Washington Street. A closed church: look from the street. The Jacob Brown Mansion is a short walk away.',
  links=[W('St. Paul\'s Church (Brownville, New York)'), NR('96000960','St. Paul\'s Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('leray-hotel-evans-mills','LeRay Hotel (Hoover Brick Hotel)','Evans Mills','nny','hotel','standing',44.08778,-75.80778,'site','view','drive','','1827–1828',
  'A two-story Federal brick hotel with a shingled gable roof, completed in 1828 at Evans Mills; the Register record names Capt. John Hoover. A legend says it was where John Van Buren, the president\'s son, lost his mistress, said to be a descendant of Amerigo Vespucci, to George Parish of Ogdensburg at cards; Wikipedia calls the story unproven and almost certainly untrue.',
  look='The brick hotel at the corner of Main and Noble streets. Its present use and interior were not checked.',
  hook='The hotel where a president\'s son is said to have lost his mistress at cards.',
  accn='At Main and Noble streets in the village. Look from the street.',
  links=[W('LeRay Hotel'), NR('82001175','LeRay Hotel')],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='John Hoover', archw='National Register record lists "Hoover, Capt. John" under Architects; Wikipedia gives the name Hoover Brick Hotel'),

N('la-farge-land-office-la-fargeville','La Farge Land Office (Orleans Hotel)','La Fargeville','nny','civic','standing',44.19306,-75.96750,'area','view','drive','','1825',
  'About 1825 the French merchant and land speculator John La Farge built this limestone Federal building at the hamlet that took his name, as his land office, house and a hotel. He used it until he went back to New York City in 1838; it was later known as the Orleans Hotel.',
  look='Two stories of limestone, five bays by three, side-gabled, with a one-and-a-half-story stone wing behind and a one-story wooden addition of 1910. The interior was not checked.',
  accn='At the southwest corner of Main and Mill streets in La Fargeville. Look from the street.',
  links=[W('La Farge Land Office'), NR('96000668','La Farge Land Office')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('galloo-island-light','Galloo Island Light','Galloo Island','nny','light','standing',43.88833,-76.44500,'area','boat','boat','','1820–1867',
  'Congress set aside money in 1818 for a light on Galloo Island, six miles off the Jefferson County shore, to mark the shoals at the way into Sackets Harbor and the St. Lawrence; the first light was lit in 1820 and the present tower finished in 1867. It was automated in 1963. Wikipedia says the station was later abandoned and the tower and keeper\'s house auctioned by the federal government in 2000, and gives both a company and a private person as owners of the island; it stands empty.',
  look='A conical tower of gray limestone lined with brick, about 55 to 60 feet high, joined by a passage to the keeper\'s house, with an assistant keeper\'s dwelling 50 feet to the northwest. Seen only from the water.',
  hook='Lake Ontario\'s first lighthouse, standing empty on a private island.',
  accn='The island has no harbour and is privately owned; the Coast Guard keeps the right to reach the light. Not open to visitors: see it from a boat offshore.',
  links=[W('Galloo Island Light'), NR('83001682','Galloo Island Light')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('east-charity-shoal-light','East Charity Shoal Light','Cape Vincent','nny','light','standing',44.03667,-76.48167,'exact','boat','boat','','1877',
  'A cast-iron tower that first stood at Vermilion, Ohio, from 1877 until an ice storm damaged it in 1929, and was set on a new concrete pier on Charity Shoal in 1935, after ships had kept running onto the shoal. Wikipedia says the tower was cast from obsolete cannon recast after the Battle of Fort Sumter. The federal government sold it at auction in 2009 to a private buyer who meant to make it a holiday home; the Coast Guard still runs the light.',
  look='A white three-story octagonal cast-iron tower with a black lantern on a one-story round concrete deckhouse, on a 50-foot square concrete pier on a timber crib, 56 feet in all. It sits on the rim of a sunken round crater that may have been made by a meteorite.',
  hook='An Ohio lighthouse moved to Lake Ontario, said to be cast from Civil War cannon.',
  accn='Privately owned and not open to the public. Wikipedia says it can be seen from Tibbetts Point Lighthouse on a clear day; closer only by boat.',
  links=[W('East Charity Shoal Light'), NR('08000231','East Charity Shoal Light')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='U.S. Bureau of Lighthouses', archw='National Register record: Architects "U.S. Bureau of Lighthouses"'),
]

PIN_NOTES={
 'cornwall-brothers-store-alexandria-bay':'Wikipedia\'s point for the store; the aerial shows it on a building beside the village dock.',
 'holland-library-alexandria-bay':'OpenStreetMap\'s building named Chamber of Commerce Alexandria Bay at 7 Market Street; the aerial shows it on that building.',
 'church-of-saint-lawrence-alexandria-bay':'OpenStreetMap\'s Saint Lawrence Episcopal Church at 7 Fuller Street; the aerial shows it on a building above the harbour.',
 'thousand-island-park-historic-district':'The district point in Wikipedia\'s infobox, in the middle of the Park.',
 'clayton-historic-district':'Wikipedia\'s point for the district; the aerial shows it at the James Street corner by the river front blocks.',
 'fairview-manor-clayton':'Wikipedia\'s point for the manor; the aerial shows it on a road through trees by the river, and the manor house could not be picked out, so it is marked as the area.',
 'st-vincent-of-paul-church-cape-vincent':'Wikipedia\'s point for the church; on the aerial it falls on a lawn inside a loop drive, with buildings to the east, and the church could not be told apart, so it is marked as the area.',
 'first-presbyterian-cape-vincent':'OpenStreetMap\'s address point for 260 East Broadway; the aerial shows it on a large pale-roofed building, taken to be the church and its 1959 hall.',
 'general-sacket-house-cape-vincent':'Wikipedia\'s point for the house; on the aerial it falls in trees west of James Street with houses nearby, so it is marked as the area.',
 'roxy-hotel-cape-vincent':'Wikipedia\'s point for the hotel; on the aerial it is at a street corner beside a long commercial block on Broadway.',
 'elisha-camp-house-sackets-harbor':'OpenStreetMap\'s address point for 310 General Smith Drive; the aerial shows it on a large house in its own grounds.',
 'st-pauls-church-brownville':'OpenStreetMap\'s address point for 210 Washington Street; on the aerial it is at a street corner beside a long building taken to be the church.',
 'leray-hotel-evans-mills':'Wikipedia\'s point for the hotel; the aerial shows it on a building at a street corner.',
 'la-farge-land-office-la-fargeville':'Wikipedia\'s point for the land office; on the aerial it falls on an open lot west of the main road with buildings to the southeast, so it is marked as the area.',
 'galloo-island-light':'Wikipedia\'s point for the light, at the shore of the southwest end of the island; the aerial shows buildings just inland, which could not be told apart, so it is marked as the area.',
 'east-charity-shoal-light':'Wikipedia\'s point for the light, on its pier in the lake; the aerial came back empty twice (open water, about 9 miles offshore), so the pin was not checked on a picture.',
}
