# November 28, 2026: downtown Muncie, Indiana, its east side and the Ball State campus. The names came from one
# video (a stranger's tip, never a source); every fact here is from a source opened while this batch was written:
# National Register records and forms on NPGallery, Wikipedia, the congregations' own pages, Cardinal Greenways'
# own history page, Ball Bearings (Ball State's student magazine) and a Star Press report.
from data_b import N
from data_ma import W

BATCH={'key':'muncie_dbbr','label':'Muncie, Indiana: downtown, the Kirby House and Ball State','added':'2026-11-28 20:41'}

def NR(ref,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref]

WSHD=['National Register form: Walnut Street Historic District (1989)','https://npgallery.nps.gov/GetAsset/f9ad6f18-c820-4075-a7a2-8fa2f1177b0b']
DT='Downtown Muncie has street parking and public lots; OpenStreetMap maps a two-hour public lot on East Jackson Street between Walnut and Mulberry streets.'

PLACES=[
N('first-baptist-church-muncie','First Baptist Church','Muncie','in','worship','standing',40.19176,-85.38392,'exact','open','walk','','1928–1929',
  'The First Baptist congregation\'s church since 1929, built in 1928 and 1929 on the corner of Adams and Jefferson streets. Samuel Hannaford & Sons of Cincinnati designed it on the model of English Gothic churches, Westminster Abbey above all, and Morrow & Morrow of Muncie built it. The Register form says its two great windows copy Westminster Abbey\'s in detail. The congregation had worshipped since 1873 in an earlier church just to the north, on Jackson Street.',
  'A cross-shaped church of Indiana limestone filling about a quarter of the block, with a slate gable roof, an arched double door, pointed windows and a tower at the northwest corner rising about five storeys; a two-storey classroom wing joins on the west. Interior not checked.',
  'Westminster Abbey\'s windows copied in Indiana limestone.',
  'An active church owned by its trustees. Its own page gives Sunday school at 9:30 a.m. and worship at 10:45 a.m. on Sundays. '+DT,
  [NR('88002125','First Baptist Church'),['National Register form: First Baptist Church','https://npgallery.nps.gov/GetAsset/b28ffd8e-58ef-452f-af6a-88255a77b88b'],
   W('First Baptist Church (Muncie, Indiana)'),['First Baptist Church Muncie','https://www.fbcmuncie.org/']],
  brick='no',hours='Sundays: worship 10:45 a.m., Sunday school 9:30 a.m.',
  arch='Samuel Hannaford & Sons',builder='Morrow & Morrow',archw='National Register record and form: designed by Samuel Hannaford & Sons, Cincinnati, built by Morrow & Morrow of Muncie'),

N('masonic-temple-muncie','Masonic Temple','Muncie','in','civic','standing',40.19387,-85.38117,'exact','open','walk','','1920–1926',
  'The third meeting hall the Freemasons built in Muncie, six storeys of Gothic Revival on half a block of East Main Street. The cornerstone was laid on October 30, 1920 and the building was finished in 1926 for about $1 million, by Wikipedia; the Register record names Kibele & Garrard as architects and Wikipedia names Cuno Kibele. Lodge rooms for the York Rite, the Eastern Star, DeMolay and Job\'s Daughters filled the upper floors, with a drill hall on the third floor for the Knights Templar. It now houses the Cornerstone Center for the Arts.',
  'A massive brick building with limestone trim (the Register form). Wikipedia notes the large Biblical murals by Gustave Brand in the two lodge rooms. Interior not checked.',
  '',
  'Used by the Cornerstone Center for the Arts, which runs classes, events and programmes in the building; its own page gives no visiting hours, so ask it about seeing the lodge rooms. '+DT,
  [NR('84001020','Masonic Temple'),['National Register form: Masonic Temple','https://npgallery.nps.gov/GetAsset/1c028c26-aa89-4a33-8d13-968dadad816c'],
   W('Masonic Temple (Muncie, Indiana)'),['Cornerstone Center for the Arts','https://www.cornerstonearts.org/']],
  brick='?',hours='?',
  arch='Kibele & Garrard; Cuno Kibele',archw='National Register record: Kibele & Garrard; Wikipedia: Muncie architect Cuno Kibele'),

N('old-post-office-muncie','Old Post Office and Federal Building','Muncie','in','civic','standing',40.19050,-85.38798,'exact','view','walk','','1907, enlarged 1930',
  'Muncie\'s federal building and post office, put up in 1907 to designs from the office of James Knox Taylor, the Treasury\'s supervising architect, and enlarged on the west side in 1930 with a loading dock. The 1989 Register form for the Walnut Street district calls it one of the few former public buildings downtown and a splendid example of the Beaux-Arts manner; it was counted toward that district, not listed alone. What it is used for now was not checked.',
  'A storey and a half of Bedford limestone. The east front has projecting end bays and six arched openings between Doric pilasters, each with a fanlight and scroll keystone; over the two entrances a wooden Doric frieze with triglyphs sits between the door and the fanlight. Six round dormers light the low hipped roof. Interior not checked.',
  '',
  'Seen from South High Street and West Charles Street. Owner and use not checked. '+DT,
  [WSHD,NR('88002112','Walnut Street Historic District'),W('Walnut Street Historic District (Muncie, Indiana)')],
  brick='no',trig='yes',legow='National Register form, Walnut Street Historic District (1989): "The entry bays have a wood Doric frieze, with triglyphs and metopes between the transomed doorway and the fanlight."',
  arch='James Knox Taylor',archw='National Register form, Walnut Street Historic District: designed by James Knox Taylor, supervising architect of the Treasury'),

N('anthony-block-muncie','Anthony Block','Muncie','in','civic','standing',40.19294,-85.38687,'site','view','walk','','c. 1888',
  'A downtown commercial block of about 1888 at 125 to 127 South Walnut Street, designed by Otter and Williams of Dayton, Ohio. The 1989 Register form for the Walnut Street district gives it as the best show in Muncie of H. H. Richardson\'s Romanesque Revival, rock-faced, and the only building in the city faced with Texas red buff sandstone. Its neighbour on the corner of Main Street, the Wysor Block, was pulled down in April 1987.',
  'Look for the rock-faced red sandstone front among its neighbours on the west side of South Walnut Street. How much of the block survives today was not checked against a recent source. Interior not checked.',
  '',
  'Seen from the street; private commercial building. '+DT,
  [WSHD,NR('88002112','Walnut Street Historic District')],
  conf='mixed',brick='no',
  arch='Otter and Williams',archw='National Register form, Walnut Street Historic District: designed by Otter and Williams of Dayton, Ohio'),

N('high-street-umc-muncie','High Street United Methodist Church','Muncie','in','worship','standing',40.19226,-85.38821,'exact','open','walk','','1930',
  'The fourth home of Muncie\'s oldest Methodist congregation, organised in 1836, which had worshipped in a meeting house from 1839, in Simpson Chapel from 1856 and in a red brick church on this corner from 1889. The present Gothic church replaced that one and was dedicated in October 1930, after the pastor had been sent to Europe in 1928 to study church architecture. On January 27, 1978, in a blizzard, a gas explosion blew off the front doors and roof and shattered windows; the congregation voted to restore it and held Christmas Eve in the half-finished sanctuary that December.',
  'A sandstone Gothic church with a 110-foot tower. The church\'s own history tells of carved woodwork, stained glass chosen to tell the beginnings of Christianity, and a Skinner organ. Interior not checked beyond that page.',
  '',
  'An active church at the corner of High and Adams streets. Its own page gives traditional worship at 10 a.m. on Sundays and Sunday school from 8:45 a.m. The church bought land round it for parking in the 1970s (its history page). '+DT,
  [['High Street UMC: our history','https://highstreetumc.squarespace.com/ourhistory'],['High Street United Methodist Church','https://highstreetumc.squarespace.com/']],
  brick='no',hours='Sundays: worship 10 a.m., Sunday school 8:45 a.m.'),

N('muncie-friends-church','Muncie Friends Church','Muncie','in','worship','standing',40.19232,-85.39060,'exact','view','walk','','1906–1908',
  'A Gothic Revival stone church built from 1906 to 1908 for Muncie\'s Friends (Quaker) congregation, at 418 West Adams Street just west of downtown. By a Star Press report it stands on the ground of Muncie\'s first cemetery, laid out in the 1830s, and two burials were found there during building. In July 2024 the congregation, down to about 30 members, put the building up for sale; whether it has sold was not checked.',
  'A stone church in Gothic Revival dress. Interior not checked.',
  '',
  'Seen from West Adams Street. In July 2024 it was for sale and still the Friends\' church; who owns it now and whether services are still held were not checked.',
  [['Star Press, July 2024: Muncie Friends Church up for sale','https://www.aol.com/muncie-friends-church-sale-091012978.html']],
  conf='mixed',brick='no'),

N('thomas-kirby-house-muncie','Thomas Kirby House','Muncie','in','landmark','standing',40.19261,-85.37021,'site','view','drive','','1839',
  'Built in 1839 by Thomas Kirby, trader, farmer and early figure in Muncie, and called by its Register form perhaps the oldest building in the city. It was a "driver\'s home": drovers bringing cattle or sheep along the Richmond Road stayed the night while their herds were kept in a field nearby, which is why it was so large for its day. Kirby later founded the Kirby House, a downtown hotel, and the Kirby Historic District grew up round this house.',
  'A five-bay Greek Revival house with a gable roof and cornice returns; the main door keeps its original transom and sidelights. The original part was brick and a frame addition was made on the west in the 1840s; the form of 1999 says it has been covered in vinyl siding and both porches removed.',
  'Perhaps the oldest building in Muncie, built as a drovers\' lodging house.',
  'A private house. Seen from East Jackson Street only; do not go onto the property.',
  [['National Register form: Kirby Historic District (1999)','https://npgallery.nps.gov/GetAsset/e34c066a-2903-454e-893b-049c770f7cca'],NR('99001110','Kirby Historic District')],
  brick='?'),

N('wysor-street-depot-muncie','Wysor Street Depot (Cincinnati, Richmond and Muncie Depot)','Muncie','in','rail','standing',40.19765,-85.37918,'exact','view','walk','','1901',
  'A passenger and freight depot opened in 1901 by the Cincinnati, Richmond and Muncie railroad, to designs by William A. Kauffman, later used by the Chesapeake and Ohio. Its ticket agent locked the passenger station for the last time in October 1949 and it became a track office; Amtrak brought passengers back in 1977 until service through Muncie ended in 1986. The 1997 Register form calls it the only passenger depot left in Muncie: the Big Four Union Station near High Street was pulled down in about 1990. Cardinal Greenways restored it and opened it as their headquarters in 2004.',
  'A one-storey Romanesque depot with a bell-cast hipped roof and wide eaves: a base of rock-faced limestone and walls of yellow semi-glazed Roman brick. The 1997 form found the red tile roof and its eight dormers gone; a later photograph on Wikimedia Commons shows the depot restored with a red tile roof and dormers. The Cardinal Greenway trail runs past it.',
  '',
  'Headquarters of Cardinal Greenways, the trail group; the building is an office and no visiting hours were found. Seen from Wysor Street and the Cardinal Greenway, which passes it. OpenStreetMap maps a lot on East Wysor Street just south of the depot; who may use it was not checked.',
  [NR('97000304','Cincinnati, Richmond & Muncie Depot'),['National Register form: Cincinnati, Richmond & Muncie Depot','https://npgallery.nps.gov/GetAsset/230c5349-f91e-4d19-87da-f0696cb8290e'],
   ['Cardinal Greenways: depot history','https://cardinalgreenways.org/history/depot-history/']],
  brick='no',bcol='buff',th=[40.19671,-85.37890],thn='Lot on East Wysor Street',
  arch='William A. Kauffman',archw='National Register form: architect William A. Kauffman (1848-1916)'),

N('beech-grove-cemetery-muncie','Beech Grove Cemetery','Muncie','in','burial','standing',40.18775,-85.40267,'area','public','walk','','1841',
  'Muncie\'s large city cemetery, begun in 1841 and listed on the National Register as a historic district in 1999; it holds more than 42,000 burials. The entrance gate of 1904 was designed by Marshall S. Mahurin, the Gothic Revival administration building was added in 1921 to 1923, and the earliest mausoleum dates from 1904. A board named by the city council runs it.',
  'The 1904 gate, the Gothic Revival office building, mausoleums and grave monuments over a wide landscaped ground.',
  '',
  'A city cemetery at 1400 West Kilgore Avenue; drive in by the gate. Opening hours not checked (the cemetery\'s own site could not be opened when this was written). The pin is the street address and not a particular monument.',
  [NR('99000734','Beech Grove Cemetery'),W('Beech Grove Cemetery (Muncie, Indiana)')],
  brick='?',hours='?',
  arch='Marshall S. Mahurin; Cuno Kibele',archw='Wikipedia: entrance gate designed by Marshall S. Mahurin; National Register record names Cuno Kibele and Marshall S. Mahurin, et al.'),

N('bracken-administration-building-bsu','Frank A. Bracken Administration Building','Muncie','in','inst','standing',40.19825,-85.40892,'site','view','walk','','1899',
  'Ball State University\'s oldest building, finished in 1899 for the Eastern Indiana Normal University, a private teachers\' school that came before Ball State. The school and its successors failed more than once before it became a public teachers\' college in 1918. The building was named for Frank A. Bracken, a long-serving trustee, in 2010.',
  'Light yellow brick with blue trim, which sets it apart from the red brick of the campus round it (Ball Bearings). Interior not checked.',
  'The building the whole university grew from.',
  'On the Ball State campus; seen from the walks round it. Visitor parking: the university\'s metered lot P8 on Cow Path, north of the building (OpenStreetMap); campus parking rules not checked.',
  [['Ball Bearings, 2025: Built to last','https://ballbearingsmag.com/2025/12/04/built-to-last-ball-states-campus-has-continually-evolved/'],W('History of Ball State University')],
  brick='no',bcol='buff',th=[40.20159,-85.40910],thn='Ball State visitor metered lot P8'),

N('ball-gymnasium-bsu','Ball Gymnasium','Muncie','in','inst','standing',40.19926,-85.41238,'site','view','walk','','1925',
  'A gymnasium finished in 1925, the gift of the Ball family and the first college building named for them. It was Ball State\'s main arena until Irving Gymnasium was built in the 1960s, and is still used for the Burris Laboratory School\'s home basketball and volleyball games, some physical education classes and recreation.',
  'Red brick with stone trim and a square tower over an arched entrance, as a photograph on Wikimedia Commons shows. Interior not checked.',
  '',
  'On the Ball State campus at Campus Drive; seen from outside. Visitor parking: the university\'s metered lot P8 on Cow Path (OpenStreetMap); campus parking rules not checked.',
  [['Ball Bearings, 2025: Built to last','https://ballbearingsmag.com/2025/12/04/built-to-last-ball-states-campus-has-continually-evolved/'],
   ['Minnetrista: Ball legacy at Ball State, part one','https://www.minnetrista.net/blog/ball-legacy-at-ball-state-university-part-one']],
  brick='yes',bcol='red',th=[40.20159,-85.40910],thn='Ball State visitor metered lot P8'),
]

