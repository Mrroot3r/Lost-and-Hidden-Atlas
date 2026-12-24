# December 24, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Five places added: the Primitive Baptist Church in Cades Cove, Tennessee; the Blackfoot railway depot (Idaho Potato
# Museum), Idaho; the J. & C. Wipf Mills at Iola, Wisconsin; the ruin of the Thompson-Wohlschlegel round barn near
# Harper, Kansas; and Miami and Erie Canal Lock 17 with the canal superintendent's office in Dayton, Ohio.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

NR = 'https://npgallery.nps.gov/AssetDetail/NRIS/'

BATCH={'key':'leads_qcfs','label':'Leads settled: a Cades Cove church, a potato museum depot, a Wisconsin mill, a round barn ruin and a canal lock','added':'2026-12-24 03:52'}

PLACES=[
N('primitive-baptist-church-cades-cove','Primitive Baptist Church, Cades Cove','Great Smoky Mountains National Park','tn','worship','standing',35.60201,-83.81368,'exact','public','drive','','1887',
  "The first church in Cades Cove was organized in 1827 as an arm of the Wears Cove church, met in members' homes, and put up a log meeting house in the fall of 1832, the National Park Service says. In 1839 thirteen members left over foreign missions to form the Missionary Baptist Church, and in 1841 those who stayed took the name Primitive Baptist Church. In 1887 they built the white frame church that stands now in place of the log house. The congregation stopped meeting during the Civil War, saying in its records that \"we was union people and the Rebels was too strong here in Cades Cove\", and it kept meeting here until the 1960s, long after the park was made.",
  look="A one-storey frame church with a gabled metal roof on a stone foundation, eight six-over-six windows and a single board door hung on hand-made strap hinges, the Register form of 1977 says. Inside is one room with floor, walls and ceiling all of unpainted boards of random width; the Park Service says the fingerprints of the men who built it can be seen on the ceiling. The cemetery behind it is the oldest in the cove and holds the grave of Russell Gregory, killed by Confederate soldiers from North Carolina.",
  hook='A church of 1887 whose builders left their fingerprints on the ceiling.',
  accn="In Great Smoky Mountains National Park, on Primitive Baptist Church Road off the Cades Cove Loop Road, an 11-mile one-way road that is open from sunrise to sunset and closed to cars on Wednesdays, usually from May through September (the park's Cades Cove page). A small parking area is at the church. The park's page on parking tags could not be opened when this was written; check it before you go.",
  links=[L('National Park Service: Primitive Baptist Church','https://www.nps.gov/places/primitive-baptist-church.htm'),L('National Park Service: Cades Cove','https://www.nps.gov/grsm/planyourvisit/cadescove.htm'),L('National Register record: Cades Cove Historic District',NR+'77000111'),W('Cades Cove')],
  th=[35.60219,-83.81356],thn='Church parking, Primitive Baptist Church Road',
  brick='no',hours='Cades Cove Loop Road: sunrise to sunset daily; closed to cars on Wednesdays, usually May to September'),

N('blackfoot-railway-depot-idaho-potato-museum','Blackfoot Railway Depot (Idaho Potato Museum)','Blackfoot','id','rail','standing',43.18956,-112.34364,'exact','open','walk','','1912–1913',
  "The Oregon Short Line put $27,000 into a new passenger depot for Blackfoot, begun in October 1912 and finished for use on August 15, 1913, the Register form says; the pink and grey stone came from near Rexburg, and the builder laid it as fast as it arrived. In 1913 the depot was thought the equal of any in Idaho, and in May of that year it sold 600 tickets, about one every six minutes. Union Pacific later gave the building to the city, which made it the Idaho Potato Museum after a trial opening in 1988 (Wikipedia); the museum opened a cafe in the old baggage room in 2016.",
  look="A long, low depot in the bungalow style, about 42 by 132 feet, of rusticated stone with lighter stone quoins, a lighter band under the wide eaves, stone finials on the gables and a stone block with the name Blackfoot set in the gable, the form says; the stone is backed with common brick. In 1974 inside and out were essentially original, down to the double oak doors of the vestibule. The museum's displays include what it calls the world's largest potato chip, 25 by 14 inches.",
  hook='A 1913 stone depot that now holds the world\'s largest potato chip.',
  accn="Owned by the City of Blackfoot and run as the Idaho Potato Museum, on Northwest Main Street beside the tracks. The museum's own site could not be opened when this was written, so its hours and admission were not checked.",
  links=[W('Idaho Potato Museum'),L('National Register record: Blackfoot Railway Depot',NR+'74000731'),L('Idaho Potato Museum','https://idahopotatomuseum.com/')],
  brick='no',hours='?'),

N('j-and-c-wipf-mills-iola','J. & C. Wipf Mills (Iola Mills)','Iola','wi','industry','standing',44.51003,-89.13094,'site','view','drive','','1860, enlarged about 1898',
  "Iola's first sawmill went up here at the foot of Iola Lake, on the south branch of the Little Wolf River, in 1854. Around 1860 the Swiss immigrant Henry Wipf and his sons Jacob and Conrad began the flour and saw mill that stands, and it was enlarged about 1898, when a stone engine house was built to drive the sawmill and the flour mill by belts and a shaft, the Register form of 1987 says. The old sawmill was taken down in 1930. When the form was written the mill still had its water power working: a flume from the mill pond to a turbine with wooden gears, belts, pulleys and shafts.",
  look="A two-storey clapboard mill on a stone foundation, T-shaped, with a big cross monitor on the roof and lightning rods, a long porch on the south side and a wooden flume on the east, at the corner of the two state highways (49 and 161). Beside it are the rubblestone engine house of 1898, a mill office of about 1900 with a false front, and the outline of the old sawmill in the ground. In 1987 the mill held its machinery from the 1870s to the 1900s, from makers in Philadelphia, Moline, Minneapolis and Silver Creek, New York, and served as a museum. Interior today not checked.",
  hook='A water-powered flour mill of 1860 with its wooden-geared turbine still in place.',
  accn="Privately owned. It stands at 280 North Main Street, Iola, where Highways 49 and 161 meet, and can be seen from the street. The form of 1987 says it was then a museum; whether it opens now was not checked: the Iola Historical Society's site lists its own museum at the old depot, not the mill.",
  links=[L('National Register record: J. & C. Wipf Mills',NR+'87002108'),W('National Register of Historic Places listings in Waupaca County, Wisconsin'),L('Iola Historical Society','https://www.iolahistoricalsociety.org/')],
  brick='no'),

N('thompson-wohlschlegel-round-barn-harper','Thompson-Wohlschlegel Round Barn','Harper','ks','barn','ruins',37.27585,-97.96831,'exact','view','drive','','1912–1913',
  "Z. C. Thompson and his son C. R. Thompson drew the plans for this round barn, began casting its concrete blocks in 1910, and built it in 1912 and 1913; fifteen carpenters under Bill Russell of Anthony did the woodwork in six months, and it cost $16,000, the Register form says. It was about 80 feet across under a three-tier domed roof 75 feet high, one of the largest and most elaborate round barns in Kansas. The Wohlschlegel family bought the farm in 1942. The barn was listed in 1985 and taken off the National Register in 2020 (Wikipedia).",
  look="The state's aerial photograph of 2024 shows the barn roofless: a ring of wall about 80 feet across, open inside, with its two round silos still standing on the east side. In 1985 the ground storey was of rough-faced concrete block, with stalls and bins round a central floor 29 feet across, a hay loft of timber above, and the round silos of concrete block with conical roofs. How much of the ring shows from the road was not checked.",
  hook='An 80-foot round barn of 1913, its dome gone, its concrete ring still there.',
  accn="On a private working farm about three miles east of Harper, half a mile south of US 160 on County Road 1485 (the form's directions). The ruin is behind the farm buildings about 110 metres west of the road. Look from the road only; do not go onto the farm.",
  links=[L('National Register record: Thompson-Wohlschlegel Round Barn',NR+'85000315'),W('Thompson-Wohlschlegel Round Barn')],
  brick='no',arch='Z. C. Thompson; C. R. Thompson',builder='Bill Russell',archw="Register form (85000315): plans drawn by Z. C. Thompson, the first owner, and his son C. R. Thompson; carpentry by a team under Bill Russell of Anthony"),

N('miami-erie-canal-lock-17-dayton','Miami and Erie Canal Lock 17 and Canal Superintendent\'s Office','Dayton','oh','canal','standing',39.72817,-84.20290,'site','open','walk','','about 1833; office 1895',
  "The Miami Canal opened between Dayton and Cincinnati in 1829 and was later carried on to Toledo as the Miami and Erie Canal, 248 miles long. This lock was built about 1833 six miles north of Dayton, in what is now Huber Heights, the historical marker beside it says, and was brought here from there. Next to it stands the canal office built in 1895 beside the canal, where Patterson Boulevard now runs in downtown Dayton: the toll collector and the superintendent of the canal's Southern Division worked there, and the superintendent saw to the upkeep of the canal and its rules.",
  look="The lock chamber, moved from its first place, and the small office building, both with markers, in Carillon Historical Park among the park's other moved buildings; the Feedwire Road Covered Bridge is a few dozen metres away. Interior of the office not checked.",
  hook='A canal lock of about 1833, carried six miles to a museum park.',
  accn="In Carillon Historical Park, 1000 Carillon Boulevard, run by Dayton History; the markers' own address is 2830 Great Miami River Recreational Trail. Dayton History's pages could not be read when this was written, so the park's hours and admission were not checked.",
  links=[L('HMdb: Miami and Erie Canal Lock No. 17','https://www.hmdb.org/m.asp?m=173744'),L('HMdb: Canal Superintendent\'s Office','https://www.hmdb.org/m.asp?m=173746'),L('Dayton History: Carillon Historical Park','https://www.daytonhistory.org/visit/dayton-history-sites/carillon-historical-park/')],
  brick='?',hours='?'),
]

PIN_NOTES={
 'primitive-baptist-church-cades-cove':'OpenStreetMap places the church here; the Register form gives 35 36 06 N, 83 48 49 W, within about 40 m. Checked on the aerial.',
 'blackfoot-railway-depot-idaho-potato-museum':'An address point on Northwest Main Street for the museum; the Register list gives 43.1894, -112.3431. Checked on the aerial.',
 'j-and-c-wipf-mills-iola':'The address point for 280 North Main Street, the address the Register record gives. Checked on the aerial.',
 'thompson-wohlschlegel-round-barn-harper':'Moved onto the roofless round barn seen on the 2024 Kansas aerial, about 27 m west of the Register list point.',
 'miami-erie-canal-lock-17-dayton':'The position the lock marker gives (39 43.69 N, 84 12.174 W); the office marker is about 25 m west. Checked on the aerial.',
}
