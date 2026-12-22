# Historic mansions, Michigan: the rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked and
# that still stand. Five in Detroit and Grosse Pointe Park (Wells, Ransom Gillis, Freer, Hecker, John B. Ford), Fair Lane in
# Dearborn and Meadow Brook Hall in Rochester Hills.
# Read from Wikipedia, the National Register records, SAH Archipedia, Clio, Historic Detroit, Detroit1701, DBusiness, and the
# pages of Meadow Brook Hall, the Henry Ford Fair Lane Estate, Wayne State University, and Katie Doelle's histories of Grosse Pointe houses.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_mich','label':'Historic mansions, Michigan','added':'2026-12-22 16:52'}

PLACES=[
N('william-h-wells-house-detroit','William H. Wells House (Wells Castle)','Detroit','mi','mansion','standing',42.34018,-83.01914,'exact','view','drive','','1889',
  'A big Romanesque house designed by William Henry Miller, called Cornell University\'s first student of architecture. The heirs of William Croul owned the lot when it was built; the lawyer William H. Wells moved in soon afterwards and bought it in 1900. The University of Detroit had it from 1966, and it was refurbished in 2000. Wikipedia, the Register record and Detroit1701 date it 1889; DBusiness, writing of its sale, says 1886.',
  look='Two and a half stories of coursed, rock-faced stone under a slate roof, laid out unevenly on purpose, with a round turret at one corner whose cone-shaped roof curves inward. A carriage house of red brick and clapboard went up behind it about two years later. The Bagley house, another Romanesque Revival house, was built on the same block. Interior not checked.',
  hook='A rock-faced castle on Jefferson by Cornell\'s first architecture student.',
  accn='Privately owned and not open; 2931 East Jefferson Avenue. Look from the sidewalk on Jefferson. It was offered for lease after its last sale, and its present use was not confirmed.',
  links=[W('William H. Wells House'),NR('85002949','Wells, William H., House'),['Detroit1701: William H. Wells Home','https://www.detroit1701.org/Wells%20Home.html'],['DBusiness: historic Wells Castle sold','https://www.dbusiness.com/daily-news/exclusive-historic-wells-castle-in-detroit-sold-available-for-lease/']],
  conf='mixed', brick='?', arch='William Henry Miller', builder='The Vinton company', archw='Wikipedia: designed by William Henry Miller and constructed in 1889 by the Vinton company; the National Register record names William H. Miller'),

N('ransom-gillis-house-detroit','Ransom Gillis House','Detroit','mi','mansion','standing',42.34396,-83.05252,'exact','view','drive','','1876–1878',
  'Built for the dry goods merchant Ransom Gillis for $12,000, this house brought the Venetian Gothic style to Detroit. It fell from a family house to a rooming house after 1919, had a shop front stuck on in the 1930s, and stood empty from the mid-1960s. Three tries at saving it failed before it was renovated in seven months in 2015 for a television series, and shown to the public that November 1. The carriage house behind it, gone since 1935, was the first home of Pewabic Pottery, in 1903.',
  look='A red brick house whose corner turret stands on an ornate stone post, with stone flowers carved at its base and five bands of tile in bright blue, red, yellow and brown. Carved dark wood columns at the porch and a steep slate roof with iron cresting. The inside was remade in 2015, not restored, and is now two homes. Brush Park has other survivors of the same years within a few blocks.',
  hook='Fifty years a wreck, then finished in seven months.',
  accn='Two private homes, not open; 205 Alfred Street, on a corner. Look from the sidewalk. Street parking.',
  links=[W('Ransom Gillis House'),['Historic Detroit: Ransom Gillis House','https://historicdetroit.org/buildings/ransom-gillis-house'],['Clio: Ransom Gillis House','https://theclio.com/web/entry?id=25058'],['AOL: a condo in the Ransom Gillis House for sale','https://www.aol.com/condo-detroit-ransom-gillis-house-223912987.html']],
  conf=None, brick='yes', bcol='red', arch='Henry T. Brush; George D. Mason', archw='Wikipedia: designed by Henry T. Brush and George D. Mason; Historic Detroit has Mason as Brush\'s young assistant'),

N('charles-lang-freer-house-detroit','Charles Lang Freer House','Detroit','mi','mansion','standing',42.36189,-83.06613,'exact','open','drive','','1890–1892',
  'Charles Lang Freer, who made his money building railroad cars and gave the nation the Freer Gallery of Art, had Wilson Eyre design this house in 1890 after admiring the shingled summer cottages of Newport. It was finished in 1892 with his pictures in mind. In 1904 he bought Whistler\'s Peacock Room and had Eyre fit it into the carriage house; it is now in Washington. A child development institute took the house in the early 1920s and is still there, as part of Wayne State University.',
  look='A first story of hard blue limestone, now discolored, with dark, close-set oak shingles above it, a big triangular gable and dormers, and a chimney at each end. The porches, once open, are closed in. Inside are 22 rooms and 12 fireplaces, seen only on event days. The garden, renewed in 2018, is open to walk in. Colonel Hecker\'s limestone house is next door on the Woodward corner.',
  hook='The house that once held the Peacock Room.',
  accn='Wayne State University, 71 East Ferry Street. The institute\'s page says the garden is open daily to the public, and the house opens now and then for lectures, exhibits and guided tours, with two events a year at $15; telephone 313-664-2500. It names Wayne State Lot 35, 5555 John R Street, for parking. A preschool works here, so keep to the garden and the front.',
  links=[W('Charles Lang Freer House'),NR('71000426','Freer, Charles Lang, House'),['Wayne State University: the Freer House','https://mpsi.wayne.edu/freer']],
  conf=None, brick='?', hours='Garden daily; the house only at lectures, exhibits and tours, about two events a year',
  arch='Wilson Eyre', archw='Wikipedia: in 1890 Freer contracted with Wilson Eyre to design a home in Detroit; the National Register record names Eyre first'),

N('col-frank-j-hecker-house-detroit','Col. Frank J. Hecker House (Tierney Alumni House)','Detroit','mi','mansion','standing',42.36154,-83.06684,'exact','view','drive','','1888–1892',
  'Frank J. Hecker, partner of Charles Freer in the Peninsular Car Company, had this French château built on Woodward Avenue after the pattern of Chenonceaux. Presidents McKinley and Hayes were guests. After his death in 1927 it was a rooming house for students, then from 1947 a music store and lesson rooms, then law offices. Wayne State University bought it in 2014. Wikipedia has work starting in 1888; Historic Detroit says it was built between 1889 and 1892.',
  look='Indiana limestone, with big round towers at the corners under cones of gray slate, Flemish dormers in the steep roof and a columned porch wrapped round it. The carriage house shows from Woodward. Inside, by Historic Detroit\'s account, are Siena marble, white oak, mahogany and fireplaces of Egyptian marble.',
  hook='A Loire château on Woodward Avenue.',
  accn='Wayne State University\'s alumni house, 5510 Woodward Avenue at East Ferry. The university\'s page says it is currently not open for public tours or events, to preserve it. Look from the sidewalks of Woodward and Ferry.',
  links=[W('Col. Frank J. Hecker House'),NR('71000427','Hecker, Col. Frank J., House'),['Wayne State University: Tierney Alumni House','https://alumni.wayne.edu/about/tierney-house'],['Historic Detroit: Col. Frank J. Hecker House','https://historicdetroit.org/buildings/col-frank-j-hecker-house']],
  conf='mixed', brick='no', bcol='none', arch='Scott, Kamper and Scott', archw='Wikipedia: Hecker hired the firm of Scott, Kamper & Scott, which included Louis Kamper; the National Register record names Kamper alone'),

N('john-b-ford-house-grosse-pointe-park','John B. Ford House','Grosse Pointe Park','mi','mansion','standing',42.36736,-82.92417,'exact','view','drive','','1903; moved 1928',
  'John B. Ford had Alpheus Chittenden design this limestone house for the riverfront at 8192 East Jefferson Avenue in Detroit, in 1903 by one account and 1904 by Wikipedia\'s list. In 1928 Frederick and Esther Ford had it taken apart, carried about four and a half miles by truck and put up again on Windmill Pointe, under Charles Kotting, once Chittenden\'s partner. A local story says it went by barge; the historian of the neighborhood says it did not. The Fords lived in it there from 1929 to 1951.',
  look='A big formal limestone house with corner blocks, a bracketed cornice and a green tile roof, as a local history describes it, with its back to the water. Interior not checked.',
  hook='A limestone mansion that moved by truck in 1928.',
  accn='A private house, not open; 15520 Windmill Pointe Drive. Look only from the street, and do not go up the drive.',
  links=[['Katie Doelle: 15520 Windmill Pointe','https://katiedoelle.com/historical-architecture-of-grosse-pointe-15520-windmill-pointe/'],['Katie Doelle: relocated houses of Grosse Pointe, part 1','https://katiedoelle.com/historical-architecture-of-grosse-pointe-relocated-part-1/'],W('List of historic mansions in the United States')],
  conf='mixed', brick='no', bcol='none', arch='Alpheus W. Chittenden', archw='Katie Doelle\'s history of the house and Wikipedia\'s list of mansions both name Alpheus W. Chittenden'),

N('fair-lane-dearborn','Fair Lane (Henry Ford Estate)','Dearborn','mi','mansion','standing',42.31409,-83.23259,'exact','open','walk','','1913–1915',
  'Henry and Clara Ford\'s house on the River Rouge, finished in 1915. Frank Lloyd Wright\'s office began the design and Marion Mahony Griffin carried it on; the Fords then dismissed her for William Van Tine, who gave it English manor details, and Joseph French saw it through. Thomas Edison laid the cornerstone of the powerhouse, which ran on the dammed river and supplied part of Dearborn too. The estate went to the University of Michigan in 1957, closed to the public in 2010, and has been under restoration since a trust took it over in 2013.',
  look='A long limestone house of 56 rooms, half Prairie and half castle, with a stone powerhouse and garage, the dam, a boathouse in a made cliff, and Jens Jensen\'s gardens: the drive winds through woods until the house comes into view all at once, and one long meadow is lined up with the midsummer sunset. The insides of the house and the powerhouse are closed for now.',
  hook='A powerhouse with a cornerstone laid by Edison.',
  accn='1 Fair Lane Drive, run by the Henry Ford Fair Lane Estate, a nonprofit. The gardens and grounds are free. Free parking across Fair Lane Drive. No restrooms, no pets but service animals, no drones, and bicycles only on the drive. The house, powerhouse and garage are closed for restoration, apart from members\' events, some concerts and a showcase in May; the estate says it will reopen in 2027. Hours from its own visit page.',
  links=[W('Fair Lane'),NR('66000399','Fair Lane'),['Henry Ford Fair Lane Estate: visit','https://henryfordfairlane.org/visitus'],['Henry Ford Fair Lane Estate: questions and answers','https://henryfordfairlane.org/faqs']],
  conf=None, brick='no', bcol='none', hours='Gardens and grounds daily 8 a.m. to 6 p.m.; house and powerhouse closed for restoration until 2027',
  arch='Marion Mahony Griffin; William Van Tine; Joseph Nathaniel French', archw='Wikipedia: Griffin revised and completed Wright\'s first design, William H. Van Tine added English manor details, and Joseph Nathaniel French worked on the final stages; the National Register record names Van Tine'),

N('meadow-brook-hall-rochester-hills','Meadow Brook Hall','Rochester Hills','mi','mansion','standing',42.67223,-83.2017,'exact','open','drive','','1926–1929',
  'Matilda Dodge Wilson, widow of the car maker John Dodge, and her second husband Alfred Wilson built this 110-room Tudor Revival house on the farm Dodge had bought as a country retreat. It cost about $4 million, took some 400,000 bricks, and opened with a housewarming in the fall of 1929 to which about 850 people came. The organ, the elevator and most of the windows had been meant for a house the Dodges never finished. The Wilsons gave the estate in 1957 to start what is now Oakland University. It is a National Historic Landmark.',
  look='A long, many-gabled house of stone, brick and half-timber, 88,000 square feet, with ceilings and stonework by Corrado Parducci. Much of the Wilsons\' own collection is still in the rooms: paintings by Van Dyck, Reynolds, Constable and Gainsborough, Tiffany glass and Rookwood pottery. In the grounds is Knole Cottage, a six-room miniature playhouse of 1926.',
  hook='A Dodge fortune in 110 rooms, windows second-hand.',
  accn='350 Estate Drive, on the Oakland University campus; free parking. Tour tickets are sold online ahead only, from $16 to guide yourself and $20 guided when read. A grounds pass, $2 to $4, is sold at the visitor center. Tour days change through the year: no tours in January, and the house shuts from about December 23 to January 1. Hours from the Hall\'s own questions page.',
  links=[W('Meadow Brook Hall'),NR('79001166','Meadow Brook Farms'),['Meadow Brook Hall: questions and answers','https://meadowbrookhall.org/faq/'],['Meadow Brook Hall: visit','https://meadowbrookhall.org/visit'],['SAH Archipedia: Meadow Brook Hall','https://sah-archipedia.org/node/15245']],
  conf=None, brick='?', hours='Gardens and grounds daily 9 a.m. to 4:30 p.m.; house tours by online ticket on set days, none in January',
  arch='William E. Kapp; Smith, Hinchman and Grylls', archw='Wikipedia: designed by William Kapp of the firm Smith, Hinchman & Grylls; the National Register record names both'),
]

PIN_NOTES={
 'william-h-wells-house-detroit':'OpenStreetMap building named William H. Wells House, checked on the aerial.',
 'ransom-gillis-house-detroit':'Address point for 205 Alfred Street; the aerial shows it on the dark-roofed old house at the street corner, among new row houses.',
 'charles-lang-freer-house-detroit':'OpenStreetMap building named Charles Lang Freer House, checked on the aerial.',
 'col-frank-j-hecker-house-detroit':'OpenStreetMap building named Tierney Alumni House, checked on the aerial.',
 'john-b-ford-house-grosse-pointe-park':'Address point for 15520 Windmill Pointe Drive; the aerial shows it on a large house with a green roof, as the history of the house describes.',
 'fair-lane-dearborn':'OpenStreetMap building named Fair Lane, checked on the aerial.',
 'meadow-brook-hall-rochester-hills':'OpenStreetMap building named Meadow Brook Hall, checked on the aerial.',
}