PIN_NOTES={
 'first-baptist-church-muncie':'Street address 309 East Adams Street, matched to the building by the address lookup; checked on the aerial.',
 'masonic-temple-muncie':'Street address 520 East Main Street, matched to the building by the address lookup; checked on the aerial.',
 'old-post-office-muncie':'Street address 401 South High Street from the Register form, matched to the building by the address lookup; checked on the aerial.',
 'anthony-block-muncie':'Street address 125 South Walnut Street from the Register form, matched by the address lookup; the pin marks the frontage on the west side of Walnut Street.',
 'high-street-umc-muncie':'Street address 219 South High Street, matched to the building by the address lookup; checked on the aerial.',
 'muncie-friends-church':'Street address 418 West Adams Street from the Star Press report, matched by the address lookup; checked on the aerial.',
 'thomas-kirby-house-muncie':'Street address 1353 East Jackson Street from the Register form, matched by the address lookup; on the aerial the spot is under tree cover and the house itself cannot be seen, so the pin marks the lot.',
 'wysor-street-depot-muncie':'Street address 700 East Wysor Street, matched by the address lookup; checked on the aerial.',
 'beech-grove-cemetery-muncie':'Street address 1400 West Kilgore Avenue, matched by the address lookup; the cemetery is large and the pin marks the area.',
 'bracken-administration-building-bsu':'The building OpenStreetMap names Administration on the Ball State campus; checked on the aerial.',
 'ball-gymnasium-bsu':'Moved onto the roof of the gymnasium as seen on the aerial, from the point OpenStreetMap gives, which fell in trees beside it.',
}
