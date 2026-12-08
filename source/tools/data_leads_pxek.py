# December 8, 2026: places taken from the leads queue, each checked in sources opened for this batch: the National
# Register record and form (Moore House, Smyrna), Wikipedia, HMdb's marker texts and Retro Metro OKC
# (First Methodist, Oklahoma City), the University of Tulsa library's own history and hours pages and GTR Newspapers
# (McFarlin Library), Parks Canada's register entry, the Mowachaht/Muchalaht First Nation's own page and the
# MV Uchuck III's page (Yuquot). Names heard in videos were only tips: nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n,label='National Register record'): return [label,'https://npgallery.nps.gov/AssetDetail/NRIS/%s' % n]

BATCH={'key':'leads_pxek','label':'Leads: a Yale dormitory, a college on a bluff, a stone library, a church that came through the bombing, a carpenter\'s house and Yuquot','added':'2026-12-08 18:51'}

PLACES=[
N('welch-hall-yale','Welch Hall, Yale','New Haven','ctsw','inst','standing',41.30821,-72.92834,'exact','view','walk','','1891–',
  "A freshman dormitory on Yale's Old Campus, given to Yale in 1891 by the heirs of Harmanus M. Welch, mayor of New Haven from 1860 to 1863, and designed by Bruce Price. It faces College Street and the New Haven Green on one side and the Old Campus on the other. Its ground floor was turned into offices for admissions in 1938 and given back to student rooms in 1962 and 1964, and the building was renovated in 1976 by Herbert S. Newman.",
  look="A Victorian English Collegiate building of Longmeadow freestone, a brown sandstone. The date A.D. 1891 is carved above the first-floor windows at both ends of the College Street front (Wikipedia). It stands next to Phelps Gate. A student residence; interior not checked.",
  hook="The brownstone wall Yale shows the Green.",
  accn="Owned by Yale University and lived in by students. Seen from College Street and the New Haven Green; whether and when the public may walk into the Old Campus was not checked. Street parking and city garages nearby, rules not checked.",
  links=[W('Welch Hall (Yale University)')],
  brick='no',hours='',arch='Bruce Price',archw="Wikipedia: The architect Bruce Price designed the building",
  th=None,thn=None),
N('marycrest-college-davenport','Marycrest College campus','Davenport','ia','inst','standing',41.531,-90.59873,'site','view','drive','','1888–1966',
  "The campus of Marycrest, a Catholic women's college founded in 1939 by the Congregation of the Humility of Mary on a bluff above Davenport's West End. It later became Teikyo Marycrest University and Marycrest International University, and it closed for lack of money in 2002. The campus was listed on the National Register as a district in 2004. Its two oldest buildings were houses before the college came: the Max Petersen House (1888) and the Kuno Struck House (1910). In 2006 a home for older people, Marycrest Senior Campus, was opened in the residence halls, and the campus came under one owner in 2010.",
  look="The Max Petersen House (Clifton Hill), a dark red brick Queen Anne house of 1888 designed by Frederick G. Clausen; the Kuno Struck House (Clifton Manor) of 1910 by Clausen & Clausen, which Wikipedia calls the only Jacobean Revival house in Davenport; Upham Hall of 1939, Collegiate Gothic, by Seth and Arthur Temple; and the dormitories of 1941 to the 1960s, faced in a mottled red brick. The later halls down the slope are plainly modern. The college buildings were built round a rectangular open space at the top of the bluff. Interiors not checked.",
  hook="A closed Catholic college on a bluff, now a home for the old.",
  accn="Private: the old college buildings are housing for older people under one owner. Seen from the streets round the campus, among them West 12th Street; the Putnam Museum and Fejervary Park are on Division Street, its western edge. Street parking, rules not checked.",
  links=[W('Marycrest College Historic District')],
  brick='yes',bcol='red',hours='',
  th=None,thn=None),
N('mcfarlin-library-tulsa','McFarlin Library, University of Tulsa','Tulsa','ok','civic','standing',36.15228,-95.94623,'exact','view','walk','','1929–1930',
  "The library at the head of the University of Tulsa's central \"U\", given by the oilman Robert M. McFarlin and his wife Ida, built in 1929 and dedicated on June 1, 1930. It was the first of three buildings put up that year with the Tyrrell and Phillips buildings, and a local paper calls it the first permanent building on the campus. Henry C. Hibbs of Nashville designed it and Bellows Construction built it. In 1961 dynamite used to open a wall for an air-conditioning tunnel cracked the tower, the west front porch was taken off and three floors of stacks were dug underground round a sunken court; a technology wing was added on the north side in 2007.",
  look="An English Gothic building of sandstone and limestone with walls of solid stone 15 to 24 inches thick and no steel frame, a slate roof, and leaded cathedral glass windows with stained-glass medallions; the central tower once held an electric lift, stairs and a spiral book chute (the library's own history).",
  hook="A Tulsa oilman's stone library that a 1961 blast made ring like a bell.",
  accn="On the University of Tulsa campus at 2933 East 6th Street. The library's own hours page says the building is not open to the general public; visitors from outside the university with library privileges may come in on weekdays, and Special Collections are by appointment. Seen from the campus walks; parking rules not checked.",
  links=[L('McFarlin Library: History of McFarlin Library','https://libraries.utulsa.edu/c.php?g=1478584'),
         L('McFarlin Library: hours','https://libraries.utulsa.edu/hours'),
         L('GTR Newspapers: Iconic McFarlin Library a University of Tulsa Treasure','https://gtrnews.com/iconic-mcfarlin-library-a-university-of-tulsa-treasure/')],
  brick='no',hours='',arch='Henry C. Hibbs',builder='Bellows Construction',
  archw="McFarlin Library's own history: designed by Henry C. Hibbs, a Nashville architect, and built by Bellows Construction",
  th=None,thn=None),
N('first-methodist-church-oklahoma-city','First Methodist Church (First Methodist Episcopal), Oklahoma City','Oklahoma City','ok','worship','standing',35.47243,-97.51563,'exact','view','walk','','1904–',
  "The First Methodist Episcopal Church was organized on June 23, 1889, with seventeen members, and the present church at Northwest 4th Street and Robinson Avenue was dedicated in 1904. The city's marker of 1973 calls it the oldest congregation in Oklahoma City still worshipping where it began, and the first of the large churches built along Robinson Avenue. It was heavily damaged by the bomb that destroyed the Murrah Federal Building across the street on April 19, 1995, was repaired, and reopened on Easter Sunday 1998 with a new education building.",
  look="A red brick church of 1904 on a raised base of rough-faced pale stone, with a corner bell tower and a large rose window (Wikimedia Commons photographs, 2023), and two markers at its entrance: the 89'ers' marker for the 1889 congregation, at the top of the steps, and the Oklahoma City Historical Preservation Commission's marker of 1973 on the wall. It stands beside the Oklahoma City National Memorial. Interior not checked.",
  hook="The 1904 church across the street from the Murrah bombing.",
  accn="At 131 NW 4th Street. HMdb (2021) named The Christ Experience as the tenant of the building, and a 2023 photograph on Wikimedia Commons shows a sign reading First Church; who worships there now and the service times were not checked. Seen from the street and from the National Memorial's grounds. Downtown street parking, rules not checked.",
  links=[L('HMdb: First Methodist Church (Oklahoma City Historical Preservation Commission marker)','https://www.hmdb.org/m.asp?m=175305'),
         L('HMdb: First Methodist Episcopal Church (89ers marker)','https://www.hmdb.org/m.asp?m=175308'),
         L('Retro Metro OKC: First Methodist Church Collection','https://www.retrometrookc.org/collections/first-methodist-church-collection/')],
  brick='yes',bcol='red',hours='',
  th=None,thn=None),
N('moore-house-smyrna','Moore House, Spruance City','Smyrna','de','landmark','standing',39.29593,-75.61413,'site','view','drive','','1868–1869',
  "A two-storey frame house built in 1868 and 1869 by Robert Moore, a house carpenter by the 1870 census, and his wife Mary, at the edge of Spruance City, a suburb laid out between Smyrna and Clayton in the 1860s. The Register form of 1982 calls its plan an unusual offset \"house-on-house\" double pile and thinks its showy shape may have served as an advertisement for the carpenter's trade. The house, its grounds and its early outbuildings were all intact then; it was listed in 1982.",
  look="Clapboarded walls, many gables (the rear attic window pushed up under the eaves into a lancet), a hip-roofed porch on its original turned posts, two front doors, and three diamond-shaped windows on the west side; behind it a frame stable with a small louvered cupola and a board-sided privy with a triangular vent cut in the door (Register form, 1982). The porch had lost its sawn brackets by then. A private home; interior not checked.",
  hook="A carpenter's house that advertised his trade.",
  accn="A private home at 511 West Mount Vernon Street. Seen from the street only; do not go onto the lot. Street parking, rules not checked.",
  links=[NR('82001022'),L('National Register nomination form (1982)','https://npgallery.nps.gov/GetAsset/0a3ec1be-a4f1-423d-9661-6ab20d3dacae')],
  brick='?',hours='',arch='Robert Moore',archw="National Register record: architect Moore, Robert; the form says he was a house carpenter and built it for his family",
  th=None,thn=None),
N('yuquot-friendly-cove','Yuquot (Friendly Cove)','Nootka Island','bc','town','traces',49.59274,-126.62049,'area','boat','boat','','',
  "Yuquot, \"where the wind blows in all directions\", is a village of the Mowachaht people on Nootka Island at the mouth of Nootka Sound, lived in for more than 4,300 years and the capital of the 17 tribes of the Sound. It was made a national historic site in 1923 for the village, its defensive site, the Whalers' Washing House (the shrine where whalers purified themselves before the hunt), the Spanish fort and settlement of 1789 to 1795 and the first English fur-trading post on the coast. It is Indian Reserve No. 1 of the Mowachaht/Muchalaht First Nation, and a handful of people live there.",
  look="From the pier a path leads to the white Roman Catholic church built in 1956 to replace the 1889 church that burned in 1954; it is now a cultural centre, with two stained-glass windows given by Spain for the fort and settlement of San Miguel. The ball field beside it marks the Spanish gardens. Behind the church the beach leads past the graveyard to Jewitt Lake, where a small wooded island once held the Whalers' Shrine. A large totem pole lies on the ground at the east end of the cove. The lighthouse on San Rafael Island is not open, though a walk up to it gives a wide view (the Uchuck III's page). The national historic site also takes in house depressions and other archaeological remains, which are protected.",
  hook="The beach where Spain, Britain and the Mowachaht met in 1789.",
  accn="Reserve land of the Mowachaht/Muchalaht First Nation, whose own page welcomes visitors to Yuquot and says the landing fees are posted on the Explore Nootka site (the fees were not checked). Reached by water only: the MV Uchuck III sails from Gold River on Wednesdays or Saturdays between June and September, about two and a half hours each way (its own page). Stay on the paths and treat the graves, house sites and other remains with respect.",
  links=[W('Yuquot'),L('Canada\'s Historic Places: Yuquot National Historic Site of Canada','https://historicplaces.ca/en/rep-reg/place-lieu.aspx?id=15442'),
         L('Mowachaht/Muchalaht First Nation: Community','https://www.mmfn.ca/community/'),
         L('Get West (MV Uchuck III): Visiting Historic Friendly Cove','https://getwest.ca/discover/visiting-friendly-cove')],
  brick='no',hours='',
  th=None,thn=None),
]

PIN_NOTES={
 'welch-hall-yale':"Wikipedia's coordinate, moved onto the long gabled building on College Street just south of the domed corner towers of Phelps Gate, seen on the 2023 Connecticut aerial.",
 'marycrest-college-davenport':"Wikipedia's coordinate for the historic district; on the aerial it falls among the trees at the middle of the campus, between its buildings, so the pin marks the campus, not one building.",
 'mcfarlin-library-tulsa':"OpenStreetMap's point for the library, on the building at the east head of the long lawn (the \"U\") seen on the aerial; an address lookup of 2933 East 6th Street had put it on the road.",
 'first-methodist-church-oklahoma-city':"OpenStreetMap's point for the church, on the cross-shaped gabled building seen on the aerial; HMdb's marker position is about 60 m away to the southwest.",
 'moore-house-smyrna':"An address lookup of 511 West Mount Vernon Street; on the aerial it falls on a house among trees on the south side of the street, not checked closer.",
 'yuquot-friendly-cove':"Wikipedia's coordinate fell in forest; moved onto the open ground of the village above the beach at the head of the cove, west of the pier, seen on the satellite picture. The church was not picked out, so the pin marks the area.",
}
