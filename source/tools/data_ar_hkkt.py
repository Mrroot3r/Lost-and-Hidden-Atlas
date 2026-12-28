# December 2026: Randolph County, Arkansas (Pocahontas, Ravenden Springs, Dalton, Maynard, Biggers and the country
# between them). The county was claimed by name. Sources read: the National Register nomination forms and records
# (NPGallery), the Encyclopedia of Arkansas, the Randolph County Tourism Association's pages, Wikipedia, Lawrence
# Dalton's 1946 county history as printed online by ARGenWeb, the Catholic Diocese of Little Rock's parish pages and the
# state preservation program's survey layer (names and positions only).
from data_b import N
BATCH={'key':'ar_hkkt','label':'Arkansas: Pocahontas and Randolph County','added':'2026-12-28 01:19'}

def NR(ref,label):
    return [label+' (National Register nomination)','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref]
def EOA(slug,label):
    return ['Encyclopedia of Arkansas: '+label,'https://encyclopediaofarkansas.net/entries/%s/'%slug]
TOUR=['Randolph County Tourism Association: Attractions','https://seerandolphcounty.com/attractions/']

PLACES=[
N('pocahontas-downtown-ar','Downtown Pocahontas','Pocahontas','ar','town','standing',36.26185,-90.97030,'site','public','walk','','c. 1875–1940s',
  'A river town\'s courthouse square. Pocahontas grew as a steamboat landing on the Black River, and the blocks round the 1875 courthouse hold shops, two hotels, a theatre and a post office, mostly of brick. The National Register district counts 43 contributing buildings. A fire in 1914 took the row on the south side of the square. Many of the buildings were designed by Henry Lesmeister, a German architect, and built of local brick.',
  'The old brick blocks on East and West Everett, North Marr, North Bettis and Broadway: the two-storey St. Charles Hotel at 104–106 North Bettis with its arched windows, the old neon hotel sign at 114–120 North Bettis, the Heritage Museum at 106 East Everett with art glass above its upper windows, and the theatre at 302 North Marr, now the Downtown Playhouse. The county\'s tourism office says a drug store has been at 115 East Broadway since 1852 (Futrell\'s, with a soda fountain) and a barber shop at 105 North Marr since the 1880s.',
  '',
  'Public streets; the shops, the barber shop and the drug store are private businesses with their own hours. Street parking round the square; parking was not checked on the ground.',
  [NR('09000315','Pocahontas Commercial Historic District'),EOA('pocahontas-commercial-historic-district-9205','Pocahontas Commercial Historic District'),TOUR],
  brick='yes',arch='Henry Lesmeister',archw='The National Register nomination names Henry Lesmeister as the district\'s architect; the Encyclopedia of Arkansas says many of the buildings were designed by him.',stars=3),

N('randolph-county-courthouse-1940-pocahontas','Randolph County Courthouse (1940)','Pocahontas','ar','gov','standing',36.26088,-90.97139,'exact','view','drive','','1940',
  'The working courthouse, put up in 1940 as a Works Progress Administration job to take over from the 1875 courthouse on the square behind it. It is Art Deco, in buff brick with a grey concrete front, by Eugene John Stern. A town history gives the cost as $68,764.',
  'Four square concrete pillars with carved leaf capitals, the name cut across the front, and a white glass Art Deco lamp held by four metal eagles under the porch roof. Plaques beside the door name the officials, the contractors and the architect. The nomination says it has marble stairs inside and was essentially unchanged; interior hours not checked.',
  '',
  'County courthouse at Broadway and North Marr. It can be seen from the street; public hours inside were not checked. Street and lot parking; not checked on the ground.',
  [NR('96000910','Randolph County Courthouse'),['Wikipedia: Randolph County Courthouse','https://en.wikipedia.org/wiki/Randolph_County_Courthouse_(Arkansas)'],EOA('pocahontas-978','Pocahontas')],
  brick='no',bcol='buff',apart='old-randolph-county-courthouse-pocahontas: the 1940 courthouse and the 1875 courthouse on the square behind it are two buildings',arch='Eugene John Stern',archw='The National Register nomination and record name Stern as the architect.',stars=2),

N('pocahontas-old-post-office','Old Pocahontas Post Office','Pocahontas','ar','post','standing',36.261944,-90.971111,'exact','view','walk','','1936–1937',
  'A one-storey Art Deco post office built in 1936 and 1937 under the Works Progress Administration. T. Jarvis and Company of St. Louis had the $51,683.62 contract, and F. L. Rice, a Treasury Department construction engineer, directed the job. The post office has since moved, and the nomination found a newspaper office here.',
  'The front at 109 Van Bibber Street: red brick uprights between windows set in plain concrete pilasters, a concrete band under the flat roof, and a broad flight of steps with a metal lamp on each side. Interior not checked.',
  '',
  'Privately owned. See it from Van Bibber Street; street parking, not checked on the ground.',
  [NR('02000488','Pocahontas Post Office'),['Wikimedia Commons: photograph of the cornerstone','https://commons.wikimedia.org/wiki/File:The_corner_stone_of_the_Old_Pocahontas_Post_Office.JPG']],
  brick='yes',bcol='red',stone='HENRY MORGENTHAU JR SECRETARY OF THE TREASURY JAMES A FARLEY POSTMASTER GENERAL LOUIS A SIMON SUPERVISING ARCHITECT NEAL A MELICK SUPERVISING ENGINEER 1936',stonew='A 2015 photograph of the cornerstone on Wikimedia Commons.',builder='T. Jarvis and Company',archw='The National Register nomination: F. L. Rice, Treasury Department construction engineer; T. Jarvis Co., St. Louis, builder.',stars=2),

N('pocahontas-frisco-depot','Pocahontas Frisco Depot','Pocahontas','ar','rail','standing',36.26116,-90.96803,'exact','open','drive','','1917',
  'The railroad depot near the river. The county\'s tourism office says it was built in 1917 (the district nomination says about 1920), that the Frisco took up its tracks and left Pocahontas in the 1980s, and that the city now owns the building and uses it as a tourist information office.',
  'A one-storey frame depot with a hipped roof, diagonal board siding and four-over-four windows. A caboose of the 1920s stands on a short piece of track beside it.',
  '',
  'City of Pocahontas, at 200 McDonald Street. Used as the visitor information office; its hours were not found. Parking was not checked on the ground.',
  [NR('09000315','Pocahontas Commercial Historic District'),TOUR],
  brick='no',hours='?',stars=2),

N('st-marys-ame-church-pocahontas','St. Mary\'s AME Church (Eddie Mae Herron Center)','Pocahontas','ar','worship','standing',36.260353,-90.981334,'exact','open','drive','','1918',
  'A small white frame building that served Black residents of Pocahontas as both church and school. The congregation moved it here from the north of town in 1918 or 1919 (the nomination says it was built in 1918; the Encyclopedia of Arkansas traces the church building to 1865). It was the town\'s school for Black children, grades one to eight, until the schools were integrated in 1965. It is now the Eddie Mae Herron Center and Museum, named for the teacher.',
  'Two matching front doors, six-over-six windows, and inside the original tongue-and-groove floor and walls in the old schoolroom. A kitchen, bathrooms and a rear room were added later. A carved stone beside the building is lettered for St. Mary\'s A.M.E. Church, "rebuilt 1919", with the names of the pastor and trustees.',
  '',
  'Run by the Eddie Mae Herron Center, 1708 Archer Street, 870-892-4433. Ask them for opening times; none were found. Street parking; not checked on the ground.',
  [NR('02000830','St. Mary\'s AME Church, Pocahontas Colored School'),EOA('eddie-mae-herron-center-museum-9206','Eddie Mae Herron Center & Museum'),['Randolph County Tourism Association: Eddie Mae Herron Center','https://seerandolphcounty.com/attractions/eddie-mae-herron-center/']],
  brick='no',hours='?',stars=2),

N('cedar-grove-school-brockett','Cedar Grove School No. 81','Brockett','ar','school','standing',36.33262,-90.951818,'exact','view','drive','','1938',
  'A one-room frame schoolhouse built in 1938, after a tornado destroyed the school that stood here that March. It taught until 1949, then served the Brockett Home Demonstration Club as a community house until 1988.',
  'The porch over double doors with six panes of glass above them, the row of tall windows across the back, and beside the front a little well house that carries the school bell in a cupola. A two-seat privy stands at the corner of the lot. The 2003 nomination says the inside, stage and blackboards included, was almost unaltered; present condition not checked.',
  '',
  'Privately held for the community. It stands beside Arkansas Highway 115 about five miles north of Pocahontas, and the nomination says plants screen it from the road. Look from the public way; there is no marked parking.',
  [NR('03001452','Cedar Grove School No. 81'),['Wikipedia: Cedar Grove School No. 81','https://en.wikipedia.org/wiki/Cedar_Grove_School_No._81']],
  brick='no',stars=2),

N('old-union-school-birdell','Old Union School','Birdell','ar','school','standing',36.252415,-91.102346,'exact','view','drive','','1913',
  'A one-room school built in 1913 by William C. Campbell, Jim and Frank Pettyjohn and others, after the log school on the spot burned in 1910. Classes ended in 1941. It was restored in 1991 and is used as a community building, with a cemetery round three sides of it.',
  'A plain frame room on a stone foundation under a tin roof, with four-over-four windows, some still behind their old chain screens, and a brick chimney. The clapboards are under vinyl siding. Inside, when listed, were beaded board walls, the stage, the old blackboard and the original box stove.',
  '',
  'Privately owned community building at 504 Old Union Road. View it from the road; ask before going in. Parking was not checked.',
  [NR('93001203','Old Union School'),['Wikipedia: Old Union School (Birdell, Arkansas)','https://en.wikipedia.org/wiki/Old_Union_School_(Birdell,_Arkansas)']],
  brick='no',builder='William C. Campbell; Jim Pettyjohn; Frank Pettyjohn',archw='The National Register nomination names them as the builders in 1913.',stars=2),

N('ravenden-springs-school','Ravenden Springs School','Ravenden Springs','ar','school','standing',36.31471,-91.224323,'exact','open','drive','','1941',
  'A stone schoolhouse of 1941 in a town that began in 1880 as a health resort, after a Methodist minister named William Bailey dreamed of a healing spring. It replaced a frame school that burned in 1939 and was used until 1974. The town acquired it in 1990. The county\'s tourism office says it houses the Ravenden Springs Community Museum.',
  'Native stone walls, hipped porch roofs and nine-over-nine wooden windows in the Craftsman manner. At a corner of the building stands the town\'s small old jail, concrete with a slab roof, moved here from the edge of the canyon.',
  '',
  'The town owns it. To see the museum, ask at the Ravenden Springs post office (county tourism office); no set hours were found. Parking was not checked on the ground.',
  [NR('03001379','Ravenden Springs School'),TOUR],
  brick='some',bcol='red',hours='?',stars=3),

N('yadkin-church','Yadkin Church','Ravenden Springs','ar','worship','standing',36.379198,-91.246022,'exact','view','drive','','c. 1894',
  'A one-room church and school of about 1894 up Janes Creek, built by William Bynum Mariott, in what was then the township of Yadkin with its stores, mills and cotton gin. The 2019 nomination says worship has been held in it at least once a year ever since, at the time of the cemetery workings.',
  'Weathered wooden clapboards with most of the paint gone, tall four-over-four windows with little pointed hoods, double doors, and a floor on hand-hewn beams resting on stone piers. The nomination says the original pulpit and pews are inside.',
  '',
  'Privately owned church on the west side of Upper Janes Creek Road, about a mile north of Lower Janes Creek Road. View it from the road; ask before going in. The road is rural; no parking was checked.',
  [NR('100004003','Yadkin Church')],
  brick='no',builder='William Bynum Mariott',archw='The National Register nomination names him as architect and builder.',stars=3),

N('old-us-67-biggers-to-datto','Old US 67 concrete highway, Biggers to Datto','Biggers','ar','landmark','standing',36.35590,-90.76548,'site','public','drive','','1928–1930',
  'About eleven miles of the first paved US 67, laid in 1928 to 1930 and left to the small towns when a straighter road was built in 1958. The original concrete is still there, 18 feet wide, through Biggers and Reyno and on past Datto in Clay County. The Philpot Construction Company of Pine Bluff had the paving job.',
  'A narrow two-lane concrete road in slabs 9 feet by 50, with tan stone showing in the mix and asphalt patches here and there.',
  '',
  'Public road, still driven: it starts at the Biggers-Reyno Road off US 67 southwest of Biggers and runs as First Street and then Clay County Road 111. There are no paved shoulders; pull off only where it is safe.',
  [NR('04001046','Old U.S. 67, Biggers to Datto')],
  brick='no',builder='Philpot Construction Company',archw='The National Register nomination says the State Highway Commission hired Philpot Construction Company of Pine Bluff.',stars=2),

N('maynard-pioneer-museum-cabins','Maynard Pioneer Museum log cabins','Maynard','ar','house','standing',36.41649,-90.90692,'site','open','drive','','1800s',
  'A town park built round a 19th-century log cabin that was about to be pulled down in 1979. Residents took it apart, numbered the logs and put it up again here. A second cabin, moved in 1999, shows frontier church and school in one room.',
  'The two moved log cabins, the first furnished as a farm home of the 1800s, with a museum annex of 1982, farm equipment and gardens round them.',
  '',
  'Maynard Pioneer Park, 328 West Spring Street, 870-647-2701. Opening times were not found; the park holds its Pioneer Days each September. Parking was not checked.',
  [EOA('maynard-pioneer-museum-and-park-4093','Maynard Pioneer Museum and Park'),['Randolph County Tourism Association: Maynard Pioneer Museum and Park','https://www.seerandolphcounty.com/attractions/historic-attractions/maynard-pioneer-museum-and-park/']],
  brick='no',hours='?',stars=2),

N('st-pauls-catholic-church-pocahontas','St. Paul\'s Catholic Church','Pocahontas','ar','worship','standing',36.26179,-90.97486,'exact','open','drive','','',
  'The church of the county\'s German Catholic settlers, on the hill west of downtown. A mission began here in 1868, and Catholic families from central Europe arrived in numbers from 1880. Lawrence Dalton\'s county history of 1946 speaks of "a nice stone building"; no source read gives the year it was built.',
  'A big church of rough-faced pale stone on a grassy rise, with round-arched windows, a small round window high in the gable and a square tower block at each front corner (a photograph on the diocese\'s page). The state\'s survey also lists a rectory and a grotto beside it. Interior not checked.',
  '',
  'Active parish, 1002 Convent Street. The diocese lists Mass on Saturday at 6 p.m. and Sunday at 10:30 a.m. and on weekdays. Parking was not checked.',
  [['Catholic Diocese of Little Rock: St. Paul the Apostle Church','https://www.dolr.org/parishes/st-paul-apostle-church-pocahontas'],['Lawrence Dalton, History of Randolph County (1946), at ARGenWeb','http://argenweb.net/randolph/books/daltongeneralhistory.htm']],
  brick='no',bcol='none',hours='Mass Sat 6 p.m., Sun 10:30 a.m.; weekdays too',stars=3),

N('st-john-the-baptist-church-engelberg','St. John the Baptist Church, Engelberg','Engelberg','ar','worship','standing',36.33811,-90.90974,'exact','open','drive','','',
  'The parish church of Engelberg, a German Catholic settlement north-east of Pocahontas founded in the time of the missionary priest Eugene Weibel. A county history of 1946 says the church was established about the 1880s; the year of the present building was not found.',
  'A red brick church with two towers under tall pointed spires, rows of round-arched windows and a great arched window over the porch (a photograph on the diocese\'s page). Interior not checked.',
  '',
  'Active parish, 4650 Engelberg Road, 870-378-5052. The diocese lists Mass on Sunday at 8 a.m. and Thursday at noon. Parking was not checked.',
  [['Catholic Diocese of Little Rock: St. John the Baptist Church','https://www.dolr.org/parishes/st-john-baptist-church-engelberg'],['Lawrence Dalton, History of Randolph County (1946), at ARGenWeb','http://argenweb.net/randolph/books/daltongeneralhistory.htm'],EOA('eugene-john-weibel-3501','Eugene John Weibel')],
  brick='yes',bcol='red',hours='Mass Sun 8 a.m., Thu noon',stars=3),
]

PIN_NOTES={
 'pocahontas-downtown-ar':'At the corner of North Marr and Everett, on the north side of the courthouse square.',
 'randolph-county-courthouse-1940-pocahontas':'On the courthouse roof, seen on the aerial south-west of the 1875 courthouse.',
 'pocahontas-old-post-office':'National Register list position, on the building on the aerial.',
 'pocahontas-frisco-depot':'State survey position, on the depot roof on the aerial.',
 'st-marys-ame-church-pocahontas':'State survey position, on the building on the aerial.',
 'cedar-grove-school-brockett':'State survey position, on a small roof among trees.',
 'old-union-school-birdell':'State survey position, on the schoolhouse roof.',
 'ravenden-springs-school':'State survey position, on the school roof.',
 'yadkin-church':'State survey position, on the church roof beside the road.',
 'old-us-67-biggers-to-datto':'On the old road as the state survey places it; the highway runs for miles either way.',
 'maynard-pioneer-museum-cabins':'On a roof inside the park\'s loop drive; which building is which cabin was not checked.',
 'st-pauls-catholic-church-pocahontas':'State survey position, on the church roof.',
 'st-john-the-baptist-church-engelberg':'Moved 35 m west of the state survey position, onto the church roof seen on the aerial.',
}
