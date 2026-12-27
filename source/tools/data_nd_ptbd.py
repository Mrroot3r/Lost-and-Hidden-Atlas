#!/usr/bin/env python3
# Adams County, North Dakota (Hettinger, Haynes, Reeder and the country round them), batch nd_ptbd, December 27, 2026. Sources: the
# National Register form for the Hettinger post office, the state's site forms on country schools (Dakota Buttes Historical
# Society, 2009 and 2016), the Yellowstone Trail Association's newsletters, the state's engineering report on Mirror Lake, the
# Hettinger tourism pages, North Dakota Tourism and SAH Archipedia. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def SCH(n): return L('State site form, country school survey (PDF)','https://findhistory.nd.gov/AHP_SI_REDACTED%5C32AD00'+n+'web.pdf')
LIST=L('State Historical Society: country schools of Adams County','https://statemuseum.nd.gov/country-schools?lk_county=1')
YT=L('Yellowstone Trail Association: how it began and how it was marked (PDF)','https://yellowstonetrail.org/wp-content/uploads/2024/10/introduction-to-the-yellowstone-trail.pdf')
A39=L('Yellowstone Trail newsletter on the Adams County stones (PDF)','https://yellowstonetrail.org/wp-content/uploads/2024/10/Arrow39.pdf')
BLOG=L('A visit to the stones, 2017','https://wilddakotawoman.blogspot.com/2017/12/yellowstone-trail-redux.html')

BATCH={'key':'nd_ptbd','label':'North Dakota: Adams County','added':'2026-12-27 16:35'}

