# December 10, 2026: a leads session (tools/leadq.py next 16), places that stood up from the queue.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_fapc','label':'Leads settled: Kimball\'s Store, St. James AME, Temple Emanuel and four more','added':'2026-12-10 21:53'}

PLACES=[
N('goehners-marbleworks-lexington-mo','Goehner\'s Marbleworks','Lexington','mo','industry','standing',39.18438,-93.88457,'site','view','walk','','c. 1857',
  'A one-storey brick stone-carver\'s shop on Franklin Avenue, built about 1857 and one of the earliest businesses in Lexington; the 1980 Register survey of the town counted it among the buildings that show the German hand in the place. Its brick front was first curved and later changed to a stepped gable. The Goehner family\'s house of the same years stands round the corner at 210 South 9th Street.',
  look='The 1980 survey found the original storefront with large nine-light windows, the four-panelled doors and transom, and inset stonework with a niche for a statue in the gable, with carved monuments still standing out front and in the side yard. It was then a home of Goehner descendants. Whether the monuments are still there was not checked. Interior not checked.',
  accn='A private home at 901 Franklin Avenue, inside the Commercial Community Historic District. Look from the street only; owner not checked.',
  links=[L('National Register: Historic Resources of Lexington, Commercial Community Historic District (1980 survey, item 186)','https://npgallery.nps.gov/AssetDetail/NRIS/83001025'),W('Commercial Community Historic District')],
  conf='mixed',brick='?',apart='commercial-community-district-lexington-mo: one building inside the district, which has its own entry'),

N('kimballs-store-anchorage','Kimball\'s Store (Kimball Building)','Anchorage','ak','civic','standing',61.21745,-149.89183,'exact','open','walk','','1915',
  'Irving Kimball, a trader who had been shipwrecked in the Arctic and kept stores in Alaska since the 1900s, bought this lot at Anchorage\'s first townsite auction in 1915 for $500 and put up his two-storey store that summer, opening in November. After he died in 1921 his widow ran it, rebuilding it twice, and their daughter kept a dry-goods and paint store here until her death in 2002. It is the only commercial building from the founding of Anchorage still on its original lot.',
  look='A wood-frame store with a plain false front of bevelled siding that hides a roof sloping from two storeys on the east side to one on the west, and two storefronts under a narrow skirt roof; small rear additions came later, one with a brick chimney of 1948 (Register form). A 2025 travel write-up says a coffee shop, Kobuk Coffee Company, has used it since 2002. Interior not checked.',
  accn='Downtown at 500 and 504 West 5th Avenue, on the street. The coffee shop inside is a private business: its hours were not read on its own page. Street parking downtown.',
  links=[W('Kimball\'s Store'),L('National Register form (1986)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/86001901_text'),L('The Bill Beaver Project: Kimball\'s Store (2025)','https://thebillbeaverproject.com/2025/06/17/kimballs-store/')],
  brick='?',hours='?',builder='Irving L. Kimball',archw='National Register record and form: builder Irving L. Kimball'),

N('temple-emanuel-pearl-street-denver','Temple Emanuel, Pearl Street (former synagogue)','Denver','co','worship','standing',39.74125,-104.98019,'exact','view','walk','','1898–1899, 1924',
  'Congregation Emanuel, founded in 1874 as the first Jewish congregation in Colorado, built its third synagogue here in 1898 to 1899 to designs by John J. Humphreys, and enlarged it in 1924 to designs by Robert T. Wieger. The 1987 Register form calls it the only synagogue in Denver and Colorado in the Eastern-Islamic style. The congregation sold it in 1957 to a Baptist church; the city took it over in 1986, and churches later used it, one also running it as the Temple Events Center. Its owner, Denver Community Church, said in 2022 that it would move and sell the building; who owns it now was not checked.',
  look='The former synagogue in North Capitol Hill, seen from Pearl Street and 16th Avenue. Interior not checked.',
  accn='Privately owned; look from the street. Owner after 2022 not checked. Street parking in the neighbourhood.',
  links=[W('Temple Emanuel (Denver)'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/87001554')],
  brick='no',bcol='maybe',arch='John J. Humphreys; Robert T. Wieger',archw='Wikipedia and the National Register record: Humphreys designed the 1898 building, Wieger the 1924 enlargement'),

N('union-avenue-district-pueblo','Union Avenue Historic Commercial District','Pueblo','co','town','standing',38.26417,-104.61333,'area','public','walk','','1880s',
  'The business street of the old town of South Pueblo, called 5th Street on maps of 1872 and Union Avenue by 1880. It holds 69 buildings counted as historic over 27 acres, among them the Union Depot, the Vail Hotel and the Quaker Flour Mill, and was listed on the National Register in 1983. Many of the buildings went up in the 1880s and were remodelled after floods, above all the great flood of 1921; the city\'s riverwalk, which follows the river\'s old course, has brought the street back to life since about 2000.',
  look='A walkable street of 1880s to 1920s commercial buildings running down to the Union Depot, with the riverwalk beside it. The depot, the Vail Hotel and City Hall have entries of their own on this map.',
  accn='City streets and sidewalks in downtown Pueblo, open to anyone; the buildings are privately owned, and shops and restaurants keep their own hours. Street and lot parking.',
  links=[W('Union Avenue Historic Commercial District')],
  brick='?',apart=['union-depot-pueblo: the depot is one building in the district, with its own entry','vail-hotel-pueblo: one building in the district, with its own entry','pueblo-city-hall-memorial-hall: one building near the district, with its own entry']),

N('atlanta-municipal-auditorium-dahlberg-hall','Atlanta Municipal Auditorium (Auditorium-Armory, now Dahlberg Hall)','Atlanta','ga','civic','standing',33.75361,-84.38444,'site','view','walk','','1909, refaced after 1940',
  'Built with money raised by Atlanta citizens and sold to the city, the Auditorium and Armory was dedicated in 1909, with President-elect Taft dining in the hall later named for him. For about seventy years it held concerts, operas, balls, wrestling, basketball tournaments, the Gone with the Wind ball of 1939 and Muhammad Ali\'s 1970 comeback fight, and housed a field artillery unit. Its red brick front burned in 1940 and the original architect, John Robert Dillon, redesigned it with a marble front. Georgia State University bought it in 1979, used it as Alumni Hall, and renamed it Dahlberg Hall in 2010.',
  look='The marble front of 1940 at Gilmer and Courtland Streets on the Georgia State campus. How much of the 1909 hall stands behind it was not checked. Interior not checked.',
  accn='A Georgia State University building at 30 Courtland Street; look from the street. Campus and city parking decks nearby.',
  links=[W('Municipal Auditorium (Atlanta)'),L('Carthalia: Atlanta Municipal Auditorium','https://andreas-praefcke.de/carthalia/usa/usa_atlanta_auditorium.htm')],
  brick='?',arch='John Robert Dillon',archw='Wikipedia: the original architect, John Robert Dillon, redesigned the exterior after the 1940 fire'),

N('st-james-ame-church-newark','St. James AME Church (High Street Presbyterian Church)','Newark','njn','worship','standing',40.73286,-74.18056,'exact','view','walk','','1850–1852, 1890',
  'Built in 1850 to 1852 as the High Street Presbyterian Church, the first American work of the Scottish-born architect John Welch, who became one of the founding members of the American Institute of Architects. The Newark Daily Advertiser of May 19, 1852 praised it the day after its dedication as the most complete specimen of its style in the state; Wikipedia gives 1854 for the dedication. The rear lecture hall was added in 1890 by Carrère and Hastings. The Presbyterian congregation ended in 1926, and St. James AME Church, a Black congregation, has worshipped here since January 1945; a $1.3 million state grant restored it in 2000.',
  look='A Gothic church of hand-cut Little Falls stone in the manner of the English fourteenth century, with a central Norman-style tower, a great rose window with heavy tracery, and stained glass inside; the 1890 hall behind is brick faced with brownstone and has an 1890 cornerstone on its southeast corner (Register form). It stands on a hill at Martin Luther King Boulevard and Court Street, across from the Krueger-Scott Mansion. Interior not checked.',
  accn='An active church at 588 Martin Luther King Boulevard; look from the street. Service times were not read on a page of the church\'s own.',
  links=[W('St. James\' A. M. E. Church (Newark, New Jersey)'),L('National Register form (1972)','https://npgallery.nps.gov/GetAsset/a54a87d0-b7c1-4592-a75e-d29ead591f9d')],
  conf='mixed',brick='no',hours='?',arch='John Welch; Carrère and Hastings',archw='National Register form: John Welch for the church of 1850 to 1852, Carrère and Hastings for the 1890 lecture hall',
  stone='1890',stonew='National Register form (1972): a cornerstone on the southeast corner of the 1890 hall bears the date 1890'),

N('mansfield-battlefield-la','Mansfield State Historic Site (Mansfield Battlefield)','Mansfield','la','fort','traces',32.01091,-93.66498,'site','open','drive','forts','1864, park 1924',
  'Part of the field of the Battle of Mansfield, fought on April 8, 1864, when Confederate troops under Richard Taylor stopped the Union army of Nathaniel Banks on its Red River campaign up toward Shreveport. The United Daughters of the Confederacy were given four acres for a memorial park in 1924 and set up the first monument, to the Prince de Polignac, the next year; the WPA worked there in 1936 and 1937, and the state took the park over in 1954. A museum was dedicated in 1957, and by 2001 the state held 177 acres.',
  look='A museum, monuments put up from 1925 on (seven Confederate monuments by 1982, among them a 1972 copy of Louisiana\'s monument at Gettysburg, and a newer one of 2010), and about three quarters of a mile of trails over the field.',
  accn='A Louisiana state historic site run by the Office of State Parks. Hours and fees not checked: the state parks page could not be opened when this was written. The site was closed for a time in 1986 and 1987.',
  links=[W('Mansfield State Historic Site'),L('Louisiana State Parks: Mansfield State Historic Site','https://www.lastateparks.com/historic-sites/mansfield-state-historic-site')],
  brick='?',hours='?',th=[32.01133,-93.66536],thn='Site parking loop beside the museum'),
]

PIN_NOTES={
 'goehners-marbleworks-lexington-mo':'Address lookup of 901 Franklin Avenue, Lexington, Missouri.',
 'kimballs-store-anchorage':'Address lookup of 504 West 5th Avenue, Anchorage; on the aerial it falls on a small building on the east side of the town square park.',
 'temple-emanuel-pearl-street-denver':'Address lookup of 1595 Pearl Street, Denver.',
 'union-avenue-district-pueblo':'Wikipedia\'s point for the district; the district runs along Union Avenue.',
 'atlanta-municipal-auditorium-dahlberg-hall':'Wikipedia\'s point for the building, at Gilmer and Courtland Streets.',
 'st-james-ame-church-newark':'Address lookup of 588 Martin Luther King Boulevard, Newark; the 2020 leaf-off aerial shows the church and the long shadow of its tower in the ring.',
 'mansfield-battlefield-la':'Wikipedia\'s point for the historic site; on the aerial it falls on the building in the middle of the park, which looks to be the museum, with the parking loop just north-west.',
}
