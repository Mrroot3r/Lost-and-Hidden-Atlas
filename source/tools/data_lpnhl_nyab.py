# National Historic Landmarks of New York State outside New York City, second part of the list (H to W): the ones the Atlas lacked.
# Read from Wikipedia, the National Register records and Landmark forms, and the pages of New York State Parks, the Palisades
# Parks Conservancy, the Stepping Stones Foundation, the Long Island Maritime Museum, Westchester County Parks, the West Point
# garrison and visitors center, and the National Trust.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpnhl_nyab','label':'National Historic Landmarks, New York, H to W','added':'2026-12-22 17:42'}

PLACES=[
N('irving-langmuir-house-schenectady','Irving Langmuir House','Schenectady','sch','house','standing',42.81515,-73.91958,'exact','view','drive','','c. 1900',
  'A large house of about 1900 in the General Electric Realty Plot, the neighborhood laid out for the company\'s managers and scientists. Irving Langmuir, who worked in the GE research laboratory from 1909 to 1950 and won the 1932 Nobel Prize in Chemistry, moved in in 1919 and lived here until he died in 1957. It was made a National Historic Landmark in 1976.',
  look='A two-and-a-half-storey Colonial Revival house on the east side of Stratford Road, a little north of Rugby Road, with a hipped terra-cotta tile roof, two dormers and a porch on columns over the front door. Interior not checked.',
  hook='The home of a Nobel chemist, on a street General Electric laid out for its own people.',
  accn='A private home at 1176 Stratford Road, not open. Look from the sidewalk; the rest of the Realty Plot is worth the walk.',
  links=[W('Irving Langmuir House'), NR('76001275','Langmuir, Irving, House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('thomas-paine-cottage-new-rochelle','Thomas Paine Cottage and Monument','New Rochelle','midh','house','standing',40.93449,-73.79119,'exact','open','drive','','c. 1793; wing 1804; moved 1908',
  'The home of Thomas Paine, author of Common Sense, from 1802 to 1806, on the farm New York State gave him in 1784 for his part in the Revolution. The farm\'s big stone house burned in 1793 while he was in France, and this small one was built soon after. He was buried on the farm in 1809; ten years later William Cobbett dug up the body and took it to England, where it was lost. When the farm was cut into lots in 1908 the cottage was moved about a quarter of a mile to this corner of it, and it opened as a museum in 1910.',
  look='A small wooden saltbox with a central chimney and a long back roof, the oldest part 16 by 31 feet, with a wing of 1804. The front door and square porch pillars are Greek Revival work of about 1830; the Register form says the floorboards, frame, plaster and chair rails are original. Inside is a Franklin stove said to have been given to Paine by Franklin himself. Close by are the marble Paine monument of 1839 by John Frazee, with a bronze bust added in 1881, the two-storey stone Paine Memorial Building of 1925, and the one-room Sophia Brewster schoolhouse, also moved here.',
  hook='Paine\'s house survived; Paine\'s bones did not stay put.',
  accn='Run as a museum by the Huguenot and New Rochelle Historical Association at 20 Sicard Avenue, by North Avenue. The museum\'s own hours page could not be read: Wikipedia says most Fridays, Saturdays and Sundays, 10 a.m. to 5 p.m., so call 914-633-1776 before going. The monument is the city\'s and stands outdoors by North Avenue. Parking not checked.',
  links=[W('Thomas Paine Cottage'), NR('72000920','Paine, Thomas, Cottage'), ['Thomas Paine Cottage Museum','https://www.thomaspainecottage.org/homepagenovideo.html']],
  conf=None, th=None, thn=None, brick='no', hours='?'),

N('playland-rye','Playland Amusement Park (Rye Playland)','Rye','midh','amuse','standing',40.96628,-73.67391,'site','open','walk','amusements','1928',
  'Westchester County bought out two rough old amusement parks on the Rye shore, burned the wreckage, and opened this one in their place on May 26, 1928, with buildings and grounds designed as one piece by Walker and Gillette and the landscape architect Gilmore Clarke. Wikipedia calls it the first planned amusement park in the country. A fire in 1966 took the fun house and other old rides. It became a National Historic Landmark in 1987 and still belongs to the county, which took back the running of it in 2025.',
  look='Art Deco park buildings and long white colonnades down both sides of a green mall, ending at a 100-foot music tower; behind it a boating lake with a double boathouse, and on the shore a boardwalk and a Spanish Revival bathhouse with two towers. The old rides are the wooden Dragon Coaster, which goes in at a dragon\'s mouth; the Grand Carousel, hand-carved by Charles Carmel, with an Italian Gavioli band organ; and the Derby Racer, a racing carousel with horses by Marcus Illions, one of three left. The Dragon Coaster ran again from May 23, 2026, after two seasons shut; whether the Derby Racer ran in 2026 was not checked.',
  hook='A whole Art Deco amusement park of 1928, still running, with a wooden coaster that dives into a dragon.',
  accn='Westchester County park on Playland Parkway. Entry is free and rides are paid for; parking was $15 a car and $20 on holidays in 2026 (county parks page). Daily hours, and whether the grounds and boardwalk can be walked out of season, were not checked.',
  links=[W('Playland (New York)'), NR('80004529','Playland Amusement Park'), ['Westchester County Parks: Playland\'s 2026 season','https://parks.westchestercountyny.gov/press-releases/playland-park-scheduled-to-open-in-may'],
         ['News 12: Dragon Coaster returns, May 2026','https://westchester.news12.com/dragon-coaster-returns-for-official-opening-of-rye-playland']],
  conf='mixed', th=[40.96792,-73.67504], thn='Playland parking lot', brick='?', hours='2026 season: May 23 to September 13, Wednesday to Sunday after Memorial Day weekend; hours on the park\'s site',
  arch='Walker & Gillette', archw='National Register record (architects Walker & Gillette); Wikipedia says the same, with Gilmore David Clarke for the landscape'),

N('rudolph-oyster-house-west-sayville','Rudolph Oyster House','West Sayville','nyc','industry','standing',40.72238,-73.09575,'exact','open','drive','','1908',
  'William Rudolph, a son of Dutch immigrants who had grown up working the oyster beds of the Great South Bay, built this shed in 1908 to sort, open and pack Blue Point oysters, and he and his sons used it until 1947. In 1974 the maritime museum moved it about 600 feet along the shore to its own waterfront. The Landmark form calls it the only building known to survive from the Great South Bay oyster trade of that time.',
  look='A small gray clapboard building with green trim on wooden piles at the museum\'s dock, 44 and a half by 16 and a half feet. Its west roof has a second roof tucked under the first, with a glass skylight to light the shucking bench. The bench is still there, with the boards behind it that kept sharp shells off the wall, and a pot-bellied stove; the walls are insulated with dried seaweed. It holds an exhibit on the oyster trade.',
  hook='The last oyster-shucking house of the Blue Point boom, insulated with seaweed.',
  accn='On the grounds of the Long Island Maritime Museum, 88 West Avenue, on the water. Admission $10, children and seniors $8 (museum page); the page says to look at its calendar for holiday and weather closings. Whether this building is open every day the museum is was not checked.',
  links=[W('Rudolph Oyster House'), NR('01001052','Rudolph Oyster House'), ['Long Island Maritime Museum: visit','https://limaritime.org/visit.html'], ['Clio: Long Island Maritime Museum','https://theclio.com/entry/134110']],
  conf=None, th=[40.72323,-73.09638], thn='Lot at the museum entrance', brick='?', hours='Monday to Saturday 10 a.m. to 4 p.m., Sunday noon to 4 p.m.',
  builder='William Rudolph', archw='Landmark form: built in 1908 by William Rudolph for his oyster company'),

N('john-philip-sousa-house-sands-point','John Philip Sousa House (Wildbank)','Sands Point','nyc','house','standing',40.84394,-73.73036,'exact','ask','drive','','1907',
  'The home of John Philip Sousa, the march composer and bandleader, until he died in 1932. It was built in 1907 as the summer place of the architect Alexander Buel Trowbridge. Wikipedia gives two dates for Sousa\'s coming, 1912 in one place and 1915 in another; the Register record marks 1915. It is a National Historic Landmark.',
  look='A rambling two-and-a-half-storey frame house in brown stucco under a red tile roof, on a bluff over Manhasset Bay, with a stable and carriage house near the lane and a small teahouse by the water. Interior not checked.',
  hook='Where the March King lived, on a bluff over the bay.',
  accn='A private home on Hicks Lane, not open to the public (Wikipedia, 2026). The house sits back from the lane, and whether any of it shows from a public road or from the water was not checked. Do not go up the drive.',
  links=[W('John Philip Sousa House'), NR('66000532','Sousa, John Philip, House')],
  conf='mixed', th=None, thn=None, brick='no', hours=''),

N('stepping-stones-wilson-house-katonah','Stepping Stones (Bill and Lois Wilson House)','Katonah','midh','house','standing',41.24671,-73.70107,'exact','open','drive','','c. 1920; studio 1940s',
  'Bill Wilson, who helped found Alcoholics Anonymous, and Lois Wilson, who helped found Al-Anon, moved into this summer house of about 1920 in 1941 and made it their home from then on. Lois left it to a foundation she had set up in 1979, and since her death in 1988 it has been kept exactly as she left it. It was made a National Historic Landmark in 2012.',
  look='A brown-shingled Dutch Colonial house with a flared gambrel roof, white trim and bright blue doors on a fieldstone base in the woods. Inside, the Wilsons\' furniture and thousands of their things are where they were, with the kitchen table they brought from Brooklyn, where the talk that led to AA took place in 1934. Up the hill is Bill\'s writing studio, "Wit\'s End", with the desk on which much of the book Alcoholics Anonymous was written.',
  hook='A house left exactly as it was, blue doors, kitchen table and all.',
  accn='Run by the Stepping Stones Foundation, 62 Oak Road; seen only on a tour booked and confirmed ahead (914-232-4822). Check in between noon and 12:30 p.m.; the tour lasts 60 to 90 minutes. No charge, but at least $10 a person is suggested. Parking is limited, and the walk to the studio is over a grass and dirt hill (foundation\'s visitor guide).',
  links=[W('Stepping Stones (house)'), NR('04000705','Stepping Stones (Wilson, Bill and Lois, House)'), ['Stepping Stones: reserve a visit','https://www.steppingstones.org/visit-events/reserve-a-visit/'], ['Stepping Stones: visitor guide','https://www.steppingstones.org/visit-events/visitor-guide/']],
  conf=None, th=None, thn=None, brick='no', hours='Monday to Saturday, one tour at 1 p.m., booked ahead; closed Thanksgiving, Christmas and New Year\'s Day'),

N('stony-point-battlefield-ny','Stony Point Battlefield','Stony Point','midh','fort','marker',41.24145,-73.97352,'site','public','walk','forts','1779; park 1902',
  'The British held this rock over the Hudson in the summer of 1779 with an earth fort and batteries, trees cleared all round. In the night of July 15 to 16 Anthony Wayne\'s men stormed it, and Washington then had the fort destroyed and abandoned. The point was bought for a park in the late 1890s and opened in 1902.',
  look='A paved path loops the point past signs that mark the outer works, the batteries and the spot where Wayne went in, out to the lighthouse of 1826. A stone gateway stands at the entrance and there is a small stone museum. Do not expect a fort: a recent visitor writes that little is left of it, though the 1975 Landmark photographs are captioned as showing its western wall and northwest corner. The museum is dated 1934 by one source and 1936 by another.',
  hook='The rock Mad Anthony Wayne took in the dark, with a lighthouse on top.',
  accn='A state historic site at 44 Battlefield Road, off US 9W and 202. The battlefield is free. Park at the foot of the hill and walk about 300 yards up; there is accessible parking near the museum. No dogs or bicycles. In winter only the grounds open. Closed Thanksgiving, Christmas, New Year\'s Day, Martin Luther King Jr. Day and Presidents\' Day. When the lighthouse can be entered was not checked.',
  links=[W('Stony Point Battlefield'), NR('66000567','Stony Point Battlefield'), ['New York State Parks: Stony Point Battlefield','https://parks.ny.gov/historic-sites/stonypointbattlefield'],
         ['Palisades Parks Conservancy: Stony Point','https://www.palisadesparks.org/stony-point-battlefield-and-lighthouse'], ['Journal of the American Revolution: visiting Stony Point','https://allthingsliberty.com/2018/03/stony-point-battlefield-and-lighthouse-state-historic-site/'],
         ['Uncovering New York: Stony Point Battlefield','https://uncoveringnewyork.com/stony-point-battlefield/']],
  conf='mixed', th=[41.24061,-73.97604], thn='Battlefield parking lot at the foot of the hill', brick='?',
  hours='Mid-April to October: Wed to Sat 9 a.m. to 5 p.m., Sun noon to 5 p.m. (museum Wed to Sat 10 to 4:30). November to mid-April: grounds only, Mon to Fri 10 a.m. to 4 p.m.'),

N('west-point-military-academy-ny','United States Military Academy (West Point)','West Point','midh','school','standing',41.39150,-73.95800,'site','permit','drive','','1778; academy 1802',
  'The Continental Army took this bend of the Hudson in January 1778 and Tadeusz Kościuszko laid out its forts; soldiers have been here ever since. The Military Academy was founded in 1802. After 1902 the Boston firm of Cram, Goodhue and Ferguson gave it the look it has now, gray and black granite in a Gothic manner, crowned by the Cadet Chapel of 1910.',
  look='Granite barracks and halls round the parade ground called the Plain, with the Cadet Chapel on the hill behind. Older work stands among them: the neoclassical Old Cadet Chapel of 1836, taken down and put up again at the cemetery gate when the new one was built, Cullum Hall, and early faculty houses in the Federal style. Fort Putnam, a fort of 1778 rebuilt in 1794 and restored from 1909, stands on the height above, and the links of the Great Chain are at Trophy Point.',
  hook='A Gothic granite fortress of a college, over the river it was built to guard.',
  accn='An active Army post. The visitors center at 2107 New South Post Road, Highland Falls, is outside the gate. West Point Tours runs guided bus tours all year, booked online ahead (from $23 for 75 minutes when read); which buildings a tour stops at was not checked. To go in alone you need a pass from the Visitor Control Center, and at 18 or over a REAL ID or passport; foreign visitors must be escorted. Wikipedia says Fort Putnam opens only in season, when there is staff.',
  links=[W('United States Military Academy'), NR('66000562','U.S. Military Academy'), W('West Point Cadet Chapel'), W('Fort Putnam'), ['West Point garrison: visitor information','https://home.army.mil/westpoint/about/visitor-information'],
         ['West Point Visitors Center','https://www.westpoint.edu/visitors-center'], ['West Point Tours','https://westpointtours.com/tours']],
  conf=None, th=None, thn=None, brick='?', hours='Visitors center daily 9 a.m. to 4:45 p.m., closed federal holidays; Visitor Control Center (passes) daily 6 a.m. to 6 p.m.',
  arch='Cram, Goodhue and Ferguson', archw='Wikipedia: awarded a major construction contract in 1902 that set the neo-Gothic style; other architects worked here too (National Register record: Multiple)'),

N('villa-lewaro-irvington','Villa Lewaro (Madam C. J. Walker Estate)','Irvington','midh','mansion','standing',41.04320,-73.86400,'exact','view','drive','','1916–1918',
  'Madam C. J. Walker, who made a fortune in hair and beauty products for Black women, had this 34-room villa built among the Hudson River estates of the rich. Her architect was Vertner Tandy, the first Black architect licensed in New York. She lived in it for about a year, from May 1918 until she died in May 1919. Enrico Caruso is said to have made up the name from her daughter\'s, Lelia Walker Robinson. The New Voices Foundation bought it in 2018 and means it as a center for women of color in business.',
  look='A long stucco house under a red tile roof, 113 feet by 60, with a two-storey half-round portico on six Ionic columns facing North Broadway. The Register form calls the stucco white; a 1917 newspaper called it cream. Behind it terraces step down to a sunken garden and pool with a pergola on concrete columns. The National Trust says the rooms inside are intact and in good condition.',
  hook='A hair-care fortune\'s mansion among the Hudson estates, by New York\'s first licensed Black architect.',
  accn='Private, at Fargo Lane and North Broadway (US 9). No page read says it is open to visitors. The house stands about 50 yards back from Broadway; look from the public sidewalk or road, and how much shows through the trees in summer was not checked.',
  links=[W('Villa Lewaro'), NR('76001289','Villa Lewaro'), ['National Trust for Historic Preservation: Villa Lewaro','https://savingplaces.org/places/villa-lewaro-madam-c-j-walker-estate'], ['Atlas Obscura: Madam C. J. Walker\'s mansion','https://atlasobscura.com/articles/madam-cj-walker-mansion']],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Vertner Woodson Tandy', archw='National Register form: designed by the black architect Vertner Tandy and completed in 1918'),
]

PIN_NOTES={
 'irving-langmuir-house-schenectady':'OpenStreetMap address point for 1176 Stratford Road; on the leaf-off aerial it falls on a red-roofed house set back on the east side of the road.',
 'thomas-paine-cottage-new-rochelle':'OpenStreetMap point for the museum, moved 8 m onto the small house seen on the leaf-off aerial beside Sicard Avenue.',
 'playland-rye':'Set by eye on the leaf-off aerial in the middle of the mall between the colonnades, about 50 m from the Wikipedia coordinate.',
 'rudolph-oyster-house-west-sayville':'OpenStreetMap building named William Rudolph Oyster House; the leaf-off aerial shows the small building on the dock. Wikipedia\'s coordinate falls on the museum\'s main building, 60 m away.',
 'john-philip-sousa-house-sands-point':'OpenStreetMap building for the house; the leaf-off aerial shows its red tile roof above the beach.',
 'stepping-stones-wilson-house-katonah':'OpenStreetMap address point for 62 Oak Road; on the leaf-off aerial it falls on the main house in the woods, the smaller garage just south-west.',
 'stony-point-battlefield-ny':'Wikipedia coordinate, in the middle of the point between the museum and the lighthouse on the leaf-off aerial; no fort lines can be made out there.',
 'west-point-military-academy-ny':'Set by eye on the leaf-off aerial on the big halls at the south-west corner of the Plain, in the middle of the cadet area.',
 'villa-lewaro-irvington':'OpenStreetMap building; the leaf-off aerial shows the red tile roof and the half-round portico toward North Broadway.',
}
