#!/usr/bin/env python3
# Chaffee County, Colorado (Salida, Poncha Springs, Buena Vista, Granite and the mining camps), with standing courthouses
# and a few relics of courthouses elsewhere in the state that had been waiting as leads, batch co_xwdq, December 27, 2026.
# Sources: National Register forms, History Colorado's register pages, the Forest Service, Courthouses.co, the museums'
# own pages, the Historical Marker Database and local travel pages. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def F(k): return L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/'+k)
def HC(n): return L('History Colorado register page','https://historycolorado.org/node/%d'%n)
def CH(s): return L('Courthouses.co, '+s.replace('-',' ').title(),'https://courthouses.co/us-states/states-a-g/colorado-2/%s/'%s)
def HM(n): return L('Historical Marker Database','https://www.hmdb.org/m.asp?m=%d'%n)
FS='https://www.fs.usda.gov/r02/psicc/recreation/'

BATCH={'key':'co_xwdq','label':'Colorado: Chaffee County, and waiting courthouses','added':'2026-12-27 01:45'}

PLACES=[
N('salida-smelter-smokestack','Smeltertown Smokestack','Salida','co','industry','standing',38.55247,-106.02403,'exact','view','drive','','1916–1917',
'A 365 foot chimney standing alone outside Salida, all that is left standing tall of the Ohio-Colorado Smelting and Refining Company. '
'Ranchers and farmers had sued over arsenic in the smelter\'s fumes, so the company began this stack in 1916 to carry the smoke higher. It took 264 '
'carloads of brick and tile and cost $43,000. The smelter shut in 1920, about three years after the stack was finished. In the 1970s local people '
'went to court to stop its demolition, and the Salida Museum Association took title in 1974.',
look='An octagonal base about 70 feet high in glazed brick with walls six feet thick, then a round shaft of tile narrowing to 17 feet across, with a steel collar at the '
'top. Three panels at the foot tell the story.',
accn='Off County Road 152 northwest of Salida. The base is fenced with keep out signs. Read the panels and look from outside the fence. The yards around it are working private ground.',
links=[F('9c36bf19-2838-4aaf-a480-f994b008fa1d'),L('Salida Museum','https://salidamuseum.org/?p=228'),HM(293381)],
builder='Ohio-Colorado Smelting and Refining Company',archw='The National Register form names the company that put it up; it names no designer.',
brick='no',bcol='glazed',stars='4'),

N('f-street-bridge-salida','F Street Bridge','Salida','co','bridge','standing',38.53784,-105.99029,'exact','public','walk','','1906–1907',
'A two-arch concrete bridge over the Arkansas River at the foot of Salida\'s main street. It is a Luten arch, an early patented type, and the oldest left in Colorado by the '
'Pueblo Bridge Company. Work ran through 1906 and finished in April 1907. The contract was for $18,500, and the city docked the builder $2,080.',
look='Two 60 foot arches, 128 feet overall. A plate on it reads in part "Erected AD 1906 By the City of Salida". See it from the riverside park.',
accn='A city bridge still in use at the north end of F Street. Walk across it or look from the park beside the river. There is parking at the far end of the bridge.',
links=[F('a1c57b18-7602-47bd-9ead-92acef449475')],
builder='Pueblo Bridge Company',archw='The National Register inventory form names the Pueblo Bridge Company as builder.',
brick='no',th=[38.53795,-105.98996],thn='Lot at the far end of the bridge',stars='3'),

N('manhattan-hotel-salida','Manhattan Hotel (FIBArk Building)','Salida','co','hotel','standing',38.53767,-105.99067,'exact','view','walk','hotels','1901',
'A small brick hotel dressed up as a castle, right on the river where railroad passengers walked over from the depot. It was built in 1901 with a saloon and restaurant '
'below and rooms above. It stood empty in the 1930s, and the FIBArk boat race used it until 1976.',
look='Two stories of brick with stone bands, a stone battlement along the roof, stubby stone turrets, big rose windows at the river corner and a pattern of latticework in the brick.',
accn='225 North F Street, beside the F Street Bridge. Private business property: look from the sidewalk and Riverside Park.',
links=[F('45570379-1262-4011-b13b-dffae4c65ada')],brick='?',stars='3'),

N('salida-downtown-historic-district','Downtown Salida','Salida','co','town','standing',38.5356,-105.9906,'site','public','walk','','1880–1930',
'A railroad town. The Denver and Rio Grande laid it out in April 1880 under the name South Arkansas, trains came on May 1, and the first depot was a boxcar. Its streets of brick storefronts '
'were built between 1880 and 1930, while the railroad was the town\'s main business.',
look='Look for the stamped metal fronts on East First Street. Number 132, built between 1898 and 1904, came from Mesker Brothers of St. Louis. Number 131 has another by a maker nobody has identified.'
'',
accn='Public streets and sidewalks, with shops and restaurants in most of the buildings. Street parking.',
links=[F('bb8e79be-63fe-4066-958e-d5f70ab6a87e')],brick='?',stars='3'),

N('salida-steam-plant','Salida Steam Plant','Salida','co','industry','standing',38.53809,-105.99178,'exact','open','walk','','1887–1963',
'The power house that lit Salida. The oldest part is from 1887, a bigger coal-fired plant came in 1892, and it was enlarged over the years to 1945. It ran on and off from 1931, '
'closed for good in 1963 and filled with pigeons. Local people bought it for $35,000 in 1987 and gave it to the city, and it has been a theater since 1989.',
look='A big plain plant beside the river, part wood frame and part brick, with a sculpture garden outside.',
accn='220 West Sackett Avenue. A city theater and event hall: the inside is open for events. The garden and river walk are outdoors.',
hours='?',links=[L('Salida SteamPlant history','https://www.salidasteamplant.com/steamplant-history'),HM(52403)],
builder='Salida Edison Electric Light Company',archw='The plant\'s own history page names the company that built it.',brick='?',stars='3'),

N('chaffee-county-poor-farm-salida','Chaffee County Poor Farm','Salida','co','inst','standing',38.55203,-106.03312,'exact','view','drive','hotels','1892',
'The county bought 120 acres in January 1891 and built this house the next year for people with nowhere else to go. Up to 30 lived here at a time and raised their own food. The city bought it in the 1940s '
'(sources give 1944 and 1945), it became a grange hall and hosted county fairs, and from the 1980s it was an inn.',
look='Two stories of red brick with a hipped roof, in a T shape, with the old wooden barn beside it.',
accn='8495 County Road 160, northwest of Salida. Private: it has been rented as a holiday house. Look from the road unless you are staying.',
links=[F('082e929d-330f-4791-bdfe-c02aef4d29b4'),HC(5992),W('Chaffee County Poor Farm')],
builder='Lawrence Brothers',archw='The National Register form: built by Lawrence Brothers of Buena Vista.',brick='yes',bcol='red',stars='3'),

N('cleora-cemetery','Cleora Cemetery','Salida','co','burial','standing',38.50934,-105.9686,'exact','public','walk','cemeteries','c.1880–1948',
'The only thing left of Cleora. The Santa Fe Railroad laid the town out in 1878 on its hoped-for line up the Arkansas. The rival Denver and Rio Grande won the route, passed '
'Cleora by and started Salida instead, and Cleora\'s people moved. Its graveyard stayed in use until 1948.',
look='A frontier hillside graveyard with no roads or rows, graves set wherever a family liked the spot. Most are on the higher ground among the trees. The metal sign says 1885, but the '
'earliest graves are from about 1880.',
accn='On the south side of US 50 about 1.4 miles east of Salida. A gravel road leads to a turnout at the fence, where an opening by the sign lets walkers in. Publicly owned.',
links=[F('66db79f1-4428-4e1e-be70-5d82559c832c')],brick='?',stars='3'),

N('hutchinson-homestead-poncha-springs','Hutchinson Homestead','Poncha Springs','co','farm','standing',38.52017,-106.04168,'exact','open','drive','','1868–1874',
'Joseph Hutchinson and Annabel McPherson\'s ranch, begun in 1868. A marker in town calls this house the first frame house of milled lumber in the valley. The boards came from Canon City by ox team. The marker says '
'it was finished in 1873; the National Register form says 1874. The family later gave the place to the Town of Poncha Springs.',
look='A board and batten house with carved trim along the eaves, among log and frame ranch buildings.',
accn='8913 West US 50, on the north side of the highway between Salida and Poncha Springs. A museum, closed in the cold months. Ask before a special trip.',
hours='Sat and Sun 1-4 through September, or by appointment',links=[F('627dcec4-acbe-462b-9f7c-c7e1cb2f121a'),L('Salida Chamber of Commerce','https://salidachamber.org/?p=789'),HM(281265)],
brick='some',stars='3'),

N('poncha-springs-schoolhouse','Poncha Springs Schoolhouse','Poncha Springs','co','school','standing',38.51419,-106.07357,'exact','open','drive','','1881–1883',
'A handsome brick school begun in 1881 and finished in 1883 for a town that expected to be bigger. A fire a few years later took most of the wooden buildings, 17 saloons among them, and the school came through. Children '
'used it until 1957. It is now the town hall, with one classroom kept as a museum.',
look='Two stories of red brick with stone corners, tall windows and a bell tower, and a stone panel with the date above the upper windows. Inside are pressed tin ceilings, slate boards and the original stage curtain.',
accn='330 Burnett Avenue. No museum hours were found: ask at the town hall to see the classroom.',hours='?',
links=[F('9515ad67-5fc1-4f01-b148-2034ad0c3fc9'),HC(5985),W('Poncha Springs Schoolhouse')],
builder='C. B. Furnash; Robert Smith',archw='The National Register form names C.B. Furnash as contractor and Robert Smith as subcontractor.',brick='yes',bcol='red',stars='3'),

N('jackson-hotel-poncha-springs','Jackson Hotel','Poncha Springs','co','tavern','standing',38.51265,-106.077,'exact','view','drive','hotels','1878',
'A stage stop built in 1878 by Henry A. Jackson, a Kentuckian who had been a steamboat captain at Memphis. The marker outside claims a guest list of Frank and Jesse James, Billy the Kid, Ulysses S. Grant and Susan B. Anthony, '
'which is the hotel\'s own legend and not checked.',
look='A plain two-story wooden hotel close to the road. A marker of 2002 tells the story.',
accn='6340 US 285 in the old part of Poncha Springs. Private: look from the road. What it is used for now was not found.',
links=[HM(117048),HM(309473)],brick='?',stars='3'),

N('maysville-school-co','Maysville School','Maysville','co','school','standing',38.53951,-106.19054,'exact','view','drive','','1882',
'The school of Maysville, a mining supply town that boomed in 1879 and 1880 and claimed about a thousand people. The school went up in 1882 with two stories and had been cut down to one by 1912. Classes ended in 1939, it '
'did time as a bus garage, and the Salida Museum Association took it on in 1977 and restored it.',
look='A long low frame schoolhouse with a bell tower. The teacher lived in the west end. Old desks are kept inside.',
accn='Just south of US 50 at Maysville, about 10 miles west of Salida. No opening days were found: look from the road, and ask the Salida Museum about going in.',
links=[F('5e088eca-edbc-4418-9b82-87954e48b7eb'),L('Salida Museum on the school','https://salidamuseum.org/?p=256'),W('Maysville School')],brick='?',stars='2'),

N('stone-bridge-browns-canyon','Stone Bridge (Brown\'s Canyon Bridge)','Salida','co','bridge','standing',38.61274,-106.06188,'exact','public','drive','','1908',
'Called the Stone Bridge, but it is concrete: a county road bridge of 1908 over the Arkansas River at the lower end of Brown\'s Canyon. The State Engineer, Thomas W. Jaycox, was behind the design and the Pueblo Bridge Company built it. '
'It carried a county road across the river to the ranches and is an early concrete girder bridge.',
look='Two 40 foot spans with curved brackets, a concrete balustrade and two dedication plaques.',
accn='County Road 191, at the Stone Bridge river access of the Arkansas Headwaters Recreation Area, with parking on the west bank. A gate closes the east side.',
links=[F('87c612e1-1dad-400d-abfb-069be9036b47')],
arch='Thomas W. Jaycox',builder='Pueblo Bridge Company',archw='The National Register form names State Engineer Thomas W. Jaycox and the Pueblo Bridge Company.',
brick='no',th=[38.61161,-106.06459],thn='River access lot off County Road 191',stars='2'),

N('morley-bridge-romley','Morley Bridge and the site of Romley','St. Elmo','co','rail','standing',38.67508,-106.36478,'exact','public','walk','stations','1881',
'An iron railroad bridge at 10,520 feet, put up in 1881 by the Denver, South Park and Pacific on its climb to the Alpine Tunnel. It is the oldest vehicle truss in Colorado that can be dated. '
'Trains crossed until 1926 and cars until 1992. The town beside it was Morley, then Romley from 1897, with every building painted red. Those buildings are gone.',
look='An 80 foot wrought iron truss on stone abutments over Pomeroy Gulch, with a plank deck. Where the road rejoins the old grade, look for the bottom station of the Mary Murphy Mine\'s aerial tramway, built about 1891.',
accn='On County Road 295, about 2 miles south of St. Elmo. The National Register form lists the bridge as Forest Service property. It is for walkers; the road dips past it. The road is rough and closed by snow from about October to June. Much of the ground around Romley is private.',
links=[F('3242b267-63a3-4766-bf41-3dc469286013'),L('Hancock Road guide','https://4x4explore.com/rds/h_rds/hancock.html'),L('Salida.com, ghost towns','https://salida.com/?p=340')],
builder='New Jersey Iron Company',archw='The National Register form: ironwork by the Trenton Works of the New Jersey Iron Company.',brick='no',stars='3'),

N('mary-murphy-mine','Mary Murphy Mine','St. Elmo','co','mine','ruins',38.66825,-106.35145,'site','view','hike','','c.1870–1925',
'The mine that kept St. Elmo and Romley alive. It worked from the 1870s to 1925 and gave about 220,000 ounces of gold. Two aerial tramways carried the ore down the mountain to the railroad at Romley.',
look='Old mine buildings falling apart high in Pomeroy Gulch, with dumps, tracks and pieces of the tramway.',
accn='Private property and unsafe: look from the road and do not go into any building. From County Road 295 about 3 miles above St. Elmo a signed track climbs about a mile, on foot or by four wheel drive. Snow closes it from about October to June.',
links=[W('Mary Murphy Mine'),L('Fourteener Country, mine trail','https://fourteenernet.com/trails/mary-murphy-mine-trail'),L('Hancock Road guide','https://4x4explore.com/rds/h_rds/hancock.html')],
brick='?',stars='3'),

N('hancock-ghost-town-co','Hancock','St. Elmo','co','town','ruins',38.6402,-106.3612,'site','public','drive','stations','c.1880–c.1910',
'A railroad camp at 11,000 feet for the men who dug the Alpine Tunnel, the bore that took narrow gauge trains under the Continental Divide. About 200 people lived here. It was given up around 1910, when the tunnel closed.',
look='Very little: a few rotting foundations in an open meadow, one of them said to be a saloon. The point is the walk. The Alpine Tunnel Trail starts here and follows the old railroad grade to the closed east end of the tunnel.',
accn='At the end of County Road 295, about 5.5 miles from St. Elmo. National forest, with a lot for 6 to 8 vehicles at the trailhead. High clearance helps. Usually clear of snow from June to October only.',
links=[L('Forest Service, Alpine Tunnel Trail','https://fs.usda.gov/r02/psicc/recreation/trails/alpine-tunnel-trail-1438'),L('Uncover Colorado, Hancock','https://www.uncovercolorado.com/ghost-towns/hancock')],
brick='?',th=[38.63939,-106.36191],thn='Forest Service lot at the Alpine Tunnel trailhead',stars='3'),

N('vicksburg-mining-camp-co','Vicksburg','Granite','co','town','standing',38.9991,-106.3768,'site','public','drive','','1867; 1881',
'A gold and silver camp in Clear Creek Canyon with one street of log cabins under tall poplars. The miners packed the trees in as saplings on burros and watered them from ditches along the street. The Forest Service gives 1867 for the '
'first settlement, and the town was platted in 1881. At its height it had about 40 buildings and perhaps 700 people.',
look='A shady lane between two rows of old cabins, with the ditches and mining gear still there and a small museum.',
accn='About 8 miles up County Road 390 from US 24, on national forest land. The cabins are private: stay on the street. The museum opens some summer weekends. The gravel road is not cleared of snow in winter. No toilets or water.',
links=[L('Forest Service, Vicksburg',FS+'vicksburg-mining-camp-interpretive-site'),L('Uncover Colorado, Clear Creek Canyon','https://www.uncovercolorado.com/vicksburg-winfield-ghost-towns'),W('Vicksburg, Colorado')],
brick='?',th=[38.99822,-106.37455],thn='Forest Service trailhead lot across the road',stars='3'),

N('winfield-mining-camp-co','Winfield','Granite','co','town','standing',38.9852,-106.44144,'site','public','drive','cemeteries','1881–1918',
'The camp at the head of Clear Creek Canyon. A cabin stood here in 1861, the town was laid out in 1881, and about 1,500 people were here in 1890. The last ore went out in 1918.',
look='A handful of cabins round a meadow under high peaks. The log schoolhouse with its tall false front and the Ball Cabin are museums. Interpretive signs explain the rest. The old cemetery is a short way northwest.',
accn='About 12 miles up County Road 390 from US 24, 4 miles beyond Vicksburg, on national forest land. The other cabins are private summer homes. The museums open on some summer weekends. The first miles cross private land, and the road is not cleared in winter.',
links=[F('d28e7fb6-8514-43ee-9c85-10b32d5893a2'),L('Forest Service, Winfield',FS+'winfield-mining-camp-interpretive-site'),L('Uncover Colorado, Clear Creek Canyon','https://www.uncovercolorado.com/vicksburg-winfield-ghost-towns')],
brick='?',stars='3'),

N('granite-stage-stop-commercial-hotel','Granite Stage Stop and Commercial Hotel','Granite','co','tavern','standing',39.04478,-106.26506,'exact','view','drive','hotels','c.1867–c.1895',
'A log stage station of about 1867, when Granite was a gold camp on the road to Leadville and soon the county seat. Barlow and Sanderson\'s coaches stopped here. It grew into the Commercial Hotel and took in miners, a surgeon and a '
'blacksmith. Fires in 1893, 1897 and 1939 thinned out the rest of the town.',
look='A long low L of squared logs with boards across the street front. The log building beside it was the livery stable and blacksmith\'s shop: look for its big plank doors on iron strap hinges.',
accn='On County Road 397 in Granite, just east of the river. Private: look from the road.',
links=[F('b1aa2b03-d6fc-49f2-b430-380efdf67abd')],brick='?',apart='pine-hall-granite: two separate buildings a few doors apart, each with its own National Register form',stars='3'),

N('pine-hall-granite','Pine Hall','Granite','co','civic','standing',39.04447,-106.26501,'exact','view','drive','','c.1896',
'Granite\'s community hall, given by August and Elizabeth Pine about 1896. It served for weddings, funerals and shows. In 1934 its cellar held rutabagas for people on relief. It is the only whole false front left in town.',
look='A one-room wooden hall behind a tall flat front with a door between two tall windows.',
accn='On County Road 397 in Granite. A private home now: look from the road.',
links=[F('cf6a2190-3c97-481d-982a-847ef378ca73')],brick='?',apart='granite-stage-stop-commercial-hotel: two separate buildings a few doors apart, each with its own National Register form',stars='2'),

N('gas-creek-school-nathrop','Gas Creek School','Nathrop','co','school','standing',38.72276,-106.08691,'exact','view','drive','','1909',
'A brick country school of 1909, built on the plan of the one it replaced and probably with some of its windows and doors. George Cooper, an English-born mason from Buena Vista, did the work. Classes ended in 1958.',
look='One room of orange brick under a hipped roof, with a bell tower over the door. Pupils carved their initials in the bricks. Two outhouses, a home-made swing and a seesaw are still in the yard.',
accn='West side of US 285, about 1.6 miles south of Nathrop. A private home now: look from the road.',
links=[F('fea044ae-2fbe-4d57-ae36-8f4a3df8d481')],
builder='George Cooper',archw='The National Register form names George Cooper as architect or builder and quotes the newspaper on him starting the work.',brick='?',stars='2'),

N('buena-vista-depot-co','Buena Vista Depot','Buena Vista','co','rail','standing',38.84206,-106.13309,'exact','open','walk','stations','1891',
'The last whole railroad depot in Chaffee County, built in 1890 and 1891 for the line best known as the Denver, South Park and Pacific. Trains stopped in the 1920s. In 1927 a retired First World War tank dragged the '
'building across town, and it became an office and home for some tourist cabins. After a fire in 2002 it was given to Buena Vista Heritage, moved here and opened as a museum in 2011.',
look='A wooden depot with waiting room, freight room and the agent\'s rooms. The caboose beside it is painted red on one side and brown on the other, for two different railroads.',
accn='116 US 24 North, in McPhelemy Park at the corner of Main Street. Open in summer, closed for the winter.',hours='?',
links=[HC(5716),L('Buena Vista Heritage, depot','https://buenavistaheritage.org/depot-caboose'),L('Fourteener Country, depot','https://www.fourteenernet.com/things-to-do/buena-vista-depot-transportation-museum')],brick='?',stars='3'),

N('turner-farm-buena-vista','Turner Farm and Apple Orchard','Buena Vista','co','farm','standing',38.8385,-106.142,'exact','open','walk','','c.1885–1918',
'A small farm kept whole inside the town, with an orchard of about 55 trees set out in 1911. Gilbert Walker began the house in 1910 and sold it two years later to Clara Turner Kroll for $5,000. The homestead cabin is older. '
'Buena Vista Heritage bought the farm in 1997.',
look='The frame farmhouse, the old cabin, a chicken house of 1915 and a two-story log barn of 1918, round the apple trees.',
accn='829 West Main Street. Run as a museum farm by Buena Vista Heritage. Opening times were not listed: ask before you go.',hours='?',
links=[L('Buena Vista Heritage, Turner Farm','https://buenavistaheritage.org/history-of-turner-farm'),L('Buena Vista Heritage, locations','https://buenavistaheritage.org/locations-and-hours')],brick='?',stars='2'),

N('grace-church-buena-vista-co','Grace Church','Buena Vista','co','worship','standing',38.84105,-106.13415,'exact','open','walk','','1888–1889',
'A little wooden Episcopal church built by the Lannan Brothers, a Buena Vista firm, for $2,160 and consecrated on September 13, 1889. History Colorado dates it 1883, but the National Register form has the building contract let years later. '
'Since 2002 Episcopalians and Methodists have shared it.',
look='Board and batten walls crossed with extra timber to look half-timbered, a steep roof and a stained glass window with wooden tracery.',
accn='203 West Main Street, at Park Avenue. Open for services; look from the sidewalk at other times.',hours='Services Sun 9 am',
links=[F('6e93b235-ea9c-4058-9aa9-1b6e041e9fd9'),L('Grace Church','https://gracechurchbvco.org/'),W('Grace Church (Buena Vista, Colorado)')],
builder='Lannan Brothers',archw='The National Register form names the Lannan Brothers as contractors and says the architect is not known.',brick='?',stars='2'),

N('st-rose-of-lima-buena-vista','Old St. Rose of Lima Church','Buena Vista','co','worship','standing',38.8389,-106.1307,'exact','view','walk','','1879–1880',
'The Catholic church of a new mining town, begun in 1879 and finished in 1880. Services were held in it until 1968. It was about to be lost when it was saved and moved from West Main Street to this park in 1969. The Chamber of Commerce '
'had it from 1978 to 2021, and it is now a Montessori school.',
look='A narrow wooden church in the Carpenter Gothic style, under trees beside the highway. A marker near the road gives its history.',
accn='343 US 24 South, in Forest Square Park. It is a school: look from the park and the road, and stay clear when children are there.',
links=[HM(293249)],brick='?',stars='2'),

N('midland-tunnels-buena-vista','Midland Tunnels','Buena Vista','co','rail','standing',38.87704,-106.14639,'site','public','drive','','1887',
'A run of short railroad tunnels blasted through granite beside the Arkansas River for the Colorado Midland, which reached Buena Vista in 1887. A magazine writer remembered a train long enough to be in all four at once. '
'The railroad died after the First World War, and its bed became a county road, so you drive through the tunnels.',
look='Four bare rock tunnels in about a third of a mile, with daylight between them and the river below. The northern one stands apart from the rest. Elephant Rock is beyond the last.',
accn='County Road 371 north of Buena Vista, along the east bank of the river. The tunnels are narrow: go slowly. Public river land, with a lot south of the tunnels. Whether snow is cleared was not found.',
links=[L('Uncover Colorado, Midland tunnels','https://www.uncovercolorado.com/activities/midland-railroad-tunnels'),L('Colorado Central Magazine','https://www.coloradocentralmagazine.com/?p=23132'),L('Buena Vista Heritage, Colorado Midland','https://buenavistaheritage.org/colorado-midland')],
builder='Colorado Midland Railway',archw='Buena Vista Heritage and Uncover Colorado name the railroad that built them.',brick='?',th=[38.87476,-106.14344],thn='River lot off Fourmile Creek Road, south of the tunnels',stars='3'),

N('turret-co','Turret','Salida','co','town','standing',38.6402,-105.98905,'site','view','drive','','1897–1939',
'A gold camp in the hills north of Salida, begun in 1897 as Camp Austin. A few hundred people lived here at its peak around 1905, working the Vivandiere and the Gold Bug. The post office closed in October 1939. Lots were sold off '
'again in 1999, and some old ruins came down to make way for new houses.',
look='Old log cabins and frame buildings scattered among newer ones. The Spear Cabin, a log house of 1903 or earlier that was the last post office, was repaired in 2001 and 2002.',
accn='About 14 miles north of Salida by gravel road, rough in places. Everything beside the road is private and people live here: look from the public road only. Winter conditions were not checked.',
links=[L('Spear Cabin, State Register form (PDF)','https://historycolorado.org/sites/default/files/media/documents/2020/cf_2904_sr_nomination.pdf'),L('Western Mining History, Turret','https://westernmininghistory.com/towns/colorado/turret'),L('Salida.com, ghost towns','https://salida.com/?p=340')],brick='?',stars='2'),

# ---- courthouses and courthouse relics elsewhere in Colorado
N('jackson-county-courthouse-walden','Jackson County Courthouse','Walden','co','gov','standing',40.73144,-106.28391,'exact','view','walk','','1912–1913',
'The only courthouse Jackson County has had. The county was made in 1909, rented rooms for a few years, and built this in 1912 and 1913 to the design of William N. Bowman of Denver. It is still in use.',
look='Two stories with a tall four-column portico on the east front and a balustrade along the flat roof. History Colorado describes walls of locally quarried stone; another account calls it buff brick and stone. Most of the first interior is still in place.',
accn='396 LaFever Street, in the middle of Walden. A working courthouse: look from the lawn, or go in during office hours.',
links=[HC(7367),CH('jackson-county')],arch='William N. Bowman',builder='J. H. Searles',archw='History Colorado and Courthouses.co name William Norman Bowman; Courthouses.co names J H Searles as contractor.',brick='?',stars='3'),

N('rico-city-hall','Dolores County Courthouse (Rico City Hall)','Rico','co','gov','standing',37.69287,-108.03018,'exact','view','walk','','1891–1893',
'The county courthouse of a silver town, built when about 4,000 people lived in Rico. The National Register form dates it 1892 and 1893 and found no plan; since the two floors do not match, it thinks the builder, a Mr. Carpenter, and his masons made it up as they went along. '
'Courthouses.co dates it 1891 and 1892 and credits the Denver architect John J. Huddart. The county seat moved to Dove Creek in 1945.',
look='A basement of cut red sandstone with two stories of red brick above. The bricks came from Durango by rail.',
accn='2 North Commercial Street. Town property: look from the street, or ask at the town office. The building also holds the public library.',
links=[F('23294f0b-dad6-4c70-9f01-e8f35b7b92b9'),CH('dolores-county')],arch='John J. Huddart',builder='Charles H. Carpenter',archw='Courthouses.co names John James Huddart as architect and Charles H Carpenter as contractor; the National Register form names a Mr. Carpenter as builder and found no plan.',brick='yes',bcol='red',stars='3'),

N('eagle-county-courthouse-eagle','Old Eagle County Courthouse','Eagle','co','gov','standing',39.65167,-106.82729,'exact','view','walk','','1931–1932',
'A small Art Deco courthouse built in 1931 and 1932 for $80,986. Eagle had won the county seat from Red Cliff in 1921 and made do with the Woodman Hall until then. County offices use it now.',
look='Two stories of buff brick with a flat roof and a curved, glass-walled entrance on the west side.',
accn='500 Broadway, in the center of Eagle. County offices: look from the sidewalk.',
links=[CH('eagle-county')],arch='C. Francis Pillsbury',builder='Alfred C. Larsen',archw='Courthouses.co names Francis Pillsbury and Alfred C Larsen, both of Denver.',brick='no',bcol='buff',stars='2'),

N('elbert-county-courthouse-kiowa','Old Elbert County Courthouse','Kiowa','co','gov','standing',39.34696,-104.46723,'exact','view','walk','','1912–1913',
'Elbert County\'s third courthouse, built in 1912 and 1913 on the plains southeast of Denver. The courts moved to a new building in 2008, and the county offices stayed.',
look='Two stories of red brick on a raised basement, with a stone lintel over the south door. The old woodwork, the high ceilings and the upstairs courtroom are still there.',
accn='215 Comanche Street. County offices: look from the street, or go in during office hours.',
links=[CH('elbert-county')],arch='John J. Huddart',builder='M. J. Kenney',archw='Courthouses.co names John James Huddart and M J Kenney, both of Denver.',brick='yes',bcol='red',stars='2'),

N('garfield-county-courthouse-glenwood-springs','Garfield County Courthouse','Glenwood Springs','co','gov','standing',39.54721,-107.32624,'exact','view','walk','','1928–1930',
'The third courthouse of a county whose first was a log cabin at Flat Tops. It was built between 1928 and 1930 for $203,111 and is still where the courts sit. A wing was added on the north in the 1980s.',
look='Four stories of buff brick and concrete in the Art Deco manner, with the entrance bay standing forward.',
accn='109 8th Street. A working courthouse: look from the sidewalk.',
links=[CH('garfield-county')],arch='Robert K. Fuller',builder='A. E. Danielson & Sons',archw='Courthouses.co names Robert K Fuller and A E Danielson & Sons of Denver.',brick='no',bcol='buff',stars='2'),

N('mesa-county-courthouse-grand-junction','Mesa County Courthouse','Grand Junction','co','gov','standing',39.06892,-108.56323,'exact','view','walk','','1922–1924',
'Built between 1922 and 1924 for $293,000. Before it the county held court in an old opera house, one wall of which was left standing when the rest came down in 1934.',
look='Dark buff brick faced with Indiana limestone in the classical style, with brass doors and ornate grilles on the south front. A wing of 1974 stands behind.',
accn='544 Rood Avenue. County offices: look from the sidewalk.',
links=[CH('mesa-county')],arch='Eugene G. Groves',builder='J. Everett Young',archw='Courthouses.co names Eugene Groves of Denver as architect and J. Everett Young\'s construction firm.',brick='no',bcol='buff',stars='2'),

N('routt-county-courthouse-steamboat-springs','Routt County Courthouse','Steamboat Springs','co','gov','standing',40.48488,-106.83158,'exact','view','walk','','1922–1923',
'Routt County\'s fourth courthouse, built in 1922 and 1923 for $122,000. The first was a log cabin that cost $100. The county took over a jail cell from the old seat at Hahns Peak that had once held the outlaw Harry Tracy, and a sheriff is said '
'to have locked himself in it.',
look='Three stories of buff brick with bands of white terra cotta. The middle steps forward and up, with Doric columns round an arched door.',
accn='522 Lincoln Avenue, the main street. County offices: look from the sidewalk.',
links=[CH('routt-county')],arch='Robert K. Fuller',builder='A. E. Danielson & Sons',archw='Courthouses.co names Robert K. Fuller, and E. Danielson & Sons of Denver as contractor.',brick='no',bcol='buff',stars='2'),

N('san-juan-county-courthouse-silverton','San Juan County Courthouse','Silverton','co','gov','standing',37.81483,-107.66212,'exact','view','walk','','1907–1908',
'A grand courthouse for a tiny county high in the San Juan Mountains, finished in 1908. It took over from rooms in the Grand Imperial Hotel, and it was restored between 1999 and 2003.',
look='A buff brick building shaped so that its halls meet at a fountain under the tower. Outside are porches with columns and a tall clock tower with a white cupola and a gold dome. The old brick jail behind is a museum.',
accn='1557 Greene Street, at the north end of Silverton. A working courthouse: look from the lawn, or go in during office hours.',
links=[CH('san-juan-county')],arch='James Murdock',builder='Brown & Schepforman',archw='Courthouses.co names James Murdock as architect and Brown & Schepforman of Denver as contractor.',brick='no',bcol='buff',stars='3'),

N('summit-county-courthouse-breckenridge','Summit County Courthouse','Breckenridge','co','gov','standing',39.48251,-106.04453,'exact','view','walk','','1908–1910',
'Built between 1908 and 1910 for $75,000, to replace a converted store building. It is still the county courthouse.',
look='Two stories of red brick trimmed in gray sandstone and gray brick, with a stone pediment over the door and a white domed lookout tower on the roof. Inside is an eight-sided hall with a golden oak stair.',
accn='208 East Lincoln Avenue. County offices: look from the sidewalk, or go in during office hours.',
links=[CH('summit-county')],arch='John J. Huddart',builder='Ladd Sanger Contracting Company',archw='Courthouses.co names John James Huddart of Denver and the Ladd Sanger Contracting Company.',brick='yes',bcol='red',stars='3'),

N('teller-county-courthouse-cripple-creek','Teller County Courthouse','Cripple Creek','co','gov','standing',38.74681,-105.18063,'exact','view','walk','','1904–1905',
'The courthouse of the gold camp, built in 1904 and 1905 for $60,000. The county had been made only in 1899. It bought and cleared a block of 1896 that it had shared with a hotel, and built this instead.',
look='Two stories of red brick on a high stone basement, stepped into the slope, with an arched door and three big arched windows for the courtroom above. The old county jail is just to the west.',
accn='101 West Bennett Avenue. A working courthouse: look from the sidewalk.',
links=[CH('teller-county')],arch='A. J. Smith',builder='J. E. Devy',archw='Courthouses.co names A J Smith as architect and J E Devy as contractor.',brick='yes',bcol='red',stars='2'),

N('old-clear-creek-county-courthouse','Old Clear Creek County Courthouse','Georgetown','co','gov','standing',39.70625,-105.69783,'exact','view','walk','','1868',
'Built in 1868 as a grocery and bakery by John Fillius and J. G. Mahany, and turned into the county courthouse in 1874. It served for a hundred years. When the present courthouse was built in the 1970s this one was moved here from that lot.',
look='A plain white two-story wooden block with a door set back in the middle of the front.',
accn='613 6th Street, at Argentine Street. Look from the sidewalk. What it is used for now was not found.',
links=[CH('clear-creek-county')],builder='John Fillius; J. G. Mahany',archw='Courthouses.co names John Fillius and J G Mahany as both designers and builders.',brick='?',stars='2'),

N('grand-county-log-courthouse','Log Courthouse at Pioneer Village','Hot Sulphur Springs','co','gov','standing',40.07243,-106.10068,'site','open','walk','','1891',
'Grand County\'s first courthouse in Hot Sulphur Springs, a one-story log cabin used from 1891 to 1902. It is kept with the county\'s old jail, a country school, a ranch house and a blacksmith\'s shop round the town\'s 1924 school, which is the museum.',
look='A small log building among others of its time on the museum\'s grounds. The jail beside it held prisoners from 1897 to 1937.',
accn='Pioneer Village Museum, 110 East Byers Avenue. Check winter hours before a trip.',hours='Wed-Sun 10-4',
links=[L('Grand County Historical Association','https://grandcountyhistory.org/?p=162'),CH('grand-county')],brick='?',stars='2'),

N('weld-county-log-courthouse','Weld County Log Courthouse at Centennial Village','Greeley','co','gov','standing',40.43641,-104.70323,'site','open','walk','','1861',
'Weld County\'s first courthouse is a one-room log cabin that Andrew Lumry built in 1861 on his own farm beside the South Platte River. It served until 1869, when the county seat moved. It was later taken down and put up again at this museum of old buildings.',
look='A very small log cabin among some 35 historic buildings on eight acres.',
accn='Centennial Village Museum, 1475 A Street. Admission is charged. Open in summer only.',hours='Sat and Sun 9-3, late May to end of August',
links=[CH('weld-county'),L('Centennial Village Museum','https://greeleyco.gov/museums/visit/centennial-village-museum')],builder='Andrew Lumry',archw='Courthouses.co names Andrew Lumry as designer and builder.',brick='?',stars='3'),

N('lincoln-county-courthouse-portico-hugo','Portico of the 1923 Lincoln County Courthouse','Hugo','co','gov','traces',39.1323,-103.47334,'exact','public','walk','','1923',
'When Lincoln County pulled down its 1923 courthouse for a new one in 1991 and 1992, it kept the stone portico and two lamp standards and set them at the door of the new building.',
look='The old stone portico and its lamps against a plain red-roofed modern county building, at the middle of the east side.',
accn='103 3rd Avenue. Lincoln County owns the building. It has its own parking: look from outside.',
links=[CH('lincoln-county')],arch='John J. Huddart',builder='Edward Kress Construction Company',archw='Courthouses.co names both for the 1923 courthouse.',brick='?',stars='1'),

N('julesburg-public-library','Julesburg Public Library','Julesburg','co','library','standing',40.98859,-102.26394,'exact','open','walk','','1936–1937',
'A library built by a women\'s club that would not give up. The idea came up at a temperance meeting in 1913, the Julesburg Woman\'s Club formed the next year, and in 1935 it hired an architect and asked for federal relief money. Ground was broken in '
'February 1936 and the library was dedicated in October 1937. The club still looks after it.',
look='A low stuccoed block building with a club room. Its fireplace is made of stones picked out in Big Thompson Canyon and loaded by relief workers.',
accn='320 Cedar Street, across from the courthouse. A working library.',hours='?',
links=[HC(8130),HC(3830)],arch='Stanley Morse',archw='History Colorado names the Denver architect Stanley Morse.',brick='?',stars='2'),
]

