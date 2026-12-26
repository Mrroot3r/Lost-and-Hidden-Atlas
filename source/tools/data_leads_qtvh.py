# Places from the waiting leads, batch of December 26, 2026: a pool in Florida, a chapel in New York, five fire stations in
# Honolulu, two Alabama churches, a house on Prince Edward Island and a burned railroad camp in Idaho.
from data_b import N

FS=['Register form: Fire Stations of Oahu','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/64000144_text']
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'leads_qtvh','label':'Waiting leads, from Honolulu to Prince Edward Island','added':'2026-12-26 04:40'}

PLACES=[
N('venetian-pool-coral-gables','Venetian Pool','Coral Gables','fl','park','standing',25.74578,-80.27316,'exact','open','drive','','1924',
  'This was the pit that gave the first houses of Coral Gables their coral rock. When the digging left an eyesore in the middle of George Merrick\'s new Mediterranean-style town, the artist Denman Fink and the architect Phineas Paist turned the hole into a lagoon with a loggia, towers and a little bridge, and called it the Venetian Casino. The National Register form dates the work to 1924; the city says people have swum here since 1923.',
  look='Two lookout towers with red barrel-tile roofs, coral-rock caves and a waterfall, Venetian lamp posts, and a bridge of brick, coral rock and stucco to a small island. Inside the gatehouse the form describes pecky-cypress beams and stairs, a tiled wall fountain and a round stone tank faced in colored tile that was once an aquarium. The tower decks were open to the air until windows were put in before 1950.',
  hook='A worked-out quarry dressed up as Venice, and you can swim in it.',
  accn='Owned by the City of Coral Gables, 2701 De Soto Boulevard. Entry is paid: $23 for an adult from out of town and $18 for a child when the city\'s page was read in December 2026. Children must be 3 or older and 38 inches tall. Call 305-460-5306 before a trip.',
  links=[['City of Coral Gables: Venetian Pool','https://www.coralgables.com/venetian-pool'],NR('81000193','Venetian Pool'),['National Register form (PDF)','https://npgallery.nps.gov/GetAsset/800f89ce-11fd-4445-bb0e-24c44282c3ce']],
  brick='some', arch='Phineas Paist; Denman Fink', builder='Del E. Merrill', archw='National Register form: Fink was art supervisor and Paist supervising architect',
  hours='Tuesday to Sunday 10 a.m. to 4:30 p.m.; closed Monday, December 24 and 25 and January 1', stars=4),

N('st-johns-church-arden','St. John\'s Church, Arden','Arden, Town of Tuxedo','midh','worship','standing',41.27258,-74.14446,'site','open','drive','','early 1860s',
  'A small country church in the woods, left over from an iron village. The Parrott family, who ran the Greenwood Furnace here, built it in the early 1860s according to the Tuxedo Historical Society. The railroad man E. H. Harriman bought the ironworks land in 1886 and made it his Arden estate, and the church stayed on inside it. Its register starts in 1852, before the date given for the building, and holds about 3,000 names.',
  look='A small church in a clearing with another building beside it, trees on every side. There are no weekly services: the Tuxedo parish that looks after it opens it three times a year. What it is built of was not checked.',
  hook='An ironmaster\'s church in the woods, open three days a year.',
  accn='On a private estate, cared for by St. Mary\'s Church in Tuxedo. Come for a service, which is open to the public; at other times the gate and grounds are private. The parish\'s directions: Route 17 north to the Arden sign, turn right, cross the Thruway, stay left up the hill, then right through the open gate to the clearing.',
  links=[['St. Mary\'s, Tuxedo: the campus','https://stmtux.org/campus'],['St. Mary\'s, Tuxedo: services','https://stmtux.org/services'],['Tuxedo Historical Society: Arden','https://tuxedohistoricalsociety.org/arden'],['Orange County Historical Society: the St. John\'s register','https://www.orangecountyhistoricalsociety.org/Coll_StJohns_Cemetery.html']],
  brick='?', hours='Three services a year: Thanksgiving (10 a.m. in 2026), Christmas Eve (6 p.m. in 2026) and around Easter', stars=3),

N('kakaako-fire-station-honolulu','Kakaako Fire Station','Honolulu','hi','gov','standing',21.30236,-157.85934,'exact','open','drive','','1929, 1930',
  'The same plan as the Makiki station, built the same year, but this one kept more of itself: sliding side doors and old sash windows that the city\'s other stations lost. A second building for the ladder truck went up beside it in 1930. By 2004 it stood empty, and firefighters told a newspaper ghost stories about it; victims of the 1853 smallpox epidemic are buried in a mass grave nearby. It has since become the fire department\'s museum.',
  look='A stuccoed station in the Spanish Mission style with a hose-drying tower about 60 feet high. A one-story wall with a round-arched, tile-roofed entry joins it to the ladder-truck building. A memorial to the smallpox victims stands outside.',
  hook='The fire station that kept its old doors, its tower and its ghosts.',
  accn='City property, 620 South Street. A visitor in August 2018 found free guided tours on the third Saturday of the month, by reservation at 808-723-7168. The city\'s own pages could not be read, so call first; the outside can be seen from the street at any time.',
  links=[FS,NR('80001277','Kakaako Fire Station'),['Honolulu Star-Bulletin, June 13, 2004','https://archives.starbulletin.com/2004/06/13/travel/story1.html'],['Hawaii Mom Blog: Honolulu Fire Museum (2018)','https://www.hawaiimomblog.com/2018/08/honolulu-fire-museum-and-education.html']],
  brick='no', bcol='none', hours='?', stars=3),

N('kaimuki-fire-station-honolulu','Kaimuki Fire Station','Honolulu','hi','gov','standing',21.27850,-157.79939,'exact','view','drive','','1924',
  'One of a family of Honolulu fire stations built in the Spanish Mission style in the 1920s and 1930s. This one, by G. R. Miller, went up in 1924 in place of a wooden station of 1913. Its tower was for hanging wet hoses to dry. Honolulu\'s department goes back to 1850, and four of the kings of Hawaii belonged to one of its companies.',
  look='Two stories of stuccoed concrete under a red tile roof, with a tower about 60 feet high that has false gargoyles near the top. The truck doors were squared off for bigger engines and the windows were changed to glass slats in 1968.',
  hook='Look for the gargoyles on the hose tower.',
  accn='A city fire station at 971 Koko Head Avenue. Look from the sidewalk and keep the driveway clear. Inside not checked.',
  links=[FS,NR('80001276','Kaimuki Fire Station')],
  brick='no', bcol='none', arch='G. R. Miller', archw='National Register form', stars=2),

N('kalihi-fire-station-honolulu','Kalihi Fire Station','Honolulu','hi','gov','standing',21.33145,-157.87595,'exact','view','drive','','1924',
  'The twin of the Kaimuki station: the same architect, G. R. Miller, the same year, and nearly the same plan. The differences are in the trim. This one has no gargoyles, but its hose tower wears small iron balconies under round-arched openings near the top.',
  look='A stuccoed concrete station with a red tile roof. In the middle of the upper floor is a round-arched window with an iron balcony; it once held a pair of French doors. The truck doors have been squared off and the other windows are glass slats.',
  hook='A 1924 firehouse with iron balconies on its hose tower.',
  accn='A city fire station at 1742 North King Street. Look from the sidewalk and keep the driveway clear. Inside not checked.',
  links=[FS,NR('80001278','Kalihi Fire Station')],
  brick='no', bcol='none', arch='G. R. Miller', archw='National Register form', stars=2),

N('makiki-fire-station-honolulu','Makiki Fire Station','Honolulu','hi','gov','standing',21.30639,-157.83918,'exact','view','drive','','1929',
  'Solomon F. Kenn drew this station, and the one in Kakaako follows the same plan. The older stations had a pole in each front corner; here the firefighters slid down a single brass pole in the middle. When it was put on the National Register in 1980 it was in the worst shape of all the stations surveyed, its upper floor most of all.',
  look='A stuccoed concrete station with a green tile roof and a tall hose-drying tower. A band set with discs runs between the two floors, and above it is a row of ten windows, three, four and three.',
  hook='Green tiles, a band of discs and a tower for drying hoses.',
  accn='A city fire station at 1202 Wilder Avenue. Look from the sidewalk and keep the driveway clear. Inside not checked.',
  links=[FS,NR('80001280','Makiki Fire Station')],
  brick='no', bcol='none', arch='Solomon F. Kenn', archw='National Register form', stars=2),

N('central-fire-station-honolulu','Central Fire Station','Honolulu','hi','gov','standing',21.31122,-157.85902,'exact','view','drive','','1934',
  'Honolulu\'s fire headquarters was a Romanesque station of blue stone from 1897 until this one replaced it in 1934. The architect was C. W. Dickey, one of the best known in the islands between the wars, with the engineer John M. Young. While the smaller stations looked to Spanish missions, this one is Art Deco.',
  look='Three tall aluminum doorways, made in San Francisco, with the letters HFD in an octagon above each. The same octagon runs along the band at the top of the wall, and again round the short tower with its copper roof. On the northwest side is a balcony with Art Deco patterns.',
  hook='Find the octagons: HFD is worked all over the building.',
  accn='A city fire station at 104 South Beretania Street. Look from the sidewalk and keep the driveways clear. Inside not checked.',
  links=[FS,NR('80001273','Central Fire Station')],
  brick='no', bcol='none', arch='Dickey & Young; C. W. Dickey', archw='National Register form: C. W. Dickey, architect, and John M. Young, engineer', stars=2),

N('nicholsville-baptist-church-al','Nicholsville Baptist Church','Nicholsville','al','worship','standing',32.00774,-87.90234,'exact','view','drive','','c. 1903',
  'The congregation began in 1851 as Liberty Baptist, in a log church, put up a frame one in 1871, and became Deep Creek Baptist in 1876. The present church was finished about 1903, and it took the name of Nicholsville in 1914.',
  look='A white wooden church built in an L, with a bell tower in the corner under a steep dark spire. Small gables carry round windows above banks of tall ones.',
  hook='A country church with a spire tucked into its corner.',
  accn='An active church as far as is known; service times were not found. Look from the road.',
  links=[['Rural Southwest Alabama: Nicholsville Baptist Church','https://www.ruralswalabama.org/?p=9544']],
  brick='no', bcol='none', stars=2),

N('aimwell-baptist-church-marengo-al','Aimwell Baptist Church','Aimwell, Marengo County','al','worship','standing',32.12378,-87.90349,'exact','view','drive','','1921',
  'The congregation was organized in November 1860 and met in a log building, then in a wooden one of 1880 that cost $400. That burned in January 1901. The church that replaced it in 1902 was struck by lightning and burned in April 1921, and this one was dedicated on October 23 of the same year.',
  look='A white church with a front porch, a square belfry and a thin spire, with wings added since. The cemetery is beside it.',
  hook='Burned twice, once by lightning, and back up in six months.',
  accn='An active church; service times were not found. Decoration Day in the cemetery is the Saturday before the fourth Sunday in April. Look from the road. This is not the Aimwell Baptist Church on the National Register, which is in Mobile.',
  links=[['Rural Southwest Alabama: Aimwell Baptist Church','https://www.ruralswalabama.org/?p=9504']],
  brick='no', bcol='none', stars=2),

N('patrick-fanning-house-summerside','Patrick Fanning House','Summerside','pe','house','standing',46.395339,-63.790308,'site','view','drive','','1891',
  'Patrick Fanning sold boots and shoes on Water Street and did well enough to build this 15-room house, finished in August 1891. A local paper called it "a handsome dwelling... most excellently arranged for comfort and convenience." Two premiers of Prince Edward Island later lived here, father and son: Thane Campbell, in office from 1936 to 1943, and Alex Campbell, from 1966 to 1978.',
  look='A big blue-painted wooden house in the Queen Anne manner, with steep gables, dormers, verandas and a reddish brick chimney. The heritage register points out three arched windows that light the stair, and the "dog-ear" corners on the window trim.',
  hook='A shoe merchant\'s house that sheltered two premiers.',
  accn='At 98 Summer Street, private property. The heritage register calls it the Summerside Inn, a bed and breakfast; whether it still takes guests was not checked. Look from the street.',
  links=[['Canada\'s Historic Places: Patrick Fanning House','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=1650']],
  brick='some', bcol='red', stars=2),

N('grand-forks-avery-id','Grand Forks town site','near Avery','id','town','traces',47.35213,-115.67167,'area','public','drive','','1909-1911',
  'For about two years this was the wild town of the Milwaukee Road\'s mountain crossing: saloons and dance halls set round an open court, for the men digging the railroad through the Bitterroots. The great forest fire of 1910 burned it flat. The National Register form says only a short-lived tent camp followed; the sign on the old railroad above says the town burned three times between 1907 and 1911 and that the Forest Service closed its last illegal bars in 1911.',
  look='Little or nothing shows from above: woods, forest roads and a small clearing beside Loop Creek. The Register says the ground has hardly been touched since the fire. The view that explains it is from the Hiawatha bike trail across the valley, where a sign called "The Toughest Town" looks down on the spot.',
  hook='The toughest town on the railroad, gone in the fire of 1910.',
  accn='National forest land (US Forest Service). Forest roads run along Loop Creek, with simple camping spots beside the stream. It is an archaeological site: look, and leave everything where it lies.',
  links=[NR('84001175','Grand Forks'),['National Register form (PDF)','https://history.idaho.gov/wp-content/uploads/2018/09/Grand_Forks_84001175.pdf'],['Historical Marker Database: The Toughest Town','https://www.hmdb.org/m.asp?m=45636'],['Route of the Hiawatha: camping nearby','https://www.ridethehiawatha.com/area-camping']],
  conf='mixed', brick='?', stars=1),
]

