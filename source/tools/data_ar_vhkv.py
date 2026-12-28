# Clay County, Arkansas: Piggott, Rector, Corning, Knobel and the country between, December 2026
# Sources: National Register nominations, the state's "Walks through History" tour scripts for Piggott
# and Rector, the Encyclopedia of Arkansas, the Clay County Courier narratives on ARGenWeb,
# the Hemingway-Pfeiffer Museum, marker pages and Wikimedia Commons photographs.
from data_b import N
from data_ma import W

BATCH={'key':'ar_vhkv','label':'Arkansas: Clay County','added':'2026-12-28 01:55'}

def NR(asset,label):
    return [label+' (National Register nomination)','https://npgallery.nps.gov/GetAsset/'+asset]
EOA=['Encyclopedia of Arkansas: Piggott','https://encyclopediaofarkansas.net/entries/piggott-851/']
EOAR=['Encyclopedia of Arkansas: Rector','https://encyclopediaofarkansas.net/entries/rector-clay-county-852/']
EOAC=['Encyclopedia of Arkansas: Corning','https://encyclopediaofarkansas.net/entries/corning-850/']
TOURP=['Walks through History: Piggott (Arkansas Historic Preservation Program)','https://www.arkansasheritage.com/docs/default-source/ahpp-documents/sandwiching-tour-scripts/walks_piggott-tour-script-201976691f15-d639-4354-932d-ce42a1704405.pdf?sfvrsn=a069a279_5']
TOURR=['Walks through History: Rector (Arkansas Historic Preservation Program)','https://www.arkansasheritage.com/docs/default-source/ahpp-documents/sandwiching-tour-scripts/rector-chd-tour-script-20106edc2eb4-92f4-4702-8ec6-bf9c4b3f61cd.pdf?sfvrsn=6d5aee66_5']
NEWS=['Clay County Courier narratives, 1900-1931 (ARGenWeb)','https://argenweb.net/clay/couriernarratives1900-1931.htm']
NEWS2=['Clay County Courier narratives, 1932-1952 (ARGenWeb)','https://argenweb.net/clay/couriernarratives1932-1952.htm']
def COM(label,title):
    return [label+' (Wikimedia Commons photograph)','https://commons.wikimedia.org/wiki/File:'+title.replace(' ','_')]

