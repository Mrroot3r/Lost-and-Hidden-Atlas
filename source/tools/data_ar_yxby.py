#!/usr/bin/env python3
# Prairie County, Arkansas (Des Arc, DeValls Bluff, Hazen, Slovak), batch ar_yxby, December 28, 2026.
# Sources: National Register forms, the Arkansas Historic Preservation Program's Sandwiching in History script for the Kocourek
# store, the Encyclopedia of Arkansas, Preserve Arkansas, the state's historic bridges web map, local history pages and
# Wikimedia Commons photographs. Pins were looked at on 2025 aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
def EOA(slug,t): return L('Encyclopedia of Arkansas: '+t,'https://encyclopediaofarkansas.net/entries/'+slug+'/')

BATCH={'key':'ar_yxby','label':'Arkansas: Prairie County','added':'2026-12-28 01:52'}

PLACES=[
N('american-legion-hut-des-arc','American Legion Hut','Des Arc','ar','civic','standing',34.97605,-91.49456,'exact','view','walk','','1934',
'A log hall put up in 1934 with help from the Works Progress Administration, in the rustic style of that program. The American Legion '
'met here until 1983, and after that the building was used by the Veterans of Foreign Wars auxiliary and as a community building.',
look='Round logs saddle-notched at the corners, set on brick piers, with a massive brick chimney up the front.',
accn='206 Erwin Street, in town. Look from the street.',
links=[FORM('3e4dd8ee-f6e2-48fb-9dce-ad1ac24b2623','American Legion Hut')],
brick='some',builder='Works Progress Administration',archw='The National Register form',stars='3'),

N('bethel-house-des-arc','H. B. Bethel House','Des Arc','ar','house','standing',34.97565,-91.49439,'exact','view','walk','','1918',
'A small Craftsman house of 1918 designed by the Little Rock architect Charles L. Thompson for H. B. Bethel.',
look='One broad, low front gable with false half-timbering, and a porch on square columns that stand on rough stone bases.',
accn='At Erwin and 2nd streets. A private house: look from the street.',
links=[FORM('d7945676-31a8-4114-b89b-deb92299e3ab','Bethel House')],
brick='no',arch='Charles L. Thompson',archw='The National Register form, part of its Charles L. Thompson collection',stars='2'),

N('bedford-brown-bethell-house','Bedford Brown Bethell House','Des Arc','ar','mansion','standing',34.97520,-91.49438,'exact','view','walk','','1912–1913',
'A tall Colonial Revival frame house built in 1912 and 1913, standing about 40 feet from the ground to the peak. Its veranda covers '
'more than a thousand square feet and is carried on ten Doric columns. The builder is remembered as a Captain Keaty. R. P. Morrison, '
'who designed the county courthouse two blocks away, is said to have been the architect, but the National Register form says that has '
'not been shown.',
look='A square two and a half story house under a high hipped roof with a dormer on each side, a Palladian window over the front door '
'and the columned veranda.',
accn='At 2nd and Curran streets. A private house: look from the street.',
links=[FORM('d340e76a-f7e2-491e-ba60-942af8d11090','Bedford Brown Bethell House')],
brick='no',builder='Captain Keaty',archw='The National Register form',conf='mixed',stars='3'),

N('first-presbyterian-church-des-arc','First Presbyterian Church','Des Arc','ar','worship','standing',34.97725,-91.49812,'exact','view','walk','','1912',
'The third church on this site. The brick church of 1883 burned in 1908, and this sanctuary was finished in 1912 at a cost of about '
'$5,000, with rooms added at the back later. It was dedicated on Christmas Eve 1922. The design is thought to be by the contractor, '
'J. D. Keedy, and the stained glass was made in Italy.',
look='Red brick with a portico of Doric columns, a copper-roofed belfry and flared stone heads over the windows.',
accn='Main Street at 5th Street. Look from the street; no page read gives service times.',
links=[FORM('080c554a-71f1-4668-bb77-cde978d368e7','First Presbyterian Church')],
brick='yes',bcol='red',builder='J. D. Keedy',archw='The National Register form, which names him as the contractor',stars='2'),

N('frith-plunkett-house','Frith-Plunkett House','Des Arc','ar','house','standing',34.97667,-91.50151,'exact','view','walk','','c. 1858',
'Called the oldest house in Des Arc. John Frith built it and William A. Plunkett was its second owner. Many buildings in the town were '
'burned or moved away during the Civil War; this one was used as a hospital and survived. The National Register form dates it to '
'about 1858, while a sign in the yard in a 2023 photograph said about 1847. An owner bought it in 2002 to save it from demolition. '
'Preserve Arkansas listed it among the state\'s most endangered places in 2013, when the city council was again weighing whether to '
'have it pulled down. A photograph published in August 2023 shows it standing, weathered and boarded up.',
look='A two-story weatherboard house with a two-story columned porch and pediment in the middle, one chimney left of an original two, '
'and very tall old cedars in front that all but hide it.',
accn='801 Main Street, at 8th Street. Private property and boarded up: look from the sidewalk.',
links=[FORM('be5101b8-ae11-46b1-8d6d-09ec8971c939','Frith-Plunkett House'),L('Preserve Arkansas: Frith-Plunkett House','https://preservearkansas.org/frith-plunkett-house'),
L('Preserve Arkansas, the 2013 most endangered list (PDF)','https://preservearkansas.org/wp-content/uploads/2015/04/2013-MEP-Press-Packet-1.pdf'),
L('Encyclopedia of Arkansas: the house in 2023','https://encyclopediaofarkansas.net/media/frith-plunkett-house-20057/')],
brick='some',conf='mixed',stars='4'),

N('oak-grove-cemetery-des-arc','Oak Grove Cemetery','Des Arc','ar','burial','standing',34.98049,-91.50052,'site','public','walk','','1850s–1970',
'The oldest public cemetery in Des Arc, with burials from the 1850s until 1970. The National Register form counts 182 known graves, '
'at least twenty of them of Confederate soldiers.',
look='A wrought iron arched gate lettered "Oak Grove", old cedars and oaks, and a few family plots still fenced in iron.',
accn='The National Register form calls it the town\'s oldest public cemetery. Off North 7th Street, beside the school football fields, near the highway bypass.',
links=[FORM('3dce5066-fd37-425f-91ad-6cbb53117b08','Oak Grove Cemetery')],
brick='?',stars='2'),

N('des-arc-downtown','Des Arc Main Street','Des Arc','ar','town','standing',34.97690,-91.49445,'area','public','walk','','1800s–1920s',
'Des Arc was laid out about 1850 and grew as a steamboat town on the White River. It was partly destroyed in the Civil War, became '
'a county seat in 1875, and was hit by a tornado in December 2002. Its old storefronts still line Main Street across from the '
'courthouse.',
look='Two-story brick fronts, one of them faced in rough-cast concrete block, a long row under a tablet with a 1920s date, and the '
'1914 courthouse with its clock tower across the street.',
accn='Main Street by the Prairie County Courthouse. Public sidewalks; the buildings are private.',
links=[EOA('des-arc-964','Des Arc'),L('Wikimedia Commons: photographs of Des Arc','https://commons.wikimedia.org/wiki/Category:Des_Arc,_Arkansas')],
brick='some',bcol='mixed',stars='2'),

N('castleberry-hotel','Castleberry Hotel','DeValls Bluff','ar','hotel','standing',34.78567,-91.45842,'exact','view','walk','','1925',
'A brick Craftsman hotel built in 1925 on what was then the main road from Little Rock to Memphis, with a lobby and restaurant '
'downstairs and rooms upstairs around a U-shaped plan. It was known as the Rogers Hotel by 1950. It probably closed after Interstate '
'40 took the traffic away in the 1960s, and it stood vacant when the National Register form was written in 2007.',
look='Two stories of dark red brick under a low hipped roof with exposed rafter ends, and a porch over the sidewalk on square brick '
'columns. It was boarded up in photographs from 2013.',
accn='61 Main Street (U.S. 70). Private: look from the sidewalk.',
links=[FORM('5f909a4a-53ea-4941-bf18-e41f4bdc2bfa','Castleberry Hotel')],
brick='yes',bcol='red',stars='3'),

N('devalls-bluff-storefront-ruins','DeValls Bluff Storefront Ruins','DeValls Bluff','ar','shop','ruins',34.78502,-91.45872,'exact','view','walk','','',
'What is left of a row of brick stores on the old highway through town. In a 2013 photograph the fronts stood boarded up, some with '
'awnings and old painted signs. Air photographs show roofs on them in August 2023 and gone in July 2025, with the bare floors open to '
'the sky. The shadows in that picture show the front and back walls still standing then. No source read gives the year they were built.',
look='Roofless red brick fronts along the sidewalk, and a back wall grown over with vines.',
accn='On Main Street (U.S. 70), just south of the side street below the Castleberry Hotel. Private property and roofless: look from '
'the sidewalk or across the road, and do not go in.',
links=[L('Wikimedia Commons: downtown DeValls Bluff in 2013','https://commons.wikimedia.org/wiki/File:Downtown_DeValls_Bluff,_AR.jpg'),EOA('devalls-bluff-965','DeValls Bluff')],
brick='yes',bcol='red',conf='mixed',stars='3'),

N('devalls-bluff-water-tower','DeValls Bluff Water Tower','DeValls Bluff','ar','water','standing',34.78294,-91.46329,'exact','view','walk','','1936',
'A steel water tower put up in 1936 with Public Works Administration money by the Pittsburgh Des Moines Steel Company. It is the '
'one historic piece of the town waterworks.',
look='A tank with a pointed cap on tall steel legs, lettered with the town\'s name.',
accn='Hazel and Rumbaugh streets. The plant is fenced: look from the street.',
links=[FORM('7c34ba1e-2f61-4599-8587-9e00dcbbbd4b','DeValls Bluff Waterworks')],
brick='no',builder='Pittsburgh Des Moines Steel Company',archw='The National Register form',stars='2'),

N('st-elizabeth-catholic-church-devalls-bluff','St. Elizabeth\'s Catholic Church','DeValls Bluff','ar','worship','standing',34.78173,-91.45938,'exact','view','walk','','1912',
'A plain Carpenter Gothic frame church of 1912. The first Catholic church here, built in 1904, was wrecked by a storm, and '
'non-Catholic neighbors helped to build this one. It served the parish until 1986.',
look='A small white clapboard church with a steep gable, a little round six-light window over the door and boarded windows, the paint '
'peeling in 2013.',
accn='Corner of Sycamore and Mason streets. Look from the street.',
links=[FORM('20270f28-66a2-4f4f-b2dd-773a0709c05e','St. Elizabeth\'s Catholic Church')],
brick='no',stars='3'),

N('rock-island-lift-bridge-devalls-bluff','Rock Island Railroad Lift Bridge','DeValls Bluff','ar','rail','standing',34.79473,-91.44505,'exact','view','drive','','1927',
'The Chicago, Rock Island and Pacific Railroad carried its trains over the White River here on a steel truss with a span that lifted '
'to let boats through. The state\'s historic bridges map gives 1927 and the American Bridge Company. One local history says it '
'replaced a bridge of 1871 that was damaged in 1923, was dedicated on January 15, 1927, ran 2,671 feet with its approaches, and '
'was abandoned in 1982 with the lift span locked in the raised position. A newspaper photo column calls it the Cotton Belt bridge '
'and says a local businessman bought it from that railroad for one dollar.',
look='A rusty through truss with towers, the middle span still hoisted high over the river and a small operator\'s house up on top.',
accn='Over the White River just upstream of the U.S. 70 highway bridge, which gives the view as you drive across. It is not a '
'walkway: do not go onto it.',
links=[L('Industrial Scenery: the 1927 Rock Island bridge','https://industrialscenery.blogspot.com/2024/07/1927-abandonedrock-island-bridge-over.html'),
L('Arkansas historic bridges web map','https://www.arcgis.com/home/item.html?id=e9040629adab4162bd21b7dde5a5702d'),
L('Corndancer photo column on the bridge','https://corndancer.com/joephoto/photo260279/photo273.html')],
brick='no',builder='American Bridge Company',archw='The state historic bridges web map',conf='mixed',stars='4'),

N('kocourek-and-son-hardware','Kocourek and Son Hardware','Hazen','ar','shop','standing',34.78107,-91.58045,'exact','view','walk','','1906–1907',
'John Kocourek came from Bohemia, sold prairie land to Czech and other settlers, and opened a hardware store beside the land office. '
'In 1906 the little wooden store was rolled to the back of the lot, and this brick one was finished in front of it in 1907. The '
'business lasted until about 2000 (a marker says it closed in 2002). Antiques were sold here from 2006, and the city of Hazen bought '
'the building in 2019 or 2020 and has had state grants to repair the brickwork and windows.',
look='A two-story red brick front with the painted "Kocourek and Son" sign across it and a metal awning over the sidewalk.',
accn='110 East Front Street. Look from the sidewalk; no page read gives opening hours.',
links=[L('Arkansas Historic Preservation Program tour of the store, 2025 (PDF)','https://www.arkansasheritage.com/docs/default-source/ahpp-documents/sandwiching-tour-scripts/sandwiching-in-history---kocourek-and-son-hardware-store-hazen-april-2025---script.pdf?sfvrsn=1c95708c_2'),
FORM('40bd2f13-0d97-4dbb-972f-9d9d96435613','Kocourek and Son Hardware'),L('Historical Marker Database: Kocourek and Son','https://www.hmdb.org/m.asp?m=294941')],
brick='yes',bcol='red',stars='3'),

N('rock-island-depot-hazen','Rock Island Depot','Hazen','ar','rail','standing',34.78074,-91.57934,'exact','view','walk','','1915',
'The railroad station of 1915, in a mix of Craftsman and Tudor Revival, served both the Rock Island and the Cotton Belt. Passenger '
'trains stopped coming in 1967, the depot closed in 1976, and it was later restored.',
look='Red brick below and white stucco above, under a steep green tile roof with a front gable and wide eaves on brackets.',
accn='On U.S. 70 in the middle of Hazen. Look from outside.',
links=[FORM('d90a47fa-28d3-418f-a726-8f0336ccca72','Rock Island Depot'),L('Historical Marker Database: Rock Island Depot','https://www.hmdb.org/m.asp?m=294944')],
brick='some',bcol='red',stars='3'),

N('russian-orthodox-cemetery-slovak','Russian Orthodox Cemetery at Slovak','Slovak','ar','burial','standing',34.64148,-91.58771,'exact','view','drive','','c. 1902',
'What is left of the Russian Orthodox community at Slovak. A priest, John Kochurov, visited in 1899, and the settlers began a church '
'soon after 1900. Lightning damaged it beyond repair about 1940. A new church held its first service in 1942 and its last with a '
'priest in 1948, and was given to an Episcopal church in Stuttgart in 1959. Only the cemetery remains in Slovak. A local history page '
'says it was begun about 1902 on land given by Mike Drotar.',
look='A small fenced burial ground alone in the rice fields, with a white arch lettered "Russian Orthodox" and a three-bar cross on top.',
accn='About half a mile south of Slovak on a gravel road, with fields all round. Look from the road; no page read says who owns the ground or whether visitors may walk in. Stay off the crops.',
links=[EOA('eastern-orthodoxy-20259','Eastern Orthodoxy'),L('Prairie County ARGenWeb: St. Mary\'s Cemetery','https://www.argenweb.net/prairie/Cemetery/stmarys.htm')],
brick='some',stars='3'),

N('czech-national-cemetery-hazen','Czech National Cemetery','Hazen','ar','burial','standing',34.74443,-91.56083,'exact','view','drive','','1894',
'The burying ground of the Czech settlers around Hazen. It began in 1894 when a farmer, John Hondl, was killed by lightning and was '
'buried on the family farm. A cemetery association formed that November, and John Kocourek deeded it the land in December 1895. It is '
'still in use.',
look='Old cedars among the headstones, some planted when the ground was laid out, and a metal arch lettered "Czech National Cemetery" '
'between brick walls and columns of the early 1960s.',
accn='About three miles south of Hazen. A cemetery in use, deeded to the Czech National Cemetery Association; look from the road, and no page read gives visiting hours.',
links=[EOA('czech-national-cemetery-18542','Czech National Cemetery'),L('Arkansas Register of Historic Places: Czech National Cemetery','https://www.arkansasheritage.com/arkansas-register/czech-national-cemetery')],
brick='some',stars='2'),
]

