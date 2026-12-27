# December 27, 2026: Montgomery County, Mississippi (batch ms_ahuc), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records, National Register nomination forms
# (Park Service copies), historical marker pages (HMdb), Wikipedia, and USDA aerial pictures of 2025 for what still stands.
# Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(a,t): return L(t,'https://npgallery.nps.gov/GetAsset/'+a)
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
def WP(t,u): return L('Wikipedia: '+t,'https://en.wikipedia.org/wiki/'+u)
DIST=NF('b63f4177-26c0-48af-9863-fdddf11f1d2e','Winona Historic District nomination, 2015 (Park Service)')
BATCH={'key':'ms_ahuc','label':'Montgomery County, Mississippi','added':'2026-12-27 10:32'}
HOME='A private home: look from the street only.'
CHURCH='Look from the street. Service times and whether the building is open were not checked.'

PLACES=[
N('downtown-winona-ms','Downtown Winona (Front Street and Summit Street)','Winona','ms','town','standing',33.48262,-89.72800,'site','public','walk','','1886–1930s',
'The old business centre of Winona, the county seat of Montgomery County: one and two story brick store blocks along Front Street beside the railroad, running off west along '
'Summit Street. A great fire in April 1888 destroyed almost the whole business section, 40 of 50 businesses, and the town rebuilt. The commercial district went on the National '
'Register in 1994 and was folded into a larger town district in 2015.',
look='The nomination points to brick cornice patterns, iron anchor plates, vents and old painted signs on side walls. 101 Front Street North, about 1889 and once the City Hotel, has '
'iron storefront piers and a sawtooth brick band. The E.D. Loggins Building at 116 Front Street South has a 1903 cornerstone. Some fronts have been remodelled and some buildings are gone.',
accn='Public streets, open at any time. The buildings are businesses and private property: look from the sidewalk.',
links=[NR('94000659'),DIST,WP('Winona, Mississippi','Winona,_Mississippi')],
brick='?',stars=3),

N('winona-depot-ms','Illinois Central Depot, Winona','Winona','ms','rail','standing',33.48229,-89.72748,'exact','view','walk','','about 1890',
'A long one story brick passenger and freight station beside the tracks, built about 1890 in place of an earlier one. The railroad is why Winona is here: the town grew up at '
'the station instead of at the older village of Middleton two miles west. Trains stopped for passengers until 1995.',
look='Wide eaves carried on wooden knee braces, stickwork in the south gable, windows and doors under shallow arches, a bay on the track side, and the freight doors and loading '
'dock at the north end. The roof is covered in corrugated metal.',
accn='100 North Front Street. Look from the street side. The railroad is in use: stay off the tracks. Whether the building is ever open was not checked.',
links=[HRI('23915'),DIST,WP('Winona, Mississippi','Winona,_Mississippi'),HM('89906','The "Final Spike"')],
brick='yes',bcol='red',stars=3),

N('winona-post-office-1932','Old-style U.S. Post Office, Winona','Winona','ms','post','standing',33.48265,-89.73005,'exact','view','walk','','1932',
'A Colonial Revival brick post office of 1932, designed by the Office of the Supervising Architect of the Treasury. The same design was used for post offices in Sandersville and '
'Toccoa in Georgia, Prestonsburg in Kentucky, Unionville in Missouri and Manassas in Virginia.',
look='A mansard roof of many-coloured tile with small dormers, two tall Corinthian columns set into the entrance porch, cast iron lamp posts on the step walls and cast stone trim. '
'The National Register form also records glazed tile of several colours in the lobby.',
accn='310 Summit Street. Look from the sidewalk. Whether it still serves as the post office, and its counter hours, were not checked.',
links=[NR('81000330'),HRI('23987'),NF('c0a0dabd-0cd1-4b08-9f9c-ce50ce850283','National Register nomination form (Park Service)')],
brick='?',arch='Office of the Supervising Architect',archw='National Register record',stars=3),

N('winona-community-house','Winona Community House','Winona','ms','civic','standing',33.48346,-89.73040,'exact','view','walk','','1936',
'A stone community hall built by the Works Progress Administration, the New Deal work agency, in the manner of an English Tudor cottage. The city asked for it in July 1935 and '
'bought the lot in January 1936. The National Register form says it was finished in July 1936; the state inventory gives 1937–38. It is a Mississippi Landmark, and the form '
'calls it a rare native stone building for the state.',
look='Walls faced with irregular local stone with red brick corners, a stone and brick arch over the entrance porch, mock half timbering in the gables and big stone chimneys. '
'Inside, which was not visited, the form describes stone fireplaces and a small stage.',
accn='113 Sterling Avenue. Look from the street. Whether and when it is open was not checked.',
links=[NR('09000113'),HRI('24011'),NF('891cbe6e-a672-49e2-8ebf-6eae5dd1b818','National Register nomination form (Park Service)')],
brick='some',bcol='red',builder='Works Progress Administration',archw='National Register form',stars=3),

N('moore-memorial-methodist-winona','Moore Memorial United Methodist Church','Winona','ms','worship','standing',33.48327,-89.72910,'exact','view','walk','','1898',
'A large brick church of 1898 in the Romanesque Revival manner, all round arches, designed by the church architect R. H. Hunt and built by R. Jesty and Company.',
look='Two towers, the taller rising in bands to a peaked steeple, leaded stained glass under arched hoods, and patterned brickwork in the front gable. The education building '
'next to it, also by Hunt, was added in 1928.',
accn='201 Magnolia Street. '+CHURCH,
links=[HRI('23977'),DIST],
brick='?',arch='R. H. Hunt',builder='R. Jesty & Co.',archw='Winona Historic District nomination',stars=3),

N('first-presbyterian-winona-ms','First Presbyterian Church, Winona','Winona','ms','worship','standing',33.48260,-89.72975,'exact','view','walk','','1913',
'A red brick church of 1913 with a tall columned front and a dome, the one brick public building in town in the full Neoclassical manner.',
look='A full height porch on stone-like Ionic columns, an eight sided dome with stained glass windows round it, cast iron lamp posts on the steps, round iron vents in the gables '
'and stained glass in the Prairie style. The back addition is later.',
accn='302 Summit Street, beside the post office. '+CHURCH,
links=[HRI('23986'),DIST],
brick='yes',bcol='red',stars=3),

N('winona-baptist-church-1924','Winona Baptist Church (1924)','Winona','ms','worship','standing',33.48057,-89.73563,'exact','view','walk','','1924',
'The brick church of a Black congregation that first worshipped with First Baptist and became its own church in Winona after the Civil War. Its pastor, the Reverend '
'W. H. Gilliam, was also the architect and builder of this building.',
look='A gabled brick front between two square towers, one shorter than the other, a fanlight over the middle windows and ornate iron security doors. A large 2012 building is '
'joined on the east side.',
accn='514 Campbell Street, at Applegate Street. '+CHURCH,
links=[HRI('2145893781'),DIST],
brick='?',arch='W. H. Gilliam',archw='Winona Historic District nomination',stars=2),

N('friendship-lodge-21-winona','Friendship Lodge No. 21','Winona','ms','lodge','standing',33.48014,-89.73607,'exact','view','walk','','1903',
'A two story wooden lodge hall of 1903, built for a Black Masonic lodge. It appears on the 1905 fire insurance map as the "Negro Masonic Hall"; by 1940 the map calls it '
'"Undertaker Hall".',
look='A steep roof over a three bay front with wooden double doors, raised on brick piers. A marble cornerstone stays on the northeast pier, cut with the lodge name and number '
'and the names of its officers. The windows have been replaced.',
accn='Applegate Street South at Campbell Street. Look from the street: the owner and present use were not checked.',
links=[HRI('2145893740'),DIST],
brick='?',stars=3),

N('lp-peacock-house-winona','L. P. Peacock House','Winona','ms','house','standing',33.48494,-89.73372,'exact','view','walk','','about 1885–1890',
'The one large, full dress Queen Anne house in Winona, built of wood in the years around 1885 to 1890. The sources differ on the year within that range.',
look='A three story eight sided tower with a tiled cone and metal finial, a tiled roof with tall brick chimneys, fish scale shingles in the gables, and a porch hung with lathe '
'turned spindles that frame a round "moon gate" opening.',
accn='412 Jones Street. '+HOME,
links=[HRI('33386'),DIST],
brick='?',stars=3),

N('james-purnell-house-winona','James C. Purnell House','Winona','ms','house','standing',33.48328,-89.73478,'exact','view','walk','','1873',
'A two story wooden house on a rise at Summit and Fairground Streets, built in 1873 by Major Frank Hawkins, a builder from Vaiden, for his son-in-law, the merchant James C. '
'Purnell. Purnell later gave the town its 1909 Confederate monument and helped give Immanuel Episcopal Church.',
look='Four Doric columns across a tall porch, paired brackets under the eaves and two brick chimneys on the ridge: a plain single room deep house with Greek Revival and Italianate '
'dress. The old kitchen still stands behind, joined by a covered walk.',
accn='504 Summit Street. '+HOME,
links=[NR('90001077'),HRI('23999'),NF('0269365b-2066-4433-aea0-9c914302eec6','National Register nomination form (Park Service)')],
brick='?',builder='Frank Hawkins',archw='National Register form, 1990',stars=2),

N('applegate-house-winona','Applegate House','Winona','ms','house','standing',33.48253,-89.73862,'exact','view','walk','','about 1872',
'A wooden house of about 1872 on Summit Street. The district nomination believes George Applegate, a builder and contractor, put up many of the town\'s early houses, this one, '
'his own, among them.',
look='A two story front porch the full width of the house with sawn woodwork, paired brackets under the eaves and round headed glass beside both front doors, one above the other.',
accn='617 Summit Street. '+HOME,
links=[HRI('24002'),DIST],
brick='?',builder='George Applegate',archw='Winona Historic District nomination, which says it is believed',stars=2),

N('sisson-house-winona','T. U. Sisson House','Winona','ms','house','standing',33.48333,-89.73353,'site','view','walk','','1879, rebuilt about 1910',
'A house with two lives. It went up in 1879 with a three story tower, pointed gables and a mansard cap. About 1910 it was squared off under one roof and given a tall columned '
'front, the way it looks now. It was the home of Congressman T. U. Sisson.',
look='Fluted Ionic columns across the whole front, a small balcony, a dormer with arched windows, and on the sides some of the old arched windows from the first house.',
accn='414 Summit Street. '+HOME+' Trees hide part of it.',
links=[HRI('23994'),DIST],
brick='?',stars=2),

N('city-service-station-winona','City Service Station, Winona','Winona','ms','shop','standing',33.48256,-89.72947,'exact','view','walk','','about 1932–1935',
'A small brick filling station made to look like a Tudor cottage, one of five old filling stations the district nomination counts in Winona. The state inventory dates it to about '
'1932 and the nomination to about 1935.',
look='A steep cross-gabled roof, and in the front gable a round glass sign with the original company emblem.',
accn='212 Summit Street, just east of the Presbyterian church. Private property: look from the sidewalk. Its present use was not checked.',
links=[HRI('23941'),DIST],
brick='?',stars=3),

N('hotel-simmons-winona','Hotel Simmons','Winona','ms','hotel','standing',33.48202,-89.72678,'exact','view','walk','','1927',
'A two story brick hotel of 1927 near the depot, across town\'s Central Avenue from the older wooden Wisteria Hotel. Later it held community action offices.',
look='An L-shaped block with a flat roof and raised parapet, upright-barred windows with stone sills, and a porch on heavy square brick columns over the west door.',
accn='101 Central Avenue South. Look from the sidewalk. The condition and use today were not checked.',
links=[HRI('23901'),DIST],
brick='?',arch='Thomas B. Hentz',archw='Winona Historic District nomination',stars=2),

N('oakwood-cemetery-winona','Oakwood Cemetery','Winona','ms','burial','standing',33.48355,-89.74237,'site','view','walk','','1862 onward',
'The town burying ground, on the highest rise at the west end of Summit Street, looking back over Winona. By local account it began as a place to bury Confederate soldiers; '
'its oldest gravestone in the district dates from 1862.',
look='Rows of 55 plain marble markers for unknown soldiers, which replaced wooden ones, and beside them a marble monument of 1903 with a soldier standing at rest, raised by the '
'United Daughters of the Confederacy. Carved stones of the late 1800s and early 1900s stand round about.',
accn='Summit Street, west of Applegate Street. It can be seen from the street; who owns it and when it is open were not checked, so keep to daylight and the drives.',
links=[HRI('34659'),HM('90263','Winona Confederate Monument'),DIST],
brick='?',stars=2),

N('duck-hill-methodist-church','Former Duck Hill Methodist Church','Duck Hill','ms','worship','standing',33.63395,-89.71069,'exact','view','walk','','about 1855',
'A church of about 1855, among the oldest buildings on record in the county. Four Sunday school rooms were added behind in 1922. The congregation seems to have dissolved after 1998, '
'and by 2005 the building had become a local history museum.',
look='A one story church with an added rear wing. It had been covered in vinyl siding by 2005, which hides the old boards.',
accn='In the old part of Duck Hill, east of the railroad. Look from the street. Whether the museum still opens was not checked.',
links=[HRI('23868')],
brick='no',stars=2),

N('binford-school-duck-hill','Binford Building (old Duck Hill High School)','Duck Hill','ms','school','standing',33.63462,-89.71680,'exact','view','walk','','1930',
'The Lloyd T. Binford High School, opened in 1930 and named for a Memphis insurance man and film censor from the town. It is a Mississippi Landmark. The schools here later '
'closed as the town shrank; in 2012 a group formed to save the building, which had been vandalised.',
look='A two story block with lower wings. Aerial pictures of 2025 show it standing with its roofs on. Its condition up close was not checked.',
accn='West side of Duck Hill. Look from the road and do not go in: the owner was not checked.',
links=[HRI('23866'),WP('Duck Hill, Mississippi','Duck_Hill,_Mississippi')],
brick='?',stars=2),

N('hopewell-methodist-church-alva','Hopewell Methodist Church','Alva','ms','worship','standing',33.63444,-89.50695,'exact','view','drive','','about 1880',
'A small country church east of Duck Hill, in the Alva community, dated by the state inventory to about 1880.',
look='A small white building under a steep dark roof, set in a mown lot with a drive looping round it. Nothing more about it was on record.',
accn='Look from the road. Whether it still holds services was not checked.',
links=[HRI('35751')],
brick='?',stars=2),

N('columbiana-methodist-church','Columbiana Methodist Church','Winona','ms','worship','standing',33.40512,-89.69905,'exact','view','drive','','1898',
'A one story country church of 1898 on Highway 407, southeast of Winona.',
look='A plain gabled church under a pale metal roof, with a small outbuilding behind, on a slope among woods beside the road. Nothing more about it was on record.',
accn='Highway 407 East. Look from the road. Whether it still holds services was not checked.',
links=[HRI('24029')],
brick='?',stars=2),
]
PIN_NOTES={
'downtown-winona-ms':'On the Front Street store row just north of Summit Street.',
'winona-depot-ms':'On the depot roof.',
'winona-post-office-1932':'On the building.',
'winona-community-house':'On the building.',
'moore-memorial-methodist-winona':'On the church.',
'first-presbyterian-winona-ms':'On the church, by the dome.',
'winona-baptist-church-1924':'On the church.',
'friendship-lodge-21-winona':'On the lodge.',
'lp-peacock-house-winona':'On the house.',
'james-purnell-house-winona':'On the house.',
'applegate-house-winona':'On the house.',
'sisson-house-winona':'In the lot, where the roof is partly hidden by trees.',
'city-service-station-winona':'On the station roof.',
'hotel-simmons-winona':'On the hotel.',
'oakwood-cemetery-winona':'By the rows of soldier markers and the 1903 monument, from the historical marker database position.',
'duck-hill-methodist-church':'On the church.',
'binford-school-duck-hill':'On the main block.',
'hopewell-methodist-church-alva':'On the church roof, moved about 15 m south of the state inventory point after looking from the air.',
'columbiana-methodist-church':'On the church roof.',
}