PIN_NOTES={
'f-street-bridge-salida':'The bridge deck as seen on the satellite picture.',
'salida-downtown-historic-district':'The National Register point, in the middle of the business blocks.',
'salida-steam-plant':'The irregular building by the river at the street address, on the satellite picture.',
'chaffee-county-poor-farm-salida':'The geocoded street address, on the building in the satellite picture.',
'hutchinson-homestead-poncha-springs':'The house among the ranch buildings on the satellite picture, at the street address.',
'poncha-springs-schoolhouse':'The old school\'s roof on the satellite picture, at the street address.',
'jackson-hotel-poncha-springs':'The street address and the marker\'s position, on the building\'s roof.',
'maysville-school-co':'The long building at the National Register form\'s position.',
'stone-bridge-browns-canyon':'The National Register point, on the bridge in the satellite picture.',
'morley-bridge-romley':'The National Register form\'s position, on the bridge in the satellite picture.',
'vicksburg-mining-camp-co':'The row of cabins seen on the satellite picture.',
'winfield-mining-camp-co':'The cabins at the road junction on the satellite picture.',
'granite-stage-stop-commercial-hotel':'The National Register form\'s position.',
'pine-hall-granite':'The National Register form\'s position, matched to a small roof on the satellite picture.',
'gas-creek-school-nathrop':'The National Register form\'s position, on the building.',
'turner-farm-buena-vista':'The street address, on the farmhouse roof.',
'grace-church-buena-vista-co':'The church roof at the corner of Main Street and Park Avenue.',
'st-rose-of-lima-buena-vista':'The long dark roof in the park, beside the marker\'s position.',
'jackson-county-courthouse-walden':'The geocoded street address, on the building in the satellite picture.',
'rico-city-hall':'The geocoded street address, on the building in the satellite picture.',
'eagle-county-courthouse-eagle':'The geocoded street address, on the building in the satellite picture.',
'elbert-county-courthouse-kiowa':'The geocoded street address, on the building in the satellite picture.',
'garfield-county-courthouse-glenwood-springs':'The geocoded street address, on the building in the satellite picture.',
'mesa-county-courthouse-grand-junction':'The geocoded street address, on the building in the satellite picture.',
'routt-county-courthouse-steamboat-springs':'The geocoded street address, on the building in the satellite picture.',
'san-juan-county-courthouse-silverton':'The geocoded street address, on the building in the satellite picture.',
'summit-county-courthouse-breckenridge':'The geocoded street address, on the building in the satellite picture.',
'teller-county-courthouse-cripple-creek':'The geocoded street address, on the building in the satellite picture.',
'old-clear-creek-county-courthouse':'The geocoded street address, on the building in the satellite picture.',
'julesburg-public-library':'The geocoded street address, on the building in the satellite picture.',
'salida-smelter-smokestack':'The satellite picture shows the stack and its long shadow; the National Register point lies about 75 m southeast.',
'manhattan-hotel-salida':'Moved from the National Register point, which is wrong by half a mile, to the free-standing building at the bridge.',
'cleora-cemetery':'The middle of the fenced ground given by the National Register form in metres; its longitude in degrees has a wrong digit. The satellite picture shows the turnout and paths.',
'buena-vista-depot-co':'The building as OpenStreetMap maps it at the street address, beside the caboose; trees hide it on the satellite picture.',
'midland-tunnels-buena-vista':'Where the road goes under the rock on the satellite picture, at the north end of the southern group.',
'mary-murphy-mine':'The dumps and tracks seen on the satellite picture, taken in snow.',
'hancock-ghost-town-co':'The open meadow by the trailhead; no single ruin can be made out on the satellite picture.',
'turret-co':'The middle of the old townsite.',
'grand-county-log-courthouse':'Among the small buildings on the west side of the museum; which one is the courthouse was not settled.',
'weld-county-log-courthouse':'The middle of the museum village; trees hide most of the buildings.',
'lincoln-county-courthouse-portico-hugo':'The east entrance of the present courthouse.',
}