PIN_NOTES={
'american-legion-hut-des-arc':'The building at 206 Erwin Street, checked on a 2025 aerial picture.',
'bethel-house-des-arc':'The smaller house south of Erwin Street just west of 2nd Street, on a 2025 aerial picture.',
'bedford-brown-bethell-house':'The large house north of Curran Street just west of 2nd Street, on a 2025 aerial picture.',
'first-presbyterian-church-des-arc':'The church roof on a 2025 aerial picture.',
'frith-plunkett-house':'801 Main Street, where a house shows under the cedars on a leaf-off picture of 2022. The National Register coordinate is about 170 metres west of it.',
'oak-grove-cemetery-des-arc':'The burial ground north of the school fields, placed from the form\'s description of its boundaries on a 2025 aerial picture.',
'des-arc-downtown':'Main Street between the old storefronts and the courthouse.',
'castleberry-hotel':'The hotel roof on the west side of U.S. 70, on a 2025 aerial picture.',
'devalls-bluff-storefront-ruins':'The open floors of the row on the west side of U.S. 70, on a 2025 aerial picture.',
'devalls-bluff-water-tower':'The tank and its shadow on a 2025 aerial picture.',
'st-elizabeth-catholic-church-devalls-bluff':'The church roof at Sycamore and Mason streets on a 2025 aerial picture.',
'rock-island-lift-bridge-devalls-bluff':'The lift span on a 2025 aerial picture.',
'kocourek-and-son-hardware':'The store roof on East Front Street on a 2025 aerial picture.',
'rock-island-depot-hazen':'The depot\'s green roof on a 2025 aerial picture.',
'russian-orthodox-cemetery-slovak':'The fenced burial ground in the fields on a 2025 aerial picture.',
'czech-national-cemetery-hazen':'The cemetery on a 2025 aerial picture.',
}