PLACES=[
N('pfeiffer-house-piggott-ar','Pfeiffer House and Hemingway\'s barn studio','Piggott','ar','house','standing',36.38525,-90.20028,'exact','open','drive','','1910\u20131940',
  'J. D. Templeton built this two-story Colonial Revival house in 1910, and Paul and Mary Pfeiffer had it a few years later. Their daughter Pauline married Ernest Hemingway in 1927, and until 1940 the couple came here often. The family turned the upper floor of the barn behind the house into a writing studio, and Hemingway wrote much of A Farewell to Arms there in the winter of 1928. Arkansas State University runs the property today as the Hemingway-Pfeiffer Museum.',
  'The white weatherboard house with its wraparound porch and dormer, and the barn at the back with the studio upstairs.',
  'Where Hemingway wrote in a barn loft in an Arkansas cotton town.',
  'A museum of Arkansas State University at 1021 West Cherry Street. Its visit page lists tours Monday to Saturday on the hour from 9, the last at 3, and an admission fee ($20 when read in December 2026). Parking is in the lot west of the museum, below the barn studio. It closes when the Piggott schools are closed.',
  [['Hemingway-Pfeiffer Museum: visit','https://www.astate.edu/outreach/history-and-heritage/heritage-sites/hemingway/visit.html'],NR('80da6cd1-828f-45aa-b63a-e58050028de2','Pfeiffer House and Carriage House'),EOA],
  brick='no',hours='Mon\u2013Sat, tours 9 to 3',stars=4),

N('piggott-downtown-ar','Downtown Piggott','Piggott','ar','town','standing',36.38270,-90.19150,'area','public','walk','','1897\u20131940s',
  'Piggott grew up beside the railroad laid through here in 1882. It was first called Huston and took the name of an older post office a year later. The part around the courthouse square was platted in 1887, and the town became the seat of Clay County\'s eastern district in 1891. The oldest building left downtown is the two-story brick Clay County Bank of 1897 at 188 West Main. In 1932 the film of A Farewell to Arms had a premiere at the Franklin Theater on South Third Street, and in the 1950s Elia Kazan shot A Face in the Crowd around this square. The courthouse in the middle of the square dates from 1966 and replaced the brick one of 1899.',
  'The 1897 bank with its arched windows, the Royall Building of about 1910 at 285 West Main, the Bank of Piggott of 1925 at 193 West Main, the Carpenter Gothic First Presbyterian Church of 1898 at West Cherry and North Second, and the First United Methodist Church of 1928 on North Third.',
  'A courthouse square with an 1897 bank and a film-set past.',
  'Public streets and sidewalks with street parking. The buildings are in private or public use; look from outside unless a business is open.',
  [TOURP,NR('592b9337-f465-47da-aa57-9999f49a2980','Piggott Commercial Historic District'),EOA],
  brick='some',bcol='mixed',stars=3),

N('piggott-post-office-ar','Piggott Post Office and the Air Mail mural','Piggott','ar','post','standing',36.38337,-90.19276,'exact','open','drive','','1937\u20131941',
  'The post office was finished in 1937 in a simplified Colonial Revival style, under the Treasury\'s supervising architect Louis A. Simon. Inside is the New Deal mural "Air Mail" by Dan Rhodes, completed in 1941 after the first painter chosen, Lowell Houser, failed to deliver. It shows a DC-3 carrying the mail.',
  'The arched doorway with its fanlight, the buff brick front, the cornerstone, and the mural in the lobby.',
  'A small-town post office that kept its 1941 airmail mural.',
  'A working post office at 119 North Third Street. See the mural in the lobby during open hours and do not block the counter.',
  [TOURP,NR('cbc870eb-8146-4491-89f5-a7098b11a14a','Piggott Post Office'),EOA],
  brick='no',bcol='buff',arch='Louis A. Simon',archw='the cornerstone and the National Register nomination name him as supervising architect',
  stone='HENRY MORGENTHAU JR. SECRETARY OF THE TREASURY JAMES A. FARLEY POSTMASTER GENERAL LOUIS A. SIMON SUPERVISING ARCHITECT NEAL A. MELICK SUPERVISING ENGINEER 1937',
  stonew='quoted from the cornerstone in the National Register nomination',hours='?',stars=3),

N('piggott-depot-ar','Piggott Cotton Belt Depot','Piggott','ar','rail','standing',36.38173,-90.19048,'exact','open','drive','','1900\u20131915',
  'The wooden depot of the St. Louis Southwestern, the Cotton Belt, was most likely built between 1900 and 1915 and is a twin of the depot at Coy, Arkansas. It is in the Stick style, with wide eaves left open to show the rafters. Its freight end was once much longer, almost twice the size of the building that is left.',
  'The yellow clapboard gable with the PIGGOTT sign and the braces under the deep eaves.',
  'A yellow Cotton Belt depot, twin to one far down the line.',
  'At 100 West Main beside the tracks, in use as the Chamber of Commerce office. A sign on the door in a 2026 photograph gave weekday hours. Stay off the railroad tracks.',
  [TOURP,COM('The depot in 2026','Piggott, AR 018.jpg')],
  brick='no',hours='Mon\u2013Fri 9 to 12 and 12:30 to 3:30',stars=2),

N('rector-downtown-ar','Downtown Rector and Central Park','Rector','ar','town','standing',36.26412,-90.29277,'area','public','walk','','1892\u20131930s',
  'Rector was platted beside the new railroad in 1882, and people moved in from Scatterville, two miles to the northwest. The oldest building downtown is the one-story store of about 1892 at 117 East Front, with a cast iron and pressed metal front from a Mesker company. In 1913 the Rector Woman\'s Club turned a muddy triangle where wagons stood into a park, and in 1929 L. B. Sigsby built its brick bandstand. After a fire, the Bank of Rector put up a white glazed brick building at 409 Main in 1915, designed by E. M. Weems, and its neighbors copied the brick. The first paved streets in Clay County were laid here in October 1926.',
  'The brick bandstand in Central Park, the metal front at 117 East Front, the white glazed brick on Main, the columned bank of about 1927 at 400 Main, and the old mule barn on East Fourth.',
  'White glazed bank fronts, a 1929 bandstand and a mule dealer\'s barn.',
  'Public streets and park, with street parking. The buildings are private; look from outside unless a business is open.',
  [TOURR,NR('81a8ed1d-24c6-42aa-8099-222bcfd3ca5b','Rector Commercial Historic District'),EOAR],
  brick='some',bcol='mixed',stars=3),

N('rector-waterworks-ar','Rector Waterworks Building','Rector','ar','water','standing',36.26067,-90.29246,'exact','view','drive','','c. 1915',
  'When the March 1915 fire insurance map was drawn Rector still had no waterworks. This small brick pump house went up about that year as part of the town\'s new services. It is a rare thing for an industrial building: Classical Revival, with a pediment, arched windows and brick pilasters.',
  'The false gable with its pediment, the tall arched windows and the little columned porch.',
  'A pump house dressed up like a temple.',
  'At 703 South Main Street, between downtown and US 49. Look from the street.',
  [NR('83249e84-0888-4ab0-9435-a414dd8d2d53','Rector Waterworks Building')],
  brick='yes',bcol='red',stars=2),

N('rector-methodist-church-ar','First United Methodist Church of Rector','Rector','ar','worship','standing',36.26493,-90.29380,'exact','view','drive','','1915\u20131916',
  'The sanctuary was completed in 1916 (the Encyclopedia of Arkansas says built in 1915). It is one of the best examples of Classical Revival in Rector, with a symmetrical front, round-arched windows with keystones and an onion-shaped dome. The tour script of 2010 says it still had its original pews, woodwork and stained glass, and that members dug the basement out by hand with buckets some years after it opened.',
  'The white dome over the crossing, the scrolled gable above the big arched window, and the red brick front with its long stair.',
  'A red brick church with an onion dome in a small cotton town.',
  'At 115 West Third Street. A working church: see the outside from the street, and go in only for a service or by invitation.',
  [TOURR,['Encyclopedia of Arkansas: photograph of the church','https://encyclopediaofarkansas.net/media/first-united-methodist-11436/']],
  brick='yes',bcol='red',stars=3),

N('scatterville-cemetery-ar','Scatterville Cemetery','Rector','ar','burial','standing',36.281944,-90.313056,'site','public','drive','','1857\u20131931',
  'This burying ground is what is left of Scatterville, a scattering of homesteads and stores two miles northwest of Rector that emptied into the new railroad town in the 1880s. About fifty-two burials are recorded from 1857 to 1931, most of them in the 1870s, and about thirty have stones. Civil War skirmishes were fought at Scatterville. The Methodist youth of Rector took on its care in 1963. By its listing in 1995 vandals had damaged both family obelisks; one had been repaired.',
  'The iron name arch, the small marble slabs under big oaks and hickories, and the two family obelisks.',
  'The last trace of the town that moved to Rector.',
  'About two miles northwest of Rector on County Road 404, fenced on three sides. No owner or hours were found posted; visit by daylight, tread lightly and touch nothing.',
  [NR('11d2692e-ae23-4e94-8023-c3a279040acc','Scatterville Cemetery'),EOAR],
  brick='no',stars=2),

N('chalk-bluff-ar','Chalk Bluff river crossing and battlefield','St. Francis','ar','fort','traces',36.47862,-90.16348,'area','public','walk','','1840\u20131882',
  'Here the St. Francis River cuts against the north end of Crowley\'s Ridge under a bank of white clay. A ferry ran from about 1840 and a village grew around it, with a post office from 1850. Both sides fought for the crossing in the Civil War: a raid in May 1862, attacks in March 1863 that destroyed the ferry, and on May 1 and 2, 1863, a rear-guard fight while John Marmaduke\'s retreating Confederates crossed the flooded river on a floating log bridge. In 1882 the railroad crossed two miles to the south, the village moved to the new town of St. Francis, and the ferry was given up after about 1900.',
  'The bluff above the river, the old road cut and low earthworks said to be hard to make out, and the historical markers along the walking trail.',
  'A lost ferry village and Civil War crossing under a white bluff.',
  'Chalk Bluff Battlefield Park, off County Road 347 near St. Francis. A marker calls it one of the state\'s natural areas. The low ground by the river floods. Leave anything you find where it is.',
  [NR('a0b17c87-2950-41a8-842c-e123724e3c73','Chalk Bluff'),['HMdb: Chalk Bluff in the Civil War','https://www.hmdb.org/m.asp?m=4906']],
  brick='no',th=[36.47840,-90.16405],thn='Gravel parking area at the park trail',stars=2),

N('knobel-legion-hut-ar','Sink-Crumb American Legion Hut','Knobel','ar','lodge','standing',36.32037,-90.60084,'exact','view','walk','','1934',
  'Knobel\'s American Legion post got this square hut of cypress logs in 1934, built through the Civil Works Administration in the rustic style many Legion posts chose in those years. It stands on cedar posts under a tin roof. The windows were taken out after vandalism and the openings shuttered.',
  'The log walls, the red shutters and door, and the sign over the door naming the Sink-Crumb Post.',
  'A log clubhouse from the Depression, shutters closed.',
  'At Second and Cherry streets. Look from the street; the building is closed up.',
  [NR('17317c44-25f8-4404-874c-6ee5e20e06b6','Sink-Crumb Post 72 American Legion Hut'),COM('The hut in 2026','Knobel, AR 005.jpg')],
  brick='no',stars=3),

N('knobel-old-school-ar','Old Knobel school','Knobel','ar','school','standing',36.31797,-90.60126,'exact','view','walk','','',
  'The long one-story brick school outlived the Knobel district, which was later merged into Corning\'s. A 2026 photograph shows it standing, with a pile of masonry and an empty foundation beside it where part of the school grounds has been cleared. No source read gives the year it was built.',
  'The arched brick entrance, the bands of tall windows and the hip roof.',
  'A town school with nothing left to teach.',
  'Look from the street. Do not go onto the grounds or into the cleared area.',
  [COM('The school in 2026','Knobel, AR 004.jpg'),['Encyclopedia of Arkansas: Knobel','https://encyclopediaofarkansas.net/entries/knobel-clay-county-6143/']],
  brick='yes',bcol='red',stars=2),

N('knobel-frame-church-ar','Old frame church in Knobel','Knobel','ar','worship','standing',36.31871,-90.60137,'exact','view','walk','','',
  'A white wooden building that was once a church. In a 2026 photograph a hand-painted sign beside the door reads Knobel Community Center. No source read gives its congregation or its year.',
  'The little gabled porch over the double doors, the row of side windows and the rear wing.',
  'A plain white church with a gabled doorway.',
  'Look from the street.',
  [COM('The former church in 2026','Knobel, AR 003.jpg')],
  brick='no',stars=2),

N('knobel-commercial-block-ar','Knobel\'s brick commercial block','Knobel','ar','shop','standing',36.32013,-90.60160,'exact','view','drive','','',
  'Knobel was a railroad junction that once had a large spoke and handle factory, a railroad hotel and several stores. This two-story brick block is the big survivor on the highway, shown vacant in a 2026 photograph. No source read gives the year it was built or who built it.',
  'The corbelled brick along the roofline, the upstairs windows and the long storefront below.',
  'A two-story brick block standing empty in a town of about 150.',
  'On the highway through town. It is private and empty; look from the roadside and do not go in.',
  [COM('The block in 2026','Knobel, AR 002.jpg'),['Encyclopedia of Arkansas: Knobel','https://encyclopediaofarkansas.net/entries/knobel-clay-county-6143/']],
  brick='yes',bcol='red',stars=2),

N('corning-downtown-ar','Downtown Corning','Corning','ar','town','standing',36.40760,-90.58175,'area','public','walk','','1870s\u20131940s',
  'Corning began as a railroad town: the first train from St. Louis to Little Rock stopped with its mail on February 5, 1873. It was incorporated in 1877, was Clay County\'s first county seat, and has been the seat of the western district since 1881. The old business streets run beside the tracks.',
  'The brick fronts along Southwest Second Street, the Odd Fellows hall and the old Corning Bank and Trust at Vine Street, and the two-story tan brick block in the 500 block.',
  'A railroad county seat with its old brick fronts by the tracks.',
  'Public streets with street parking. The buildings are private; look from outside unless a business is open.',
  [EOAC,NEWS,COM('The 400 block of Southwest Second Street','400 block of SW 2nd Street in Corning, AR.jpg')],
  brick='some',bcol='mixed',stars=2),

N('corning-bank-trust-ar','Corning Bank and Trust building','Corning','ar','bank','standing',36.40713,-90.58225,'exact','view','walk','','1920',
  'Ground was broken in 1920 for this bank, built especially for the Corning Bank and Trust Company, which dated itself to 1895 and merged with the First National Bank in the late 1920s. The company suspended business and was reorganized in the Depression. The building now carries an Agape Mission awning.',
  'Two tall stone columns on the red brick front, the bank\'s name carved across the top and 1920 carved over the door.',
  'A columned brick bank with its name still cut in stone.',
  'On Southwest Second Street at Vine. Look from the sidewalk.',
  [NEWS,NEWS2,COM('The bank in 2026','Corning Bank & Trust Co in Corning, AR.jpg')],
  brick='yes',bcol='red',stone='CORNING BANK & TRUST CO. 1920',stonew='read from a 2026 photograph',stars=3),

N('corning-odd-fellows-hall-ar','Corning Odd Fellows hall','Corning','ar','lodge','standing',36.40719,-90.58163,'exact','view','walk','','1907',
  'In 1907 Corning\'s Odd Fellows lodge let the contract for a two-story brick hall, 48 by 100 feet, at Vine and Second streets to J. W. Abbott of Biggers for $10,600. It was later bought from the Corning Bank by a merchant family for a store. Its upper windows are now bricked up and metal siding covers the street level.',
  'The stepped front gable with the lodge stone near the top, and the long side of brick panels along Vine Street.',
  'A tall brick lodge hall from 1907.',
  'At 409 Southwest Second Street. Look from the street.',
  [NEWS,NEWS2,COM('The hall in 2026','IOOF building in Corning, AR 001.jpg')],
  brick='yes',bcol='red',builder='J. W. Abbott',archw='the Clay County Courier reported the contract in 1907',
  stone='1907 I.O.O.F.',stonew='read from a 2026 photograph; the date is weathered and faint',stars=2),

N('oliver-house-corning-ar','Oliver House','Corning','ar','house','standing',36.40962,-90.57915,'exact','view','walk','','c. 1880\u20131909',
  'This house grew from a small Victorian core begun about 1880 (the family held that it was the 1870s). Dr. J. M. Oliver bought it in 1887. In 1895 it was moved to turn its front to the railroad, and in 1901 and 1909 it was enlarged into a big classical house with a gambrel roof, a second floor and a porch of Tuscan columns. It is reckoned one of the oldest buildings in Corning.',
  'The long wrapping porch, the gambrel roof and the row of dormers facing the tracks.',
  'A rambling house that was turned around to watch the trains.',
  'A private house facing the railroad near Market and Second streets. Look from the street only.',
  [NR('8e566e45-6319-49ec-87b4-74f940a31f4a','Oliver House')],
  brick='no',stars=3),

N('sheeks-house-corning-ar','Sheeks House','Corning','ar','house','standing',36.40499,-90.58406,'exact','view','walk','','1872\u2013c. 1908',
  'E. Foster Brown, a young lawyer who went on to help write the state constitution of 1874, built a two-story frame house here in 1872. Edward V. Sheeks, one of Corning\'s early businessmen, bought it in the late 1870s. It was about doubled in size in the early 1900s, and the tall portico was added about 1908.',
  'The two-story portico with Ionic columns over a one-story porch, and the bracketed eaves.',
  'An 1872 house behind a giant two-story portico.',
  'A private house at 502 Market Street. Look from the street only.',
  [NR('aa33cfbe-05e4-4e5d-8cab-a24f345f6064','Sheeks House')],
  brick='no',stars=3),
]