PLACES=[
N('hettinger-post-office-nd','Hettinger Post Office','Hettinger','nd','post','standing',46.00145,-102.63641,'exact','open','drive','','1937–1938',
'A small federal post office of the New Deal years, one of 321 paid for by an emergency building fund of 1936. The Treasury guessed it would cost $65,000; '
'Henry Huether Jr. of Ashley bid $44,800. Two houses had to be moved off the corner first, so the concrete was not started until October 25, 1937. It was dedicated '
'on July 27, 1938.',
look='One story of dark red wire-faced brick with a thin limestone coping. The front is nearly bare, apart from a fanlight and keystone over the door and granite '
'steps. Inside, the lobby keeps its orange and gray quarry tile floor, orange tile lower walls, dark birch woodwork and the original wood and glass vestibule. '
'The town\'s own page says the inside is hardly changed.',
accn='502 Adams Avenue, at the corner of Main Street. A working post office: the lobby can be seen when it is open.',
links=[L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/9f19470f-7e50-48b6-ab3b-dda0360b004e'),
L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/89001751'),
L('SAH Archipedia: Hettinger Post Office','https://archipediavm.upress.virginia.edu/buildings/ND-01-AD1'),
L('Hettinger: historical sites','https://www.hettingernd.com/historical-sites')],
hours='?',arch='Louis A. Simon',builder='Henry Huether Jr.',
archw='National Register form: Louis A. Simon of the Treasury\'s Office of the Supervising Architect; built by Henry Huether Jr.',
brick='yes',bcol='red',stars='2'),

N('yellowstone-trail-stone-hettinger-nd','Yellowstone Trail Stone, Hettinger','Hettinger','nd','curio','standing',46.00135,-102.63415,'exact','public','drive','','c.1912–1930',
'Before highways had numbers, the Yellowstone Trail was marked across the country in yellow. In southwestern North Dakota and the next corner of South Dakota that '
'meant natural cone-shaped sandstone rocks, stood on end in the ground, painted chrome yellow and lettered YELLOWSTONE TRAIL in black. The trail '
'association worked from 1912 to 1930. This is one of three original stones known in Adams County, and it was set up here for good in 2018.',
look='A tall natural sandstone cone set in concrete above a winding stone wall, on a small paved corner. A sign with a map of the trail stands on '
'its east side. Trail fans call these stones hoodoos. In 2017 the second Hettinger stone stood outside the C & N Cafe on Highway 12.',
hook='A sandstone hoodoo that worked as a road sign for early motorists.',
accn='On the southeast corner of the Adams County Courthouse lawn, on Adams Avenue. Open ground beside the sidewalk, with street parking.',
links=[L('Yellowstone Trail newsletter on the dedication (PDF)','https://yellowstonetrail.org/wp-content/uploads/2024/10/Arrow42.pdf'),A39,YT,BLOG,
L('Hettinger: Yellowstone Trail Marker','https://www.hettingernd.com/historical-site/yellowstone-trail-marker/')],
brick='no',bcol='none',stars='3'),

N('yellowstone-trail-stone-haynes-nd','Yellowstone Trail Stone, Haynes','Haynes','nd','curio','standing',45.9739,-102.4712,'area','view','drive','','c.1912–1930',
'One of three original Yellowstone Trail stones known in Adams County: a natural cone of sandstone, stood on end to show early drivers the way. The trail '
'association worked from 1912 to 1930. Haynes was a railroad town of 1906, first called Gadsden, and had 15 people left in 2020.',
look='The stone is painted a bright neon yellow, and people nearby keep it up (a visitor\'s account of 2017). The village round it is a grid of dirt streets with a '
'few houses between empty lots.',
accn='In the village of Haynes, just off US 12. The sources do not say which corner it stands on or who owns the spot, so look from the street.',
links=[A39,BLOG,YT,W('Haynes, North Dakota')],
brick='no',bcol='none',stars='2',conf='mixed'),

N('mirror-lake-dam-hettinger-nd','Mirror Lake Dam','Hettinger','nd','water','standing',45.99422,-102.63375,'site','public','drive','','1909 or 1911',
'The Chicago, Milwaukee, St. Paul and Pacific Railroad dammed the creek here to give the railroad water. The state\'s engineering report says 1909; a '
'letter printed at the back of it says 1911. The lake was nearly dry in the 1930s, was stocked with fish in 1940, and became the town\'s park after 1946.',
look='A curved bank of earth about 800 feet long and 15 feet high, with a wide concrete spillway at its south end. The lake lies on one side and the creek bed '
'on the other.',
accn='The city owns it. Mirror Lake Park, with a campground, is on the north side of the lake.',
links=[L('State water agency: Mirror Lake restoration report (PDF)','https://www.dwr.nd.gov/info_edu/reports_and_publications/prelim_engineering_reports/pdfs/mirror_lake_restoration.pdf')],
builder='Chicago, Milwaukee, St. Paul and Pacific Railroad',archw='State engineering report on Mirror Lake: the railroad built the dam',
brick='no',bcol='none',stars='2',conf='mixed'),

N('last-great-buffalo-hunt-overlook-nd','Last Great Buffalo Hunt Overlook','Haynes','nd','landmark','marker',45.96430,-102.40743,'exact','public','drive','','1882',
'In June 1882 Teton Lakota hunters rode out from Fort Yates to the valley of Hiddenwood Creek and began one of the last great hunts of wild buffalo. Eight years '
'before, in July 1874, Custer\'s 7th Cavalry had camped in the same valley. The spot is one of ten stops on a self-guided buffalo tour '
'of the country round Hettinger.',
look='A roadside pull-off with picture signs and a replica tipi, looking over the valley of the hunt.',
accn='On the south side of US 12, about 10 to 12 miles east of Hettinger, open all year. The Buffalo Grande Foundation\'s tour page welcomes visitors. Stay at the '
'display: the fields round it are farmland.',
links=[L('North Dakota Tourism: Last Great Buffalo Hunts site','https://www.ndtourism.com/hettinger/historic-sites-forts/native-american-culture/last-great-buffalo-hunts-site'),
L('Hettinger: Buffalo Trails tour','https://www.hettingernd.com/buffalotrails'),
L('Buffalo Tales and Trails: the Hiddenwood hunt','https://buffalotalesandtrails.com/?p=1479')],
brick='no',bcol='none',stars='1'),

N('darling-springs-school-nd','Darling Springs School','Hettinger','nd','school','standing',46.24983,-102.81011,'exact','view','drive','','',
'A two-room country school far bigger than most on this prairie. People nearby called it the queen of the prairie, and it was a community center for '
'more than two-thirds of the twentieth century. The teacher lived in the basement, whose kitchen also served the noon lunches. The state\'s survey form of 2009 gives no '
'building date.',
look='A main block 28 by 56 feet with a smaller front entry, over a full basement of concrete and clay tile covered with stucco. The two rooms were divided by a '
'folding wooden wall. The form noted lightning rods, a buzzer system and a wooden privy, tall four-over-four windows and several openings boarded up. A satellite picture shows '
'boards or debris heaped behind it.',
hook='The queen of the prairie, with the teacher living in the basement.',
accn='On the north side of 18th Avenue NW, just before 9th Street NW, three miles east of Highway 22 and about ten miles north of US 12. The land map shows the ground as belonging to the State of '
'North Dakota; who looks after the building is not known. Look from the road and do not go in.',
links=[SCH('176'),LIST],
brick='?',stars='3',conf='mixed'),

N('whetstone-school-nd','Whetstone School','Reeder','nd','school','standing',46.24389,-102.93302,'exact','view','drive','','early 1900s',
'A two-room country school that its neighbors called the jewel of the prairie. The state\'s survey form (2009) says it was busiest in the early part of the twentieth '
'century and gives no building date. The long addition was probably the teacher\'s home.',
look='A hipped roof over a building of about 26 by 40 feet, on a foundation of prairie stones set in concrete, with an 8 by 40 foot addition. The windows are 8 feet '
'tall. Inside, twelve-foot hardwood folding doors part the two rooms, and a large coal furnace sat in the basement. The form found most of the old windows and openings intact.',
accn='On the east side of 15th Street NW, a little over nine and a half miles north of Reeder. Private land: look from the road.',
links=[SCH('181'),LIST],
brick='?',stars='2',conf='mixed'),

N('maine-school-hettinger-nd','Maine School','Hettinger','nd','school','standing',46.23526,-102.58126,'exact','view','drive','','moved c.1943',
'A one-room prairie school that was moved to this corner about 1943 or 1944 and went on teaching until the spring of 1968. Its first building date is not known.',
look='A simple wood-frame schoolhouse on a homemade concrete foundation, with six windows in pairs along the east side, a stuccoed brick chimney and a small window '
'that lit the coal bin. Two outhouses came with it. The state\'s survey form of 2009 calls the windows fair to poor.',
accn='Just west of the county road (4th Street NE), roughly 16 miles north of Hettinger. Private land: look from the road.',
links=[SCH('174'),LIST],
brick='no',bcol='maybe',stars='2',conf='mixed'),

N('cedar-school-2-hettinger-nd','Cedar School No. 2','Hettinger','nd','school','standing',46.24965,-102.68254,'exact','view','drive','','',
'A country school on a bluff over Cedar Creek, which the state\'s survey form says could be seen for miles. It was a community center into the second half of '
'the twentieth century. The building date is not known.',
look='Two gabled wooden sections end to end, the lower southern one added later, on a homemade foundation of concrete and loose stone. A basketball hoop hangs in the '
'schoolroom. In 2009 the roofs were in poor to very poor condition and most windows on the east side were bare frames.',
hook='A bluff-top schoolroom with a basketball hoop inside.',
accn='On the north side of 18th Avenue NW, just east of the county road that runs 18 miles north from US 12. Private land: look from the road.',
links=[SCH('175'),LIST],
brick='no',bcol='none',stars='2',conf='mixed'),

N('ellefson-school-hettinger-nd','Ellefson School','Hettinger','nd','school','standing',46.08964,-102.70468,'exact','view','drive','','',
'A one-room township school that lived on as a polling place, with three voting booths put in. Writing on the blackboard records the visit of a Korean farm specialist '
'in 1978 and 1979. The building date is not known.',
look='A wooden building of about 20 by 30 feet standing on prairie stones laid without mortar. The state\'s survey form of 2009 found old cedar shingles, traces of white paint '
'on the boards, six windows on the east side and the others boarded up.',
accn='At the southeast corner of 7th Avenue NW and 4th Street NW, about eight miles northwest of Hettinger. Private land: look from the road.',
links=[SCH('178'),LIST],
brick='no',bcol='none',stars='2',conf='mixed'),

N('jordan-township-school-nd','Jordan Township School','Hettinger','nd','school','standing',46.1047,-102.32112,'exact','view','drive','','',
'A one-room country school alone in its windbreak among fields and buttes. The state\'s survey found pews inside and thought it may have been a church for a time; the '
'federal map names list puts a Cedar Valley Church at this spot. The building date is not known.',
look='Wooden lap siding with wide trim boards under the gables, finials on the metal roof and a red brick chimney at the north end. The main room is 36 by '
'22 feet with an entry on the front, and a blackboard covers the whole north wall. When it was recorded in 2016 the glass was whole and the windows still had half curtains.',
accn='On the north side of 8th Avenue NE, about 7 miles north of US 12 on Highway 8 and then a little over 7 miles east. It was locked in 2016 and the owner is not known: look from the road.',
links=[L('State site form, country school survey (PDF)','https://statemuseum.nd.gov/ReDPublicMedia/CRI/SHPO_Public/Sites/32AD00225web.pdf'),LIST],
brick='some',bcol='red',stars='2',conf='mixed'),
]

