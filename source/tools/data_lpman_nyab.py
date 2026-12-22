# Historic mansions, Glen Cove, Long Island, New York: the rows of Wikipedia's list of historic mansions in the United States that
# the Atlas lacked and that a second source could be read for. The Pratt family's Welwyn, The Braes, The Manor, Killenworth and
# Poplar Hill; Woolworth's Winfield Hall; Salutation on its private island; Cedarcroft and Mayhasit.
# Read from Wikipedia, the National Register record for the Woolworth Estate, the Glen Cove Public Library's local history pages,
# Nassau County, the Holocaust Memorial and Tolerance Center, Webb Institute, Preservation Long Island's 2005 survey of the county's
# houses, the Cultural Landscape Foundation, American Aristocracy, Long Island Press, Untapped New York, Atlas Obscura, a hotel booking
# page, a sale listing and Half Pudding Half Sauce.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

LIB=['Glen Cove Public Library: Pratt family mansions','https://www.glencovelibrary.org/local-history/digital-exhibits-i/pratt-family-mansions-2/']
TCLF=['The Cultural Landscape Foundation: Welwyn Preserve','https://www.tclf.org/welwyn-preserve']

BATCH={'key':'lpman_nyab','label':'Historic mansions, New York (Glen Cove)','added':'2026-12-22 16:17'}