PIN_NOTES={
  'venetian-pool-coral-gables':'OpenStreetMap outline of the pool; the pool and its buildings are under the pin on the aerial.',
  'st-johns-church-arden':'The eastern of two buildings in a clearing on the lot the state\'s parcel map marks as religious; which of the two is the church was judged from its cross-shaped roof.',
  'kakaako-fire-station-honolulu':'Address point at 620 South Street; the green roof of the station is under the pin on the aerial.',
  'kaimuki-fire-station-honolulu':'Address point at 971 Koko Head Avenue; moved to the red tile roof on the aerial.',
  'kalihi-fire-station-honolulu':'Address point at 1742 North King Street; moved to the red tile roofs on the aerial.',
  'makiki-fire-station-honolulu':'Address point at 1202 Wilder Avenue; moved to the station roof on the aerial.',
  'central-fire-station-honolulu':'Address point at 104 South Beretania Street; moved to the station roof on the aerial.',
  'nicholsville-baptist-church-al':'OpenStreetMap point for the church; moved to the L-shaped roof on the aerial.',
  'aimwell-baptist-church-marengo-al':'OpenStreetMap point for the church; the roof is under the pin on the aerial, with the cemetery beside it.',
  'patrick-fanning-house-summerside':'Address point at 98 Summer Street; the aerial is too blurred there to be sure of the roof.',
  'grand-forks-avery-id':'The middle of the area drawn on the National Register form; nothing of the town can be seen on the aerial.',
}
