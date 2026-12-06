# December 6, 2026: six places taken from the leads queue (two names heard in walk-through videos, four leads from the
# leads list and a session note), each checked in sources opened for this batch: the National Register form and an HMdb
# marker transcription for the Finnish church in Lead; a local wiki entry and the owner's own blog for the Sierra City
# school; the Register form, Wikipedia and Horry County's pages for the Burroughs School; Wikipedia, Brown's 250th
# anniversary site and its chaplains' page for Sayles Hall; Wikipedia, Legends of America and a 2018 road blog for
# Steins; Wikipedia and NJIT's Newark history database for the Wickliffe church facade. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n,label='National Register record'): return [label,'https://npgallery.nps.gov/AssetDetail/NRIS/%s' % n]

BATCH={'key':'leads_nfdq','label':'Leads: a Finnish church, a mountain schoolhouse, a Carolina school, a college hall, a railroad ghost town and a church front','added':'2026-12-06 06:51'}

PLACES=[
N('old-finnish-lutheran-church-lead','Old Finnish Lutheran Church (Sweatman Art Memorial)','Lead','sd','worship','standing',44.351917,-103.764217,'site','view','drive','','1891–',
  "A small frame church built for Lead's Finnish Lutheran congregation by John Niemi with John Saari: the Register form gives 1891, the street-side marker 1889. It is the only building left that marks the Finns of Lead, miners, domestic workers and a few merchants. When the congregation joined others in a new Lutheran church in 1962 and 1963, the old church was sold to the Lead Women's Club as an art memorial and moved to the Sinking Gardens, where the ground had sunk over the mine; the marker says the growing Open Cut made it move again in the summer of 1994, to where it stands now.",
  look="A plain nave with a square front steeple, an open belfry under a flared octagonal roof, lancet windows down each side and two round windows on the front, all in horizontal board siding (Register form, 1985). The form says the inside was much changed for a gallery and gift shop, with an altar painting of the Ascension by Charles Alaniva, a Finnish miner, installed in 1907, behind a curtain. The marker stands beside the sidewalk in front. Interior and present use not checked.",
  hook="A miners' church moved twice to keep ahead of the Open Cut.",
  accn="On West Main Street (U.S. 85) at Julius Street in Lead; HMdb gives 170 West Main Street for the marker in front. The 1985 form names the City of Lead, through the Women's Club and Chamber of Commerce, as owner. Opening times were not found: look from the street.",
  links=[NR('85003487'),W('Old Finnish Lutheran Church'),
         L('HMdb: Sweatman Art Memorial / Finnish Lutheran Church','https://www.hmdb.org/m.asp?m=121532')],
  conf='mixed',brick='no',bcol='none',hours='',builder='John Niemi; John Saari',archw='National Register form: built by John Niemi, assisted by John Saari',
  th=None,thn=None),
N('sierra-city-school','Sierra City School (the Old Schoolhouse)','Sierra City','ca','civic','standing',39.5671,-120.6302,'site','view','drive','','1883–1952',
  "A wood-frame schoolhouse built in 1883 at the gold-mining town of Sierra City, with a primary room added in 1888. It was the town's public school until January 1952, when an avalanche blew in the front wall; the last few pupils went to the Masonic hall and then to Downieville. Sold to private owners, it has since been a building supply store, a home, an art gallery and a vacation rental. It was listed on the National Register in January 2024, and that July the school's bell, kept for decades at the Kentucky Mine Museum, went back up in a rebuilt belfry.",
  look="A gable-fronted frame schoolhouse facing Main Street (State Route 49), with the belfry and its 1883-era bell put back in July 2024. The owners write that the old schoolroom still has blackboards on its walls. Privately owned: look from the street.",
  hook="A gold-town schoolhouse whose bell came home after half a century.",
  accn="At 418 Main Street (State Route 49) in Sierra City. Privately owned (the owners bought it in 2022 and write about it on their own blog); look from the road and do not go onto the property.",
  links=[L('LocalWiki: Sierra City School','https://localwiki.org/yuba-sutter/Sierra_City_School'),
         L("Tom Butt: The Old Sierra City Schoolhouse",'https://tombutt.com/?p=2067'),
         L("Tom Butt: The bell rings again",'https://tombutt.com/?p=1833')],
  conf='',brick='no',bcol='none',hours='',
  th=None,thn=None),
N('burroughs-school-conway','Burroughs School (Horry County Museum)','Conway','sc','civic','standing',33.84167,-79.05194,'site','open','drive','','1905–1923',
  "Conway's brick school, built in three stages: the first two-story building to Henry Emil Bonitz's design in 1905, a classroom wing about 1915, and in 1923 an auditorium and four classrooms designed by Charles Coker Wilson, joined to the old school by a two-story brick stair hall. The Register form calls it the most elaborate early school building in Horry County. It was renovated, and in 2014 the Horry County Museum moved in from the old Conway post office. It stands in the Conway Residential Historic District, listed in 2010.",
  look="Red brick in common bond. The 1905 front has a one-story porch on six Ionic columns and round-arched windows at the back; the 1923 auditorium on the northwest end has a pedimented gable, two-story brick pilasters and a slate hip roof (Register form). Inside are the county museum's exhibits on Horry County's history, prehistory and natural history.",
  hook="A 1905 schoolhouse that now keeps the county's history.",
  accn="At 805 Main Street, Conway (the Register lists it at 801 Main Street). Run by Horry County; the county says the museum is free and open to the public. Hours from the museum's own site and the county's page, which do not agree: check before going.",
  links=[NR('84002047'),W('Burroughs School (Conway, South Carolina)'),W('Conway Residential Historic District'),
         L('Horry County: Museum','https://www.horrycountysc.gov/departments/museum'),
         L('Horry County Museum','https://horrycountymuseum.org/')],
  conf='',brick='yes',bcol='red',hours="Tuesday to Saturday from 9 a.m. (museum's site); the county's page gives Monday to Friday 8 a.m. to 5 p.m. Free",
  arch='Henry Emil Bonitz; Charles Coker Wilson',builder='E. H. Leslie',archw='National Register form: Bonitz designed the 1905 school, Wilson the 1923 auditorium; builder E. H. Leslie',
  th=None,thn=None),
N('sayles-hall-brown','Sayles Hall, Brown University','Providence','riprov','inst','standing',41.82625,-71.40258,'exact','view','walk','','1879–1881',
  "A Richardsonian Romanesque hall of rock-faced Westerly granite with Longmeadow brownstone trim, designed by Alpheus C. Morse and built from 1879 to 1881. William F. Sayles gave $50,000 in 1878 in memory of his son William Clark Sayles, a student who died in 1876, for a building to be used for lectures, recitations and academic meetings. It took over as the college chapel from Manning Hall and was long the university's largest assembly hall. In 1903 Lucian Sharpe gave the Hutchings-Votey organ, and the old gallery was rebuilt with a projecting centre to carry it.",
  look="A T-shaped granite hall on the Main Green, with a hipped roof in front and a gabled one behind. Inside, the main hall has pine roof trusses, about 35 portraits of the university's leaders and benefactors, and the 1903 organ in an oak case: three manuals, 51 speaking stops and over three thousand pipes, described as the largest Hutchings-Votey organ of its type still in existence. It is played each year at a Halloween concert that begins at midnight.",
  hook="A granite memorial hall with a 25-ton organ that plays at midnight on Halloween.",
  accn="On Brown University's campus in Providence, on the Main Green. The hall is the university's and is used for its events and concerts; the building's opening times were not found, so look from the campus walks unless an event is open to the public.",
  links=[W('Sayles Memorial Hall'),
         L('Brown 250: Sayles Hall','https://250.brown.edu/sayles-hall.html'),
         L('Brown Chaplains: the Hutchings-Votey organ','https://chaplains.brown.edu/hutchings-votey-organ')],
  conf='',brick='no',bcol='none',hours='',
  arch='Alpheus C. Morse',archw='Wikipedia: designed by Alpheus C. Morse',
  th=None,thn=None),
N('steins-ghost-town-nm','Steins (railroad ghost town)','Steins','nm','town','ruins',32.22850,-108.98929,'site','view','drive','','1880–1944',
  "A railroad town in Steins Pass, founded about 1880 after the Southern Pacific built through and opened a rock quarry here; the Southern Pacific later built a new station east of the old one, and the town grew round it. The town had no water of its own: all of it came in by train. When the railroad stopped working the quarry at the end of the Second World War and gave notice that it would no longer bring water, nearly everyone left on the free passage it offered, and a later fire took much of what was left. From 1988 Larry and Linda Link owned the place and showed it to visitors; after Larry Link was murdered in 2011 the tours ended, and in 2013 the family said it would no longer open regularly.",
  look="Old buildings of the town behind a fence, among them the mercantile, photographed in 2015 (Legends of America). In 2012 a visitor could still look at the town from outside the fence line. What stands now was not checked.",
  hook="A town that lived on water hauled in by train, and emptied when the trains stopped bringing it.",
  accn="North of exit 3 on Interstate 10 in Hidalgo County (a road blog of 2018). Privately owned by the Link family: Legends of America, updated in 2026, says it is not open regularly and noted in 2016 that a family member took visits by appointment. Look from the public road only and do not cross the fence.",
  links=[W('Steins, New Mexico'),
         L('Legends of America: Steins','https://www.legendsofamerica.com/nm-steins/'),
         L('Gribblenation: Ghost Town Tuesday, Steins','https://www.gribblenation.org/2018/01/ghost-town-tuesday-steins-nm.html')],
  conf='mixed',brick='?',hours='',
  th=None,thn=None),
N('wickliffe-presbyterian-church-facade-newark','Wickliffe Presbyterian Church facade','Newark','njn','worship','ruins',40.73861,-74.18472,'area','view','walk','','1889–',
  "A Richardsonian Romanesque church at 111 13th Avenue, designed by William Halsey Wood and built in 1889 for a congregation that had worshipped on Wickliffe Street a block or two away. It was listed on the National Register in 1978. The church was torn down for the University Heights housing, and only the front wall was kept, standing by itself.",
  look="The freestanding stone front of the church, with two plaques on its history, one dated 1992 (Wikipedia). Not checked on the ground; the pin is from Wikipedia and marks the area.",
  hook="A church front left standing alone when the church behind it came down.",
  accn="On 13th Avenue near Boston and Richmond Streets in Newark's Central Ward, within the University Heights housing; look from the street.",
  links=[W('Wickliffe Presbyterian Church'),NR('78001761'),
         L('NJIT: Wickcliffe Presbyterian Church','https://dana-legacy.njit.edu/items/show/474')],
  conf='mixed',brick='?',hours='',
  arch='William Halsey Wood',archw='Wikipedia: designed by William Halsey Wood',
  th=None,thn=None),
]

PIN_NOTES={
 'old-finnish-lutheran-church-lead':'From the HMdb marker position (44 21.115 N, 103 45.853 W), beside the sidewalk in front of the church; a small steepled building shows inside the ring on the aerial.',
 'sierra-city-school':'From the Register list coordinate on Wikipedia; it falls beside State Route 49 among trees that hide the roofs on the aerial, so the pin marks the site.',
 'burroughs-school-conway':'From the Wikipedia article; it falls on Main Street beside the school buildings seen on the aerial.',
 'sayles-hall-brown':'From the Wikipedia article; on the aerial it sits on the hall on the Main Green.',
 'steins-ghost-town-nm':'Moved from the Wikipedia coordinate, which falls on the railroad, about 75 m south onto the cluster of old buildings seen on the aerial south of the tracks.',
 'wickliffe-presbyterian-church-facade-newark':'From the Wikipedia article; the aerial shows rowhouse blocks of the housing development and the facade cannot be picked out, so the pin marks the area only.',
}