PIN_NOTES={
 'hettinger-post-office-nd':'OpenStreetMap marks the post office here, and the aerial shows its flat square roof at the corner.',
 'yellowstone-trail-stone-hettinger-nd':'The aerial shows the small paved corner with two pale blocks at the southeast corner of the courthouse lawn, and the thin shadow of the stone behind them.',
 'yellowstone-trail-stone-haynes-nd':'The middle of the village. The stone itself cannot be picked out on the aerial, and no source gives its corner.',
 'mirror-lake-dam-hettinger-nd':'On the top of the bank, which shows clearly on the aerial with the spillway at its south end.',
 'last-great-buffalo-hunt-overlook-nd':'The aerial shows the display and the pull-off loop on the south side of US 12, close to the point the state tourism page gives.',
 'darling-springs-school-nd':'Worked out from the directions and the section number on the state form. The aerial shows a building with a front entry, as described.',
 'whetstone-school-nd':'Worked out from the directions and the section number on the state form. The aerial shows a hipped roof with a long part behind, as described.',
 'maine-school-hettinger-nd':'Worked out from the section number on the state form. The aerial shows a small roof just west of the county road.',
 'cedar-school-2-hettinger-nd':'Worked out from the directions and the section number on the state form. The aerial shows a long narrow roof alone on the bluff.',
 'ellefson-school-hettinger-nd':'Worked out from the directions and the section number on the state form. The aerial shows a small building alone at the corner.',
 'jordan-township-school-nd':'Worked out from the directions on the state form. The aerial shows a small metal roof with an entry at its south end, inside a windbreak.',
}
