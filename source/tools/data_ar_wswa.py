#!/usr/bin/env python3
# Little River County, Arkansas (Ashdown, Foreman, Wilton, Winthrop, Alleene), batch ar_wswa, December 28, 2026.
# Sources: National Register forms, an Arkansas Register page, the Encyclopedia of Arkansas, the Natural Heritage Commission's
# natural area page and trail map, a state railroad history, a historical marker page and Wikimedia Commons photographs.
# Pins were looked at on 2025 aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
def EOA(slug,t): return L('Encyclopedia of Arkansas: '+t,'https://encyclopediaofarkansas.net/entries/'+slug+'/')

BATCH={'key':'ar_wswa','label':'Arkansas: Little River County','added':'2026-12-28 07:50'}

PLACES=[
N('ashdown-commercial-district','Downtown Ashdown','Ashdown','ar','town','standing',33.67410,-94.13110,'area','view','walk','','1905–1958',
'The old business district of the county seat, rebuilt in brick from about 1905. The historic district counted 47 buildings, 32 '
'of them old enough and whole enough to count toward it. A fire in early February 1950 swept through a half block of eight businesses.',
look='On East Main and East Commerce: the R. M. Price Building (1905, 46 East Main), the Ashdown Hardware building (1905, 42 East '
'Main), the Bishop Building (1908, 15 East Main, with a dated cornerstone and a coloured glass window; now the Two Rivers Museum), '
'the F. A. Locke Building (1909, 21 East Main), the Sanderson Building (1913, 63 to 69 East Main), the First National Bank '
'Building (1913, 87 East Main) and the Dixie Theater, a silent movie house of 1915.',
accn='Public streets. The buildings are private businesses. The Two Rivers Museum, run by the Little River County Historical '
'Society, was listed as open 10 to 4 Monday to Saturday when volunteers were available.',
links=[FORM('a2b1734e-f3f0-4bf3-ae08-a56b20e24ed5','Ashdown Commercial Historic District'),EOA('two-rivers-museum-5838','Two Rivers Museum')],
brick='some',bcol='mixed',stars='3'),

N('judge-cowling-house','Judge Jefferson Thomas Cowling House','Ashdown','ar','house','standing',33.67907,-94.12890,'exact','view','walk','','1910',
'A big frame house that Judge Cowling had built in 1910. No drawings survive, but it is known that a Mr. Westbrook built it. It '
'mixes Queen Anne and Colonial Revival, more ambitious work than was usual for a small-town builder here.',
look='A round two-story turret with a cone roof at one corner, and a porch that wraps the front and turns its own corner under a '
'second cone with a finial.',
accn='611 Willow Street. A private house, with its windows boarded in photographs of 2016 and 2018: look from the street only.',
links=[FORM('eb65249f-4713-48e1-9f78-a72cd55e21b3','Judge Cowling House')],
brick='no',stars='3'),

N('hunter-coulter-house','Hunter-Coulter House','Ashdown','ar','house','standing',33.67281,-94.13224,'exact','view','walk','','1918',
'A one-story Craftsman house built in 1918 by the local builder Henry Westbrook for William Grant Hunter, an undertaker. Dr. John '
'Coulter, a dentist, bought it in 1928 and his family kept it until 1991. In 1993 it passed to the Little River County Historical '
'Society.',
look='A wide recessed front porch on two tapered columns set on brick piers, windows with twelve panes over one, and braces under '
'the eaves.',
accn='At East Commerce and 2nd streets. The historical society has it; no visiting hours were found, so look from the street.',
links=[FORM('123a1fd5-f2a1-4b2f-a002-48e2f8cc968a','Hunter-Coulter House')],
brick='some',bcol='red',builder='Henry Westbrook',archw='The National Register form',stars='2'),

N('mpg-depot-ashdown','Memphis, Paris and Gulf Railroad Depot','Ashdown','ar','rail','standing',33.67399,-94.12849,'exact','view','walk','','1908',
'The depot of a railroad with a much longer name than line: the Memphis, Paris and Gulf built only about 25 miles, from Nashville, '
'Arkansas, to Ashdown, and put this station up in 1908. It had separate waiting rooms for white and black passengers.',
look='A low frame depot finished in stucco and wood siding, with brackets under the deep eaves, stick work in the gables and the '
'telegraph operator\'s bay toward the track.',
accn='At Whitaker Avenue and Frisco Street, beside the tracks. Look from the street and keep off the rails.',
links=[FORM('97757407-2ea6-4836-8ae0-f2dc23b6ae47','Memphis, Paris and Gulf Railroad Depot')],
brick='no',builder='Memphis, Paris and Gulf Railroad',archw='The National Register form',stars='3'),

N('anderson-hobson-store','Anderson-Hobson Mercantile Store','Foreman','ar','shop','standing',33.72194,-94.39742,'exact','view','walk','','c. 1910',
'A two-story brick store put up about 1910, in the first wave of building after the railroad reached Foreman. The National Register '
'form calls it the best Italianate business building in town. Aerial pictures show that the roof of the northern part of the block '
'fell in between 2021 and 2023, while the southern part still had its roof in 2025.',
look='Fancy brickwork stepped out along the top of the east front, and curved brick hoods over the upstairs windows. The '
'storefront below has been changed. In 2016 a church\'s name was painted across the upstairs front.',
accn='201 Schuman Street, at Highway 32. Private, and partly open to the sky: look from the street.',
links=[FORM('6191f9c8-2f59-4d8b-be70-d219ddfb92a7','Anderson-Hobson Mercantile Store')],
brick='yes',bcol='red',stars='3'),

N('new-rocky-comfort-jail','New Rocky Comfort Jail','Foreman','ar','jail','standing',33.72289,-94.39641,'exact','view','walk','','1902',
'A jail built of wood that was meant to hold people: its walls are rough pine two-by-sixes laid flat one on top of another, and the '
'floor and ceiling are the same boards set on edge. A local carpenter, Bun Hopson, built it in 1902, when the town, then New Rocky '
'Comfort, had the county seat. The county seat left in 1905, and this was the only county building put up there in that time. '
'Local legend says Hopson was the first man locked in it, for public drunkenness. Later it served as a dance hall, the city hall and '
'a library. The National Register form knew of no other stacked-plank jail left in southwest Arkansas.',
look='A small white T-shaped building with a metal gable roof, on concrete block piers. Outside siding hides the plank walls.',
accn='At the southeast corner of 3rd and Schuman streets. It has been described as a city museum; no opening hours were found, so '
'look from the street.',
links=[FORM('f9b02fa5-4e5b-48a4-9156-adae3fa70a80','New Rocky Comfort Jail')],
brick='no',builder='Bun Hopson',archw='The National Register form',stars='3'),

N('st-barnabas-foreman','St. Barnabas Episcopal Church','Foreman','ar','worship','standing',33.72194,-94.39543,'exact','view','walk','','1898',
'A small white Gothic church of a congregation that began as a mission in Rocky Comfort in the 1840s. The National Register form '
'says the nave was built in 1898 and the church enlarged about 1905, to a design by A. M. Hawkins; Wikipedia gives 1895. A storm in '
'1993 destroyed the parish hall beside it, and a new one was built in 1996.',
look='Pointed stained glass windows, flat boards applied as stick work over the siding, and a green shingle roof.',
accn='At Tracy Lawrence Avenue and Bell Street. Look from the street unless a service is on.',
links=[FORM('76724f2a-0529-4282-bb0e-df7be3166a11','St. Barnabas Episcopal Church'),
       L('Wikipedia: St. Barnabas Episcopal Church','https://en.wikipedia.org/wiki/St._Barnabas_Episcopal_Church_(Foreman,_Arkansas)')],
brick='no',arch='A. M. Hawkins',archw='The National Register form',stars='2'),

N('hawkins-house-foreman','Hawkins House','Foreman','ar','house','standing',33.72346,-94.40102,'exact','view','walk','','1912',
'A large frame house of 1912 in the plain, square style called American Foursquare, built in the years of growth after the railroad '
'came to Foreman. The National Register form found it little altered.',
look='A porch two stories high, set back under the roof and carried on four concrete columns, with a concrete balustrade and a '
'dormer above.',
accn='At the northwest corner of 3rd Street and 3rd Avenue. A private house: look from the street.',
links=[FORM('b3d2080d-fb0a-484d-9ce1-ffd977c24b12','Hawkins House')],
brick='no',stars='2'),

N('wilton-tfs-depot','Texarkana and Fort Smith Depot','Wilton','ar','rail','standing',33.74035,-94.14889,'site','view','walk','','c. 1893',
'The last depot known to remain of those built by the Texarkana and Fort Smith Railway, later part of the Kansas City Southern. It '
'went up about 1893 (the Park Service record gives 1891 and 1892). The railroad sold it to private owners, who moved it a short way, '
'and by 2007 it stood empty. On aerial pictures the roof now shows among trees that have grown up around it.',
look='A small one-story frame station with braced eaves, an open timber truss in the west gable and the agent\'s bay window on the '
'north side. In 2016 it stood white, overgrown and open, with broken windows.',
accn='Off Texarkana Avenue near the railroad. Private and overgrown: do not go in or onto the tracks. It may be hard to see when the '
'leaves are on.',
links=[FORM('3d3cf556-a046-4837-a6a5-ab01b52ef875','Texarkana and Fort Smith Railway Depot')],
brick='no',stars='3'),

N('old-us-71-little-river','Old Highway 71 and its Little River bridges','Wilton','ar','bridge','ruins',33.76105,-94.14617,'site','ask','walk','','1934',
'About two miles of the 1934 highway, left behind when the road was moved. The pavement is 18 feet wide, poured in slabs 50 feet long '
'with a gap down the middle, and it crosses three concrete and steel bridges of the same year, over Lick Creek, the Lick Creek '
'relief channel and the Little River relief channel. Kochtitzky and Johnson of Forrest City built the bridges.',
look='Bridge rails made of cast concrete posts with a single rail, and on each bridge a metal plate naming the water, the builder, '
'the date and the highway officials. Aerial pictures show one deck and a strip of road running through the woods.',
accn='The old road runs north from where it leaves the present US 71 toward the south bank of the Little River. The National '
'Register form marks it as public property, but whether it is open to walk was not checked: obey any gate or sign.',
links=[FORM('ef9b6a11-fe7a-49b3-bdfb-b83767569253','Old US 71')],
brick='no',stars='3'),

N('will-reed-farm-house','Will Reed Farm Home','Alleene','ar','farm','standing',33.77204,-94.26003,'exact','view','walk','','c. 1895',
'A log dogtrot, two log rooms with an open passage between, built about 1895 by J. D. Abney of hand-hewn logs. Will Reed bought it in '
'1902 and lived in it nearly fifty years. Dr. Dan Smith gave it to the Little River County Historical Society, and it was moved about '
'a mile in 1973. In 1977 it held a museum, with a loom, a spinning wheel and the county sheriff\'s old desk.',
look='The open passage through the middle, a porch across the front and hewn log walls.',
accn='At 1833 Highway 234. A marker calls it a museum; no opening hours were found, so look from the road and ask before walking in.',
links=[FORM('8d7a73e3-1260-486d-96c2-ba7599037bea','Will Reed Farm Home'),
       L('Historical Marker Database: Will Reed Farm Home','https://www.hmdb.org/m.asp?m=172967')],
brick='no',stars='2'),

N('white-cliffs-ruins','White Cliffs ruins','Wilton','ar','industry','ruins',33.76600,-94.05900,'area','public','hike','','1890s',
'A vanished cement town above the Little River, where the river cuts a chalk bluff about 100 feet high. A settlement and cement works '
'grew up here in the late 1800s, with company houses, a hotel called the Cliff House, its own water, ice and electric plants and a '
'branch railroad. The Western Portland Cement Company was thriving in 1893. The chalk proved to hold too much silica, the works '
'closed, and the lots were forfeited for taxes in 1918.',
look='Crumbling foundations that mark where buildings stood, and the white bluff itself. Which of them can be seen from the trail was '
'not checked.',
accn='White Cliffs Natural Area, owned and run as a state natural area. About 4 miles south of Brownstown on Highway 317; the parking '
'area is on the right. A marked trail of 1.75 miles. Hunting is allowed here, so wear bright colours in season. Take nothing, and '
'stay back from the edge of the bluff.',
links=[L('Arkansas Natural Heritage Commission: White Cliffs Natural Area','https://www.arkansasheritage.com/arkansas-natural-heritage/naturalareas/find-a-natural-area/white-cliffs-natural-area'),
       L('Trail map (PDF)','http://www.arkansasheritage.com/docs/default-source/anhc-maps/whitecliffs_trail_6_10_21.pdf'),
       EOA('little-river-county-785','Little River County'),
       L('Arkansas Geological Survey: chalk','https://geology.arkansas.gov/minerals/industrial/chalk.html')],
brick='?',th=[33.76600,-94.05900],thn='Natural area parking and trailhead, on Highway 317',stars='3'),

N('winthrop-school','Old Winthrop School','Winthrop','ar','school','standing',33.83003,-94.35396,'exact','view','walk','','1913',
'A two-story red brick school of 1913 that took the place of a smaller frame one. It taught through the eighth grade until 1926 and '
'all twelve grades from 1927. It became the elementary school in 1969, and after the district joined Horatio in 1992 it turned into '
'the city hall, meeting room and a small museum with a veterans\' room and a basketball memories room.',
look='Plain Colonial Revival brickwork. The windows have been changed, which kept it off the National Register.',
accn='530 Spring Street. A public building in use; no museum hours were found. Look from the street or ask at city hall.',
links=[L('Arkansas Register: Winthrop School','https://www.arkansasheritage.com/arkansas-register/winthrop-school')],
brick='yes',bcol='red',stars='2'),
]