PIN_NOTES={
 'pfeiffer-house-piggott-ar':'Placed at the street address, 1021 West Cherry Street.',
 'piggott-downtown-ar':'The pin is on the business blocks by the courthouse square.',
 'piggott-post-office-ar':'On the flat-roofed building where OpenStreetMap marks the post office.',
 'piggott-depot-ar':'On the depot beside the tracks, by the grain bins.',
 'rector-downtown-ar':'On Main Street near Central Park.',
 'rector-waterworks-ar':'On the small brick building just east of South Main Street.',
 'rector-methodist-church-ar':'On the church; its white dome shows from the air.',
 'scatterville-cemetery-ar':'The position recorded with the National Register photograph, in a stand of trees.',
 'chalk-bluff-ar':'At the Civil War marker on the park trail.',
 'knobel-legion-hut-ar':'On the small square tin-roofed building near Second and Cherry streets.',
 'knobel-old-school-ar':'On the long brick school building.',
 'knobel-frame-church-ar':'On the church, with its walk to the street.',
 'knobel-commercial-block-ar':'On the flat-roofed two-story block on the highway.',
 'corning-downtown-ar':'On Southwest Second Street between Vine and Main.',
 'corning-bank-trust-ar':'On the tall building at the corner of Southwest Second and Vine, matched to a 2026 photograph.',
 'corning-odd-fellows-hall-ar':'On the long two-story building at the corner of Southwest Second and Vine.',
 'oliver-house-corning-ar':'On the house facing the railroad, seen on a 2023 aerial picture.',
 'sheeks-house-corning-ar':'On the house at 502 Market Street, under large trees.',
}