PLACES=[
N('welwyn-glen-cove','Welwyn (Holocaust Memorial and Tolerance Center)','Glen Cove','nyc','mansion','standing',40.88409,-73.64156,'exact','open','walk','','1900s; remodeled about 1920',
  'The estate of Harold Irving Pratt, one of the sons of the oil man Charles Pratt, and his wife Harriet, a keen gardener. Sources date the house to 1902, 1904 or 1906 and agree that it was made over about 1920. Harriet Pratt left the estate to Nassau County, which took it over after her death in 1969; the mansion was neglected for some thirty years, with the sheriff\'s department training in it for ten of them. A Holocaust memorial center was given the house in 1992 and opened its museum in 1994.',
  look='A Georgian house with a restored garden on its west side, now a memorial to the children killed in the Holocaust. A 2005 survey of the county\'s houses found wood paneling, early doors and glazed terra-cotta tiles inside and the kitchen wing largely unaltered. Around it are 204 acres with four marked nature trails through woods and salt marsh to the shore of the Sound. Atlas Obscura in 2017 described the estate\'s greenhouses standing without their glass, overgrown and painted with graffiti. The 2005 survey found a tennis building with half its roof gone and crumbling walls, fenced off as dangerous, and several boarded outbuildings, one of them close to a ruin; how they stand today was not checked.',
  hook='A Pratt oil mansion you can walk into, with a wild shore preserve round it.',
  accn='Owned by Nassau County, at 100 Crescent Beach Road. The museum charges $10, or $5 for seniors, students and veterans, and asks visitors to call ahead; days and prices are from its own page. Parking in the preserve is free. No dogs. Keep out of the fenced tennis building and the shut outbuildings.',
  links=[W('Holocaust Memorial and Tolerance Center of Nassau County'),W('Welwyn Preserve'),['Museum: questions and hours','https://hmtcli.org/faqs'],['Nassau County: Welwyn Preserve','https://nassaucountyny.gov/2927/Welwyn-Preserve'],['Preservation Long Island: Nassau County historic houses, 2005 (PDF)','https://preservationlongisland.org/wp-content/uploads/2017/12/pli_reports_Nassau-County-2005-sm.pdf'],['Atlas Obscura: Welwyn Preserve','https://atlasobscura.com/places/welwyn-preserve'],TCLF],
  conf='mixed', th=[40.88329,-73.64184], thn='Welwyn Preserve parking', brick='?', hours='Museum: Monday to Friday 10 a.m. to 4:30 p.m., Saturday and Sunday noon to 4 p.m.',
  arch='Babb, Cook & Willard; Delano & Aldrich', archw='Wikipedia: designed by Babb, Cook & Willard, renovated in 1920 by Delano & Aldrich'),

N('winfield-hall-glen-cove','Winfield Hall (Woolworth Estate)','Glen Cove','nyc','mansion','standing',40.87566,-73.64384,'exact','ask','drive','','1916–1917',
  'Frank W. Woolworth, of the five-and-ten-cent stores, bought an estate here in 1914; its house burned in 1916 and he put up this one in its place, clad in marble. Sources give its finish as 1916 or 1917, and its cost as nine or ten million dollars. He died in it in 1919. It was later a research laboratory for a metals company and, from 1963, a business school for young women, and it has been in private hands since 1978. A fire on January 28, 2015 ran from the first floor to the attic. It was sold in February 2022 for $8.25 million, to a buyer said to be set on restoring it.',
  look='A 56-room Italian Renaissance house faced in marble, with a flat roof, a central entrance portico and wings on both sides; its pink marble staircase alone is said to have cost two million dollars. The listing also covers the entrance arch, a large garage, two greenhouses and a tea house. A 2021 account says the fire damage had been repaired for the most part. The grounds round it show on aerial photographs as bare, regraded earth.',
  hook='The dime-store king\'s marble palace, with a two-million-dollar staircase.',
  accn='Private and not open to visitors, at 77 Crescent Beach Road. Do not go in at the gate. How much shows from the road was not checked.',
  links=[W('Woolworth Estate'),NR('79001593','Woolworth Estate'),['Long Island Press, October 2020','https://longislandpress.com/2020/10/01/historic-woolworth-estates-winfield-hall-listed-for-sale-in-glen-cove'],['Long Island Press, February 2022','https://longislandpress.com/2022/02/21/glen-cove-estate-in-taylor-swift-music-video-sells-for-8-25m'],['Untapped New York: Winfield Hall','https://untappedcities.com/2021/06/16/winfield-hall-woolworth-mansion/'],['American Aristocracy: Winfield Hall','https://americanaristocracy.com/houses/winfield-hall']],
  conf='mixed', brick='no',
  arch='C. P. H. Gilbert', archw='National Register record: Gilbert, Charles P.H.'),

N('the-braes-webb-institute-glen-cove','The Braes (Webb Institute)','Glen Cove','nyc','mansion','standing',40.88449,-73.64477,'exact','ask','drive','','1912',
  'The largest of the Pratt family\'s houses at Glen Cove, built for Herbert L. Pratt, a son of the oil man Charles Pratt. He had put up a Georgian house here in 1902, had most of it torn down about ten years later, and used the same architect, James Brite, for this one. Webb Institute, a free college of naval architecture, bought it in November 1945 and began classes here in April 1947.',
  look='A 40,000-square-foot Jacobean house on three terraces above Long Island Sound, used for classrooms, student rooms and offices. The one wing kept from the 1902 house was moved to the southeast and still stands; the college calls it the White House. The English dining room of 1611 that Pratt installed is gone from here: he left it to Amherst College, where it is shown in the Mead Art Museum. The house played Wayne Manor in Batman Forever, Batman & Robin and the series Gotham.',
  hook='Batman\'s Wayne Manor is a free college for ship designers.',
  accn='A working private campus at 298 Crescent Beach Road, not open for casual visits. Webb gives tours by request on weekdays between 9 a.m. and 3 p.m. to people thinking of applying and their families; ask before you come for any other reason.',
  links=[W('The Braes'),W('Webb Institute'),W('Rotherwas Room'),['Webb Institute: visit','https://webb.edu/admissions/visit-webb'],['Oculus: Webb Institute, 2022','https://oculus.aiany.org/oculus-summer-2022/street-level-webb-institute/'],LIB],
  brick='?',
  arch='James Brite', archw='Wikipedia: both houses were designed by James Brite of the firm of Brite & Bacon; the Glen Cove Public Library also names James Brite'),

N('the-manor-glen-cove','The Manor (The Mansion at Glen Cove)','Glen Cove','nyc','mansion','standing',40.88562,-73.62891,'exact','open','drive','hotels','1910',
  'Built for John Teele Pratt, a son of the oil man Charles Pratt, and his wife Ruth Baker Pratt, on a 55-acre estate. After Ruth Pratt died in 1965 it was turned into one of the first conference-center hotels in the country, which opened in 1967. It is a hotel still, much added to, and was used in the filming of North by Northwest and Sabrina.',
  look='A brick Georgian house with a two-story portico at the entrance and, inside, a double staircase, imported paneling and old fixtures. The guest wings are later: the hotel has 187 rooms.',
  hook='The Long Island mansion of North by Northwest takes overnight guests.',
  accn='A working hotel and conference center at 200 Dosoris Lane, taking bookings in 2026. Its own page, last kept up in 2018, says its restaurant was for local people as well as guests; whether that still holds was not checked, so ask at the desk.',
  links=[W('The Manor (Glen Cove, New York)'),LIB,['Glen Cove Public Library: The Manor, photograph record','https://glencovelibrary.pastperfectonline.com/photo/90E7A6F8-2CE4-4B37-B8B0-429791288381'],['Untapped New York: Glen Cove Mansion','https://untappedcities.com/2022/03/30/gold-coast-mansions-long-island/6/'],['Booking page','https://www.hotels.com/ho204898/the-mansion-at-glen-cove-glen-cove-united-states-of-america/'],['The Mansion at Glen Cove','https://www.glencovemansion.com/'],['Farmingdale local history: The Mansion at Glen Cove','https://farmingdalelocalhistory.blogspot.com/2024/01/the-mansion-at-glen-cove.html']],
  brick='?', hours='?',
  arch='Charles A. Platt', archw='Wikipedia and Untapped New York: designed by Charles Platt'),

N('killenworth-glen-cove','Killenworth','Glen Cove','nyc','mansion','standing',40.8835,-73.63479,'exact','ask','drive','','1912',
  'Built for George Dupont Pratt, a son of the oil man Charles Pratt, in place of a house of about 1897, and named the best country house of its year by the American Institute of Architects. The Soviet Union bought it in 1946 as a country retreat for its delegation to the United Nations, and the Russian mission still has it. Crowds are said to have thrown tomatoes at Khrushchev\'s cars here in 1960, and in 1982 the city took away the Soviets\' beach, golf and tennis permits in a quarrel over taxes and spying, giving them back in 1984.',
  look='A 39-room Tudor house. One account describes a front of seam-faced granite and another says it was rebuilt in brick. The gardens by James Greenleaf were counted his best work; their state now was not checked.',
  hook='The Pratt mansion Khrushchev came to in 1960, still a Russian retreat.',
  accn='Closed. It belongs to the Russian Federation, is used by its United Nations mission, and lies off Dosoris Lane. Do not enter the grounds. How much shows from the road was not checked.',
  links=[W('Killenworth'),LIB,['Glen Cove Public Library: Killenworth, photograph record','https://glencovelibrary.pastperfectonline.com/photo/A2FE0123-4B7A-4EC4-B773-428820346830'],TCLF],
  conf='mixed', brick='?',
  arch='Trowbridge and Ackerman', archw='Wikipedia and the Glen Cove Public Library: Trowbridge and Ackerman'),

N('poplar-hill-glen-cove','Poplar Hill (Glengariff)','Glen Cove','nyc','mansion','standing',40.88286,-73.63655,'exact','ask','drive','','1925',
  'Built for Frederic B. Pratt, a son of the oil man Charles Pratt, in place of his house of about 1898. He is said to have wanted comfort inside rather than show, to keep away from notice. It became a nursing home soon after he died in 1945 and stood empty for a while after a new building went up in 1971. When decorators opened it for a show house in 1974, they went up to a floor they had been asked to leave alone and found surveillance equipment trained on the Soviet estate next door.',
  look='A 21-room house in the French Renaissance style, on the highest ground in Glen Cove. One account says it was built in brick. It was made over as a rehabilitation center in 2011, and the main lobby has a marble floor and paneled walls.',
  hook='A mansion where decorators walked in on the equipment watching the Russians next door.',
  accn='A working rehabilitation and nursing center off Dosoris Lane, not a place to tour. Ask at the center before you go in or walk the grounds.',
  links=[W('Poplar Hill (Glen Cove, New York)'),LIB,['Patch: the former Pratt estate, 2010','https://patch.com/new-york/glencove/former-pratt-estate-the-glengariff-healthcare-center'],TCLF],
  brick='?',
  arch='Charles A. Platt', archw='Wikipedia and the Glen Cove Public Library: Charles A. Platt'),

N('salutation-glen-cove','Salutation','Glen Cove','nyc','mansion','standing',40.89319,-73.63992,'exact','ask','drive','','1919–1929',
  'The house of Junius Spencer Morgan III, of the banking family, on West Island (Dosoris Island). His father J. P. Morgan Jr. had his own mansion, Matinecock Point, now gone, on East Island. Sources disagree on its age: one has it built in 1919 with an addition finished in 1929, another has it all built in 1928 and 1929. Morgan sold it in 1974. Jacqueline Kennedy rented its guest house, Creek House, in 1964. It is the family mansion in the 1995 film Sabrina.',
  look='A Colonial Revival house of 27,000 square feet, with ironwork by Samuel Yellin and an 80-foot hallway floored in slate and marble. The interior was not checked.',
  hook='A Morgan mansion on its own island, and the house in Sabrina.',
  accn='Private. The whole of West Island is private land joined to the shore by a narrow causeway, and nobody goes on without an invitation. It was offered for sale in 2017; what came of that was not checked.',
  links=[W('Salutation (estate)'),W('Dosoris Island'),['American Aristocracy: Salutations','https://americanaristocracy.com/houses/salutations'],['Long Island Press, October 2017','https://longislandpress.com/2017/10/24/manor-house-on-private-island-in-glen-cove-asks-125m']],
  conf='mixed', brick='?',
  arch='Roger Bullard', archw='Wikipedia and American Aristocracy: Roger H. Bullard'),

N('cedarcroft-glen-cove','Cedarcroft','Glen Cove','nyc','mansion','standing',40.87987,-73.64837,'exact','ask','drive','','1908',
  'The country house of Arthur W. Rossiter, in the Red Spring Colony of Glen Cove. A sale listing dates the design to 1908; Wikipedia\'s list of mansions says 1906. It later belonged to Bouvier Beale, a first cousin of Jacqueline Kennedy and a brother of Little Edie of Grey Gardens.',
  look='A large house among trees, a short way back from the shore of the Sound; Wikipedia\'s list calls it Italian Renaissance in style. Interior not checked.',
  accn='A private home at 12 Ridge Road, not open. Do not go up the drive.',
  links=[['Sale listing for Cedarcroft','https://redfin.com/NY/Glen-Cove/12-Ridge-Rd-11542/home/20480610'],W('List of historic mansions in the United States'),W('Bouvier Beale')],
  conf='mixed', brick='?',
  arch='Albro & Lindeberg', archw='The sale listing: "the renowned architects Albro & Lindeberg"; Wikipedia\'s list of mansions names the same firm'),

N('mayhasit-glen-cove','Mayhasit (Francis L. Hine estate)','Glen Cove','nyc','mansion','standing',40.89263,-73.62662,'exact','ask','drive','','1916–1917',
  'Built for the financier Francis Lyman Hine on 16 acres running from Lattingtown Road to the Sound. The last family left in the late 1950s, and it became the Bayberry Bath and Tennis Club and then the Fiedel Day School. A developer bought it in 1984, planning six apartments in the house and town houses on the grounds, and the estate is now a private group of homes called Longmeadow.',
  look='A brick house under a slate roof, painted from early on: a magazine of 1918 has it straw color with green blinds and white trim, and a later account has it white. The stables, on Lattingtown Road, are a separate home. Interior not checked.',
  hook='From banker\'s mansion to beach club to day school to condominiums.',
  accn='Private homes on Longmeadow Lane, off Lattingtown Road, not open.',
  links=[['Half Pudding Half Sauce: the country house of Francis L. Hine','https://halfpuddinghalfsauce.blogspot.com/2013/02/the-country-house-of-francis-l-hine-esq.html'],['Glen Cove Public Library: Hine estate, photograph record','https://glencovelibrary.pastperfectonline.com/photo/3EF9FB22-CAF7-48A2-B74D-212185596600'],W('List of historic mansions in the United States')],
  conf='mixed', brick='no', bcol='painted',
  arch='Walker & Gillette', archw='Half Pudding Half Sauce and the Glen Cove Public Library: Walker & Gillette'),
]

