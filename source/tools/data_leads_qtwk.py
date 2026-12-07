# December 7, 2026: places taken from the leads queue (rows of the leads list), each checked in sources opened for
# this batch. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def REG(n): return ['National Register record '+n,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

BATCH={'key':'leads_qtwk','label':'Leads: an Armenian church, a fort turned internment camp, a log cabin and three more','added':'2026-12-07 17:53'}

PLACES=[
N('holy-trinity-armenian-church-fresno','Holy Trinity Armenian Apostolic Church','Fresno','ca','worship','standing',36.73172,-119.78258,'exact','open','walk','','1913–1914',
  "Fresno's Armenian congregation built a small wooden church at F and Monterey streets in 1900; it burned on July 9, 1913. The new church on the corner of M Street and Ventura was begun with a groundbreaking on November 1, 1913, its cornerstone was laid on January 4, 1914, the first Divine Liturgy was said in its basement on Palm Sunday, April 12, 1914, and it was consecrated on December 13, 1914 (Wikipedia, from the Register nomination and the parish histories). L. K. Cone (Lawrence Karekin Condrajian) designed it, mixing American revival styles with traditional Armenian church architecture; it is counted among the earliest Armenian churches in America and the first to take up the Armenian tradition. It cost $25,000 and was listed on the National Register in 1986.",
  look="A church 71 feet wide, 103 feet long and 68 feet high, mostly of brick masonry (red brick with white trim in a 2009 photograph), with two domes of galvanized sheet metal and an entrance in the Beaux-Arts manner (Wikipedia, from Historic Fresno). Inside it seats 660 on a main floor and gallery; the interior is painted beige, and murals of 1982 by Kero Antoyan fill the four pendentives under the dome. A hall, kitchen and classrooms were added beside it in 1956.",
  hook="The church a burned-out Armenian parish built in Fresno in 1914, domes and all.",
  accn="An active parish of the Western Prelacy of the Armenian Apostolic Church, at 2226 Ventura Street. The parish's own page gives Sunday services anyone may attend; the church office is at 559-486-1141. Street parking; OpenStreetMap maps lots on M Street and Ventura Street, about 200 to 250 m west.",
  links=[W('Holy Trinity Church, Fresno'),L('Holy Trinity Armenian Apostolic Church: church services','https://holytrinityfresno.org/church-services/'),REG('86002097')],
  conf='',brick='yes',bcol='red',hours='Sunday: Morning Service 9 a.m., Divine Liturgy 10 a.m.',th=[36.73254,-119.78473],thn='Lot on M Street',
  arch='Lawrence Karekin Cone',archw="Wikipedia (from Historic Fresno and the Register nomination): the architect was Lawrence Karekin Cone (Condrajian), also known as L. K. Cone."),
N('square-deal-arch-johnson-city','Square Deal Arch, Johnson City','Johnson City','cny','landmark','standing',42.11137,-75.94544,'site','public','drive','','1919–1920; restored 2024–2026',
  'One of two "welcome arches" Endicott Johnson shoe workers built over Main Street for their employer George F. Johnson: work began in April 1919, and this arch at the Johnson City–Binghamton line was dedicated on Labor Day 1920, the same day as its twin in Endicott (WNBF). It had begun to crumble, and after repairs in place proved impossible it was taken down piece by piece in June 2024 to be restored off site (WNBF; Wikipedia). New precast concrete sections were delivered on October 6, 2026, and workers were reassembling it over Main Street at the end of October 2026 (WNBF).',
  look="The arch over Main Street at the city line. When last reported, on October 30, 2026, it was being reassembled, with the street closed and traffic detoured; whether the work is finished was not confirmed. The arch's cornerstone was on its east side (WNBF).",
  hook="The shoe workers' arch, taken apart in 2024 and put back over Main Street.",
  accn="It spans Main Street, a public street; look from the sidewalk. During the reassembly that section of Main Street was closed. OpenStreetMap maps a lot on Emma Street, about 170 m east, on the Binghamton side.",
  links=[W('Johnson City Square Deal Arch'),
         L('WNBF: Historic Johnson City arch to be reassembled next month (September 25, 2026)','https://wnbf.com/johnson-city-arch-reassembled/'),
         L('WNBF: Johnson City Square Deal Arch reconstruction resumes (October 30, 2026)','https://991thewhale.com/ixp/499/p/johnson-city-arch-reconstruction-2/'),
         L('WNBF: Historic Johnson City Square Deal Arch to return soon (January 2026)','https://wnbf.com/square-deal-arch-return/')],
  conf='mixed',brick='no',bcol='none',hours='',th=[42.11149,-75.94339],thn='Lot on Emma Street',
  apart='square-deal-arch-endicott: the twin arch in Endicott, about 9 km west; this one is at the Johnson City–Binghamton line'),
N('dudley-house-exeter','Dudley House (Perry-Dudley House)','Exeter','nhl','landmark','standing',42.98044,-70.94654,'exact','view','walk','','c. 1805',
  "A Federal town house on Front Street, nearly across from the Congregational church and the town hall, listed on the National Register in 1971. The Register form gives its building as between 1802 and 1815 and 'circa 1805', and says it is said to have been built as a speculative venture by a timber merchant and mast-maker; Wikipedia says it was built for Dr. William Perry, for many years one of the town's leading doctors, and dates it about 1805 to 1813. His son, Dr. William Gilman Perry, followed him, and the house passed to the Dudleys by marriage; the two families held it until 1935.",
  look="A three-storey clapboarded house with a hip roof, two brick chimneys and a five-bay front; the centre door has a gabled two-column portico, fluted pilasters and sidelights (Register form; Wikipedia). An ell and an attached carriage barn were added in the 19th century. It now holds professional offices (Wikipedia); the interior, with its stair rising from the back of the hall, was not checked.",
  hook="A Federal house where two generations of Exeter's doctors lived and practised.",
  accn="Private offices at 14 Front Street: look from the public sidewalk. The Water Street public lot off Front Street is about 85 m east. The Gilman Garrison House, a museum, is about 300 m east.",
  links=[W('Dudley House (Exeter, New Hampshire)'),REG('71000051'),L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/941d6913-9fce-4d52-8ef9-e6f5adccf7b8')],
  conf='mixed',brick='?',hours='',th=[42.98046,-70.94549],thn='Water Street lot, off Front Street'),
N('fort-lincoln-bismarck','Fort Lincoln (internment camp, now United Tribes Technical College)','Bismarck','nd','fort','standing',46.76762,-100.75783,'area','ask','drive','forts','1895–1946',
  "An Army post set up south of Bismarck in 1895 to replace Fort Yates (Wikipedia); the college that holds it now says it was built in the first decade of the twentieth century. Later a CCC camp, it was taken over by the immigration service in 1941 and held German and Italian seamen and then German and Japanese internees, 3,850 people in all, until it closed on March 6, 1946 (Densho Encyclopedia). Internees lived in three two-storey red brick barracks and in wooden barracks added in 1941. North Dakota's tribes obtained the site as a training centre, dedicated in 1969, and it is now United Tribes Technical College. The Snow Country Prison memorial to the Japanese American internees was dedicated on September 5, 2025.",
  look="The brick buildings of the fort stand and are used as classrooms and dormitories, and many of its wood-frame buildings are still in use; the wooden barracks of the camp years were sold off in the 1960s (Densho Encyclopedia). The memorial, a wall engraved with the names of about 1,850 Japanese American internees, is in the courtyard of one of the brick barracks.",
  hook="A cavalry post where enemy aliens were held, now a tribal college with a memorial wall.",
  accn="A working college campus owned by the five tribal nations of North Dakota (United Tribes Technical College). The college says former internees and their families have long been welcomed to tour the site with its guidance; contact the college before visiting. Hours were not checked. The campus is on University Drive (3315 University Drive); the pin is the middle of the old post's buildings, not one building. Parking on campus was not checked.",
  links=[W('Fort Lincoln Internment Camp'),
         L('Densho Encyclopedia: Fort Lincoln (Bismarck) (detention facility)','https://encyclopedia.densho.org/Fort_Lincoln_(Bismarck)_(detention_facility)/'),
         L('United Tribes Technical College: Snow Country Prison Memorial','https://uttc.edu/about-uttc/visit-our-campus/snow-country-prison-memorial-at-bismarck/'),
         L('Densho: Memorializing a shared history at Fort Lincoln','https://densho.org/catalyst/memorializing-a-shared-history-between-native-and-japanese-american-communities-at-fort-lincoln/')],
  conf='mixed',brick='yes',bcol='red',hours='',th=None,thn=None),
N('moab-cabin','Moab Cabin (the Old Log Cabin)','Moab','ut','landmark','standing',38.5738,-109.54718,'site','view','walk','','c. 1881 or c. 1893',
  "A log cabin of rough-hewn logs with mud chinking and a flat roof of logs, branches and mud, listed on the National Register in 1980 (Wikipedia). Its dates differ: the Register gives about 1893, while the marker beside it says it was most likely built about 1881 by Moab's first bishop, Randolph Stewart, for his third wife, and calls it the oldest log cabin left in town. Its nomination tells of Mormon pioneers, cowboys of the cattle boom, the first clerk of the La Sal Forest and uranium prospectors living in it; the marker names the Stanley family in 1908 and the uranium pioneer Howard Balsley and the newspaper editor Bish Taylor in 1912.",
  look="The cabin with its marker, on North 200 East beside the Moab LDS church and Daughters of Utah Pioneers museum (HMdb; JacobBarlow.com). The Register photographs of 1979 show it on 1st East Street north of a motel, so it has stood in more than one spot. A few steps away is the 1940 pioneer marker for the Elk Mountain Mission, whose stone fort of 1855, north-west of town, is now only rubble (Moab Happenings).",
  hook="Moab's oldest log cabin, home to cowboys and uranium prospectors.",
  accn="On North 200 East, south of East 100 North, by the sidewalk of the church grounds, which belong to the church (HMdb; JacobBarlow.com); look from the street. The church and museum grounds round it were not checked for hours. Street parking.",
  links=[W('Moab Cabin'),REG('80003906'),L('HMdb: The Old Log Cabin','https://www.hmdb.org/m.asp?m=95091'),
         L('JacobBarlow.com: Moab Cabin','https://jacobbarlow.com/2023/03/02/moab-cabin/'),L('HMdb: Elk Mountain Mission','https://www.hmdb.org/m.asp?m=95090')],
  conf='mixed',brick='no',bcol='none',hours='',th=None,thn=None),
N('camp-pena-colorado-post-park','Camp Peña Colorado (Post Park)','Marathon','tx','fort','marker',30.15337,-103.28763,'area','public','drive','forts','1879–1893',
  "Peña Colorado Springs, a year-round spring on the Comanche Trail, was the site of an Army camp from 1879; the 10th Cavalry, the buffalo soldiers, was stationed here from 1884, and the Army left in 1893 (Wikipedia). The state's 1936 marker gives 1880 for its founding and says Apaches raided it in 1881. The Combs Cattle Company gave the land round the spring to Brewster County in 1935, and the Civilian Conservation Corps and the WPA built a dam there in the 1930s that still holds a pond (Texas Time Travel).",
  look="A small county park under cottonwoods, with the spring-fed pond, picnic tables, a dance slab and a barbecue area (Brewster County). The 1936 Texas Centennial marker for Fort Peña Colorado stands in the park's parking lot (HMdb). No building of the post was found in the sources read.",
  hook="A buffalo soldiers' post at a desert spring, now a picnic pond.",
  accn="Post Park, a Brewster County park about five miles south of Marathon on Post Road, which leaves U.S. 90 just east of the Gage Hotel (Texas Parks & Wildlife magazine). Parking at the park, where the marker is. The county's page gives no hours; not checked.",
  links=[W('Post Park'),L('Brewster County: county facilities','https://www.brewstercounty.gov/page/county.facilities'),
         L('HMdb: Fort Peña Colorado (Red Rock)','https://www.hmdb.org/m.asp?m=73723'),L('Texas Time Travel: Post Park','https://texastimetravel.com/directory/post-park/')],
  conf='mixed',brick='?',hours='',th=None,thn=None),
]

PIN_NOTES={
  'holy-trinity-armenian-church-fresno':'Address lookup for 2226 Ventura Street, 30 m from the Wikipedia point; checked on the aerial.',
  'square-deal-arch-johnson-city':'The OpenStreetMap point for the arch on Main Street at the Johnson City–Binghamton line; checked on the aerial.',
  'dudley-house-exeter':'Address lookup for 14 Front Street; checked on the aerial.',
  'fort-lincoln-bismarck':'Wikipedia\'s point for the camp fell in a field west of University Drive; moved on the aerial to the middle of the college\'s cluster of older buildings, about 0.7 km south-east. Which building holds the memorial courtyard was not pinned.',
  'moab-cabin':'The HMdb position of the Old Log Cabin marker, beside the cabin; checked on the aerial.',
  'camp-pena-colorado-post-park':'The HMdb position of the 1936 marker, in the park\'s parking lot; checked on the aerial.',
}
