# December 22, 2026: places taken from the leads queue, each checked in sources opened for this batch: Wikipedia
# (Marlboro Psychiatric Hospital, Montauk Manor, Madison East High School, Palatine German Frame House), the Monmouth
# County Park System's Big Brook Park page, Montauk Manor's own site, the National Register records (Montauk Manor,
# Palatine German Frame House, Carpenter Hotel Historic District) and the Carpenter Hotel form of 2012, Cowboy State
# Daily (2023), HMdb (Wohleben House marker), Lost New England and Buildings of New England (Vanderbilt Hall), Waymarking
# and GPSmyCity (First Presbyterian, Wichita). Names heard in videos were only tips: nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_bkzr','label':'Leads: a state hospital\'s numbered graves, Montauk Manor, Madison East High, Yale\'s Vanderbilt Hall, a Wichita stone church, a 1760 Palatine frame house and a Wyoming gold-camp hotel','added':'2026-12-22 05:53'}

PLACES=[
N('marlboro-state-hospital-cemetery','Marlboro State Hospital Cemetery','Marlboro Township','njc','burial','standing',40.33528,-74.23028,'area','public','walk','','1931–1998',
  'The burying ground of the Marlboro Psychiatric Hospital, a state hospital of cottages begun in 1929, opened in 1931 and closed on July 1, 1998; every hospital building, tunnel and road was gone by early 2015. The cemetery was laid out with the hospital and opened with it. Patients with no family to claim them were buried by the state in numbered plots, each with a marker bearing only its number: the first 600 of concrete, the later ones of thin metal, 924 graves in all. In 1991 the state built a raised stone dais carrying the names and plot numbers in brass frames, so visitors could find a grave.',
  look='Rows of small numbered markers and the round stone platform of 1991 with the names and numbers set in brass, on County Route 520 across from the hospital\'s old main entrance. Nothing of the hospital itself is left; its grounds across the road are now the Bradevelt Station section of Big Brook Park, open meadow and woods with a marked trail loop.',
  hook='Nine hundred graves marked only by numbers, all that is left of a state hospital.',
  accn='Within Big Brook Park, Monmouth County Park System. The park opens at 7 a.m. daily all year; its page lists the closing time by season; parts of the park are open for deer hunting in season (the park lists the dates). Parking in the park\'s lots off Route 520; the Bradevelt Station section, the old hospital grounds, is reached by the paved drive just east of the park\'s main entrance at 521 Route 520. Be respectful: these are graves.',
  links=[W('Marlboro Psychiatric Hospital'),L('Monmouth County Park System: Big Brook Park','https://www.monmouthcountyparks.com/page.aspx?ID=2549')],
  brick='?',hours='Opens 7 a.m. daily; closes 5:30 p.m. to January 24, 6 p.m. to February 21, 6:30 p.m. to March 13',
  conf=None,th=[40.33427,-74.23377],thn='Big Brook Park lot, Headwaters Trail'),

N('montauk-manor','Montauk Manor','Montauk','nyc','hotel','standing',41.04833,-71.94972,'exact','open','drive','','1926',
  'Carl G. Fisher, the developer of Miami Beach, built this resort hotel in 1926 on the hill above Montauk, as the centre of the resort town he meant to make there. It was designed by Schultze and Weaver, the firm behind the Breakers in Palm Beach and the Waldorf-Astoria in New York, in the Tudor Revival style, four storeys with its public rooms on the ground floor. It is now a condominium hotel of 140 apartments, and it was listed on the National Register in 1984.',
  look='A large four-storey Tudor Revival hotel on its own hill at 236 Edgemere Street. The hotel takes guests and has a restaurant, Monte\'s at the Manor; whether non-guests may walk through the public rooms was not found, and the interior was not checked.',
  hook='Carl Fisher\'s Tudor castle for the Miami Beach of the North.',
  accn='A working condominium hotel, privately owned (Montauk Manor, 236 Edgemere Street, telephone 631-668-4400 on its site). Seen from Edgemere Street; rooms by reservation. Parking for guests; other parking not checked.',
  links=[W('Montauk Manor'),L('Montauk Manor','https://www.montaukmanor.com/'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/84002995')],
  brick='?',hours='?',arch='Schultze and Weaver',archw='Wikipedia and the National Register record: designed by Schultze and Weaver',
  conf=None,th=None,thn=None),

N('madison-east-high-school','Madison East High School','Madison','wi','school','standing',43.09745,-89.35419,'site','view','drive','','1922',
  'The oldest public high school still working in Madison, established in 1922 and built that year to designs by the architect Frank Riley in the Collegiate Gothic style. Additions followed in 1925, 1932, 1938–1939 and 1962–1963, and an indoor "mall" of lockers was built with bricks from the older building when the school grew. A large renovation began in 2022.',
  look='A Collegiate Gothic school at 2222 East Washington Avenue. A working school: look from the street; interior not checked.',
  hook='Madison\'s oldest working high school, Collegiate Gothic of 1922.',
  accn='Madison Metropolitan School District. A working school, not open to visitors: see it from East Washington Avenue. Street parking rules not checked.',
  links=[W('Madison East High School')],
  brick='?',hours='',arch='Frank Riley',archw='Wikipedia: Madison East was built by architect Frank Riley in 1922',
  conf=None,th=None,thn=None),

N('vanderbilt-hall-yale','Vanderbilt Hall, Yale','New Haven','ctsw','school','standing',41.30792,-72.92908,'exact','view','walk','','1894',
  'A four-storey Collegiate Gothic dormitory closing the south side of Yale\'s Old Campus on Chapel Street, completed in 1894. Cornelius Vanderbilt II gave it in memory of his eldest son, William Henry Vanderbilt II, who died of typhoid in 1892 while a student here, and spared no expense: it cost about a million dollars, and the Springfield Republican called it the costliest and most magnificent college dormitory in America. The architect was Charles C. Haight, whose work here brought him later Yale commissions. South College and the Athenaeum of the Old Brick Row were pulled down in 1893 to make room for it.',
  look='The long Gothic front on Chapel Street with its central archway into the Old Campus; the prized Vanderbilt room is the one above the arch. A first-year residence; interior not checked.',
  hook='A Vanderbilt\'s million-dollar memorial to a son, and a gateway to Yale.',
  accn='Owned by Yale University and lived in by students. Seen from Chapel Street and the New Haven Green; whether and when the public may walk into the Old Campus was not checked. Street parking and city garages nearby, rules not checked.',
  links=[L('Lost New England: Vanderbilt Hall','https://lostnewengland.com/tag/yale-university/page/4/'),L('Buildings of New England: Vanderbilt Hall','https://buildingsofnewengland.com/tag/vanderbilt-hall-yale/'),W('Old Campus')],
  brick='?',hours='',arch='Charles C. Haight',archw='Lost New England and Buildings of New England: designed by Charles C. Haight',
  conf=None,th=None,thn=None),

N('first-presbyterian-church-wichita','First Presbyterian Church','Wichita','ks','worship','standing',37.69456,-97.33610,'exact','view','walk','','1910–1912',
  'Wichita\'s first Presbyterian congregation began with a Sunday school and worship in a frame building, then laid the cornerstone of a brick church at First Street and Broadway on July 4, 1876. Plans for the present Gothic church were made in 1906; its cornerstone was laid on November 13, 1910, and it was finished in the spring of 1912, with the first sermon in the sanctuary on April 7, 1912. The Cleveland firm of Badgley and Nicklas designed it in limestone. A three-storey limestone education wing by the local architect Glenn Thomas was added in 1936.',
  look='A limestone Gothic Revival church at 525 North Broadway. Inside, by GPSmyCity\'s account, a vaulted sanctuary with clustered stone columns and stained glass showing moments of the city\'s history; interior not checked.',
  hook='A limestone Gothic church of 1912 by a Cleveland firm.',
  accn='An active Presbyterian church. Seen from North Broadway; service times were not found on a page of the church\'s own. Street parking rules not checked.',
  links=[L('Waymarking: First Presbyterian Church, Wichita','https://www.waymarking.com/waymarks/WMH0JR_First_Presbyterian_Church_Wichita_KS'),L('GPSmyCity: First Presbyterian Church','https://www.gpsmycity.com/attractions/first-presbyterian-church-50135.html')],
  brick='no',hours='?',arch='Badgley and Nicklas',archw='Waymarking (quoting the church\'s history) and GPSmyCity: designed by the Cleveland firm of Badgley and Nicklas',
  conf=None,th=None,thn=None),

N('wohleben-house-herkimer','Wohleben House (Palatine German Frame House)','Herkimer','mohw','house','standing',43.02887,-75.04373,'site','view','drive','','c. 1760',
  'A farmhouse of about 1760 from the Palatine German settlement of the Mohawk Valley, one and a half storeys of heavy post-and-beam timber frame under a gable roof, five bays wide and two deep and about 39 by 23 feet. It was listed on the National Register in 2004, and a roadside marker names it the Wohleben House.',
  look='A long low frame farmhouse beside NY 5 at 4217 NY 5, west of Herkimer, with the Wohleben House marker by the road. Seen from the road; interior not checked.',
  hook='A Mohawk Valley Palatine farmhouse from before the Revolution.',
  accn='Who owns it was not found: treat it as a private house and look from NY 5. HMdb puts the marker 0.9 mile west of Route 51, on the left travelling east. Parking on the road shoulder only where it is safe; rules not checked.',
  links=[W('Palatine German Frame House'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/04000282'),L('HMdb: Wohleben House','https://www.hmdb.org/m.asp?m=151329')],
  brick='?',hours='',
  conf=None,th=None,thn=None),

N('carpenter-hotel-atlantic-city-wy','Carpenter Hotel (Miner\'s Delight Inn)','Atlantic City','wy','hotel','standing',42.49452,-108.73276,'site','open','drive','','1904–1935',
  'Nellie Carpenter and her daughter Ellen began a hotel and restaurant here in 1904, in a one-storey log lodge of six rooms and a dining room in the gold camp of Atlantic City. In 1935, when a dredging boom came, they added a two-storey log section and five cabins, and the shed by the lodge was the town\'s first gas station. The hotel kept going after nearly every other business in town shut. After Ellen died in 1961 it was auctioned, and in 1963 Paul and Georgina Newman of New York bought it; their French restaurant, Miner\'s Delight, drew diners from far away until 1997. Since then it has been an inn; in 2023 it was the Miner\'s Delight Inn bed and breakfast.',
  look='A log lodge of 1904 and 1935, four small log cabins joined by a boardwalk, a larger cabin, a log shop, shed and barn, on about an acre and a half by Little Beaver Creek on the dirt roads southwest of the village. The lodge interior was remodelled in the 1960s and after 2006.',
  hook='A 1904 log hotel in a gold camp that became a French restaurant in the sagebrush.',
  accn='A private bed and breakfast; seen from Dexter Avenue and Atlantic City Road, both dirt roads. Rooms by reservation; no page of the inn\'s own was read. Park on the street in Atlantic City.',
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/12001054'),L('Cowboy State Daily: Atlantic City strikes gold again with tourism (2023)','https://cowboystatedaily.com/2023/07/23/cowboy-state-places-historic-atlantic-city-strikes-gold-again-with-tourism'),L('Cowboy State Daily: Miner\'s Delight (2026)','https://cowboystatedaily.com/2026/05/31/when-the-rich-and-famous-flocked-to-miners-delight-for-french-food-in-atlantic-city/')],
  brick='?',hours='?',
  conf=None,th=None,thn=None),
]

PIN_NOTES={
 'marlboro-state-hospital-cemetery':'The coordinate Wikipedia gives for the cemetery from the federal place-name record, given only to the second. On the 2020 aerial it falls in a mown field near Route 520 and the rows of markers could not be picked out, so the pin marks the area only.',
 'montauk-manor':'Wikipedia and National Register coordinate, looked at on the aerial.',
 'madison-east-high-school':'Wikipedia coordinate, looked at on the aerial.',
 'vanderbilt-hall-yale':'OpenStreetMap\'s building for Vanderbilt Hall on Chapel Street, looked at on the aerial.',
 'first-presbyterian-church-wichita':'Address point for 525 North Broadway, looked at on the aerial.',
 'wohleben-house-herkimer':'HMdb\'s position for the roadside marker in front of the house, looked at on the aerial.',
 'carpenter-hotel-atlantic-city-wy':'The district\'s list point, looked at on the aerial.',
}