PIN_NOTES={
'welwyn-glen-cove':'OpenStreetMap has the museum on this building; the aerial shows the big house at the end of its drive with the round garden to the west, and the car park along the drive to the south.',
'winfield-hall-glen-cove':'OpenStreetMap names this building Winfield Hall; the aerial shows the long white-roofed house with a terrace on its west end, among bare graded ground.',
'the-braes-webb-institute-glen-cove':'OpenStreetMap names this building Stevenson Taylor Hall, the college\'s name for the house; the aerial shows the large gabled house beside its walled terrace garden.',
'the-manor-glen-cove':'OpenStreetMap has the hotel here; the aerial shows the long old house with its forecourt on the south and the later guest wings to the north.',
'killenworth-glen-cove':'OpenStreetMap names this building Killenworth; the aerial shows the house among trees with a formal garden on its east side.',
'poplar-hill-glen-cove':'OpenStreetMap has the health care center here; the aerial shows the older slate-roofed L-shaped house round a circular forecourt, north of the flat-roofed modern building.',
'salutation-glen-cove':'OpenStreetMap names this building Salutation; the aerial shows one large house among trees near the west shore of the island.',
'cedarcroft-glen-cove':'OpenStreetMap names the house at 12 Ridge Road Cedarcroft, the address in the sale listing; the aerial shows a large house with a pale forecourt on its north side.',
'mayhasit-glen-cove':'OpenStreetMap names this building Mayhasit, within a few yards of the point a history blog gives; the aerial shows the big old house in the middle of the Longmeadow homes.',
}
