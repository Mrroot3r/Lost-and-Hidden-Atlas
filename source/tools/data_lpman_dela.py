# Historic mansions, Delaware: the rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked.
# The Lesley-Travers Mansion in New Castle, the Draper House in Milford, the Green Mansion and the Curtis Mansion in Newark, and Nemours
# near Wilmington.
# Read from Wikipedia, the National Register forms, SAH Archipedia, the Nemours Estate's own pages, Delaware Public Media and
# Delaware Business Now.
from data_b import N
from data_ma import W

def NF(n, t): return ['National Register form: ' + t, 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/' + n + '_text']

BATCH={'key':'lpman_dela','label':'Historic mansions, Delaware','added':'2026-12-22 15:38'}

PLACES=[
N('lesley-travers-mansion-new-castle','Lesley-Travers Mansion (Lesley Manor)','New Castle','de','mansion','standing',39.66077,-75.56969,'exact','ask','drive','','1855',
  'Dr. Allen V. Lesley, a surgeon who was later speaker of the state senate, had this Gothic castle built in 1855. Its drawings came from Thomas and James Dixon of Baltimore. It had comforts few houses knew then: central heating, gas light, speaking tubes, servants\' bells and an alarm system. Caretakers held it from 1881 until the steel man Selden Deemer bought and restored it in 1903. A later buyer sold off the land and let it rot, and people called it Campbell\'s Folly. It was restored again, housed a weekly newspaper\'s office and for a time was an inn called the Fox Lodge.',
  look='A tall, irregular house with a tower, steep slate roofs and cast-iron sills and hood mouldings over the windows. The walls are brick with flush joints, meant from the start to be painted, and are described as stuccoed today. An architectural guide counts thirty-five rooms and ten fireplaces.',
  hook='A Gothic castle with speaking tubes and a burglar alarm, in 1855.',
  accn='Treat it as private: no page was found showing it open as an inn or museum today. It stands back from the streets among trees and later houses, reached by its own drive (123 West 7th Street in one source, 112 West 6th Street in another), and whether it can be seen well from a street was not settled. Do not go up the drive.',
  links=[W('Lesley-Travers Mansion'),NF('73000523','Lesley-Travers Mansion'),['SAH Archipedia: Fox Lodge at Lesley Manor','https://sah-archipedia.org/node/10474']],
  brick='no',
  arch='Thomas and James Dixon', builder='Augustin Van Kirk', archw='National Register form: architects Thomas and James M. Dixon of Baltimore, builder Augustin Van Kirk of Salem, New Jersey'),

N('draper-house-milford','Draper House','Milford','de','house','standing',38.91015,-75.43280,'exact','view','drive','','about 1870; remodelled about 1910',
  'This began about 1870 as a plain five-bay Victorian Gothic frame house, built when Milford was booming on farm crops and shipbuilding. A drawing in an 1885 atlas shows it that way. About 1910 it was dressed up in the newer fashions: a turret at one corner, a cut-off turret at another, and a porch round three sides. From 1948 to 1953 the hospital owned it and nurses lived in it.',
  look='A big frame house on a raised brick foundation, on a wide corner lawn. Look for the round turret that steps in like a telescope under its cone roof, the Palladian window beside it, the shingled dormers, and the Ionic columns of the porch, which bows out round the turret.',
  hook='A house with a telescope for a turret.',
  accn='Private home at 200 Lakeview Avenue, corner of Jefferson Avenue; not open. Look from the sidewalk. Street parking was not checked.',
  links=[W('Draper House (Milford, Delaware)'),NF('82002365','Draper House')],
  brick='?'),

N('green-mansion-newark-de','Green Mansion','Newark','de','house','standing',39.68346,-75.74953,'exact','view','drive','','about 1882; rebuilt behind the front by 2023',
  'David Caskey, who also built the Newark Opera House across the street, put this up about 1882 and faced it in green serpentine, a stone quarried mostly in neighboring Chester County, Pennsylvania, which gave this region its scattering of green buildings. By 1915 a milliner had half of it; later it was offices and apartments. In 2019 the city approved a seven-story hotel on the lot, and the developer said the front and about 60 percent of the side walls would be kept; a university historian called that a cosmetic gesture. The hotel opened in 2023 with the old front built into it.',
  look='A three-story green stone front, finely worked, on Main Street: two-story bay windows at each end, a two-tier porch with jigsawn trim between them, and window lintels in which white and green stones alternate. The sides are brick. Wikipedia says the back was pulled down; the tall hotel rises behind.',
  hook='A green stone house with a seven-story hotel growing out of its back.',
  accn='Part of a hotel at 94 to 96 East Main Street. The front is seen from the public sidewalk at any hour. Parking was not checked; there are city lots downtown.',
  links=[W('Green Mansion (Newark, Delaware)'),NF('83001395','Green Mansion'),['Delaware Public Media: hotel approved, 2019','https://www.delawarepublic.org/delaware-headlines/2019-03-29/historic-green-mansion-in-newark-to-be-impacted-by-7-story-hotel'],['Delaware Business Now: hotel opens, 2023','https://delawarebusinessnow.com/2023/05/hyatt-place-opens-on-newarks-main-street/']],
  brick='?'),

N('curtis-mansion-newark-de','Curtis Mansion','Newark','de','mansion','standing',39.68391,-75.76022,'exact','view','drive','','about 1903',
  'Alfred A. Curtis, one of three brothers whose family ran the Curtis paper mill in Newark, bought a large plot on the street people called Quality Hill in 1899 and built this stone house about 1903. The University of Delaware bought it later. French students lived in it as the Maison Francaise when it was listed on the National Register in the early 1980s, and its English Language Institute has used it since 1992.',
  look='A heavy two-and-a-half-story house of rough-faced stone from Port Deposit, laid in random courses, in the round-arched Richardsonian style. A tower stands at the northeast corner, an arched entry at the southeast, and a porch on Doric posts wraps the northwest corner. The form says the inside was partly changed for student use.',
  hook='A paper-mill fortune in rough stone, on what was called Quality Hill.',
  accn='Owned by the University of Delaware and in use, at 189 West Main Street; not a museum. It sits back from the south side of the street on an open lawn and can be seen from the sidewalk. Campus parking rules were not checked.',
  links=[W('Curtis Mansion'),NF('82002339','Curtis Mansion')],
  brick='no'),

N('nemours-estate-wilmington','Nemours Estate','Wilmington','de','mansion','standing',39.77663,-75.55804,'exact','open','drive','','1909–1910',
  'Alfred I. du Pont had this French palace built for his second wife, Alicia, by the New York architects Carrere and Hastings; the estate says it took just 18 months. He named it for the French town tied to his great-great-grandfather, Pierre Samuel du Pont de Nemours. The Nemours Foundation owns it now, along with the children\'s hospital that shares the grounds. A 39 million dollar renovation ended in 2008.',
  look='A pale Louis XVI house of stucco and limestone over blue stone from Nicholson, Pennsylvania. Wikipedia counts 105 rooms, the estate 77. From the front a formal garden runs a third of a mile: a long pool with 157 jets, a maze, a colonnade, a sunken garden and a round temple with a Diana by Houdon. Inside are a musical clock of about 1785 and a clock made for Marie Antoinette. A garage of 1914 was built for the cars.',
  hook='A piece of Versailles in Delaware, built in 18 months.',
  accn='Owned by the Nemours Foundation. The way in is through the grounds of the Nemours Children\'s Hospital at 1600 Rockland Road; follow the signs. There is a fee and no reservation is needed. The days come from the estate\'s own page; check it before going, as they change by season.',
  links=[W('Nemours Estate'),['Nemours Estate: plan a visit','https://nemoursestate.org/visit.html'],['Nemours Estate: the estate','https://nemoursestate.org/estate.html'],['SAH Archipedia: Nemours','https://sah-archipedia.org/node/10241']],
  brick='no', hours='April 1 to December 30, Tuesday to Sunday 10 a.m. to 5 p.m., last entry 4 p.m.; mansion closes 4:30; closed Saturdays from November 24, and on December 24 and 25',
  arch='Carrère and Hastings', builder='James M. Smyth', archw='SAH Archipedia: built 1909-1910 by Carrere and Hastings, contractor James M. Smyth of Wilmington'),
]

PIN_NOTES={
 'lesley-travers-mansion-new-castle':"OpenStreetMap's outline for the named building, moved 9 m onto the middle of its roof; the satellite picture shows a large house of many roofs among trees, with its own drive.",
 'draper-house-milford':"Found from the National Register form's description of the lot (Lakeview, Jefferson and William streets); the satellite picture shows a large hip-roofed house with dormers on that corner lawn. Map searches for the street number gave a spot 130 m to the southwest, on another block.",
 'green-mansion-newark-de':"OpenStreetMap's outline for the named building; the satellite picture shows its white flat roof at the sidewalk, with the larger building behind it.",
 'curtis-mansion-newark-de':"OpenStreetMap's outline for the English Language Institute, moved 12 m onto the roof; the satellite picture shows one large building on a lawn on the south side of West Main Street.",
 'nemours-estate-wilmington':"OpenStreetMap's outline for the named building, moved 29 m onto the middle of the main roof; the satellite picture shows the long house at the head of its garden axis.",
}