PIN_NOTES={
'judge-cowling-house':'The pin is on the building at the address, checked on a 2025 aerial picture.',
'winthrop-school':'The pin is on the building at the address, checked on a 2025 aerial picture.',
'hunter-coulter-house':'The pin is on the house at the corner of Commerce and 2nd streets, checked on a 2025 aerial picture.',
'mpg-depot-ashdown':'The pin is on the red-roofed depot beside the tracks, checked on a 2025 aerial picture.',
'new-rocky-comfort-jail':'The pin is on the small T-shaped building at 3rd and Schuman streets, checked on a 2025 aerial picture.',
'st-barnabas-foreman':'The pin is on the green-roofed church at Tracy Lawrence Avenue and Bell Street, checked on a 2025 aerial picture.',
'hawkins-house-foreman':'The pin is on the house northwest of 3rd Street and 3rd Avenue, checked on a 2025 aerial picture.',
'will-reed-farm-house':'The pin is on the metal-roofed house beside Highway 234, checked on a 2025 aerial picture.',
'ashdown-commercial-district':'The pin is in the middle of the old business district, near East Main and East Commerce streets.',
'white-cliffs-ruins':'The pin is at the natural area parking and trailhead, not on any one ruin.',
'old-us-71-little-river':'The pin is on a bridge deck of the old road that shows through the woods.',
'wilton-tfs-depot':'The pin is on a small gabled roof among trees that matches the National Register grid position.',
'anderson-hobson-store':'The pin is on the southern part of the block, which still has its roof.',
}
