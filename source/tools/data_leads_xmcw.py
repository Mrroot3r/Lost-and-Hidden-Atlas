# December 9, 2026: places taken from the leads queue, each checked in sources opened for this batch: Wikipedia for the two
# Northfield covered bridges; the National Register record and nomination form for the Town Clock Building in Dubuque; the
# 1983 nomination of Lexington's Downtown Commercial District and Wikipedia's summary of it for the Northern Bank Building;
# Wikipedia, the Father Pitt architecture blog and a 2026 Commons photograph for the Western Pennsylvania School for Blind
# Children. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NRR(ref,t): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref]

BATCH={'key':'leads_xmcw','label':'Leads: two Northfield covered bridges, a Dubuque clock building, a Lexington bank block and a Pittsburgh school for the blind','added':'2026-12-09 12:51'}

PLACES=[
N('upper-cox-brook-covered-bridge','Upper Cox Brook Covered Bridge','Northfield','vtc','landmark','standing',44.17361,-72.65528,'exact','public','drive','','1872',
  "The westernmost of three covered bridges on Cox Brook Road west of Northfield Falls, and one of five 19th-century covered bridges left in the town. A queen post truss bridge over Cox Brook, a branch of the Dog River; Wikipedia files it among bridges finished in 1872. It was listed on the National Register in 1974. Hurricane Irene's flood on August 28, 2011 drove a tree up through it into the roof and washed out the road, but it reopened within two weeks.",
  look="A short wooden bridge with vertical board siding and a metal gabled roof; the two 51.5-foot trusses are set askew, so the bridge is a parallelogram in plan. Steel beams under the plank deck now carry the load, and the abutments are faced or rebuilt in concrete. An open strip under the eaves and long slot windows in the sides.",
  hook="The third covered bridge on one short road.",
  accn="On Cox Brook Road, a public road, a little west of the Northfield Falls and Lower Cox Brook bridges, just west of VT Route 12. Still carries traffic, one lane: drive or walk through and watch for cars. Pull off only where the shoulder allows.",
  links=[W('Upper Cox Brook Covered Bridge')],
  brick='no',bcol='none',
  apart='northfield-falls-covered-bridge: that entry is the Northfield Falls and Lower Cox Brook bridges, about 350 m east; this is the third bridge on the road'),
N('slaughter-house-covered-bridge','Slaughter House Covered Bridge','Northfield','vtc','landmark','standing',44.16854,-72.65453,'exact','public','drive','','1872',
  "Built in 1872 to carry Slaughterhouse Road over the Dog River just outside Northfield Falls; the dead-end road once led to the slaughterhouse it is named for. A single-span queen post truss bridge, one of five 19th-century covered bridges left in the town, and listed on the National Register in 1974.",
  look="A one-lane wooden bridge with 59.5-foot trusses on dry-laid stone abutments, vertical board siding that wraps into the portals, an open strip under the roof, and gable ends cut in a reverse ogee curve. Wikipedia notes its 8-ton limit suggests the deck was strengthened with steel beams in the 20th century, which no document confirms.",
  hook="Covered bridge on a dead-end road named for a slaughterhouse.",
  accn="Slaughterhouse Road, a public dead-end road a short way west of VT Route 12 just south of Northfield Falls. Drive or walk through; one lane, 8-ton limit.",
  links=[W('Slaughter House Covered Bridge')],
  brick='no',bcol='none'),
N('town-clock-building-dubuque','Town Clock Building','Dubuque','ia','civic','standing',42.50103,-90.66764,'site','view','walk','','1872–1873',
  "The three-story Italianate commercial block that carried Dubuque's town clock and its wooden tower from 1873 until 1970. It went up after the first clock's building collapsed in May 1872; Fridolin J. Heer Sr. and Edward Naescher designed it, with L. T. Farwell as general contractor, and the Times wrote of a brick front with elaborate stone trimmings. In 1970 the clock was taken off and moved to the new Town Clock Plaza a block away, where it was rededicated on a tall tower in August 1971. The building was listed on the National Register in 2002.",
  look="A 51-foot-wide brick block on a stone foundation with two storefronts of unequal width: the wider north one held the clock tower's supports in the front centre of the plan. A 2018 photograph on Wikimedia Commons shows the front in red brick with pale stone window heads and trim above a modern glass shopfront; the nomination (2001) describes the rear wall as soft-fired red brick in running bond. The tower is gone. Present use and interior not checked.",
  hook="The building the town clock stood on for almost a century.",
  accn="823 to 825 Main Street, downtown Dubuque, a block from the Town Clock in Town Clock Plaza. Privately owned shops and offices as far as known: look from the sidewalk. Street parking and city ramps downtown.",
  links=[NRR('01001488','Town Clock Building'),L('National Register nomination: Town Clock Building (2001)','https://npgallery.nps.gov/GetAsset/c60d93c7-3802-429d-a900-6fd7b6d8dcc4')],
  brick='yes',bcol='red',
  arch='Fridolin J. Heer; Edward Naescher',builder='L. T. Farwell',archw='National Register record and nomination: designed by Fridolin J. Heer Sr. and Edward Naescher, L. T. Farwell general contractor',
  apart='town-clock-dubuque: that entry is the clock and its 1971 tower in Town Clock Plaza; this is the building it first stood on'),
N('northern-bank-building-lexington','Northern Bank Building','Lexington','ky','civic','standing',38.04842,-84.49771,'exact','view','walk','','1889–1890',
  "A Victorian commercial block on West Short Street built in 1889–90 to the design of H. L. Rowe, and named for the Northern Bank of Kentucky (1835–1899), for years the largest bank in Lexington. The 1983 nomination of the Downtown Commercial District says it had a picturesque skyline and some of the most fanciful stone carving in town; about 1965 the eastern section was remodelled and lost its conical corner tower and roof features. It counts toward the district on the National Register.",
  look="The western half keeps its carved stone and upper floors nearly intact, the nomination says, apart from a remodelled first floor; the eastern half was stripped about 1965. The parapet seen in old photographs is gone. A bar, Parlay Social, was in it in 2013; present use and interior not checked.",
  hook="Fanciful 1890 stonework, half of it stripped in the 1960s.",
  accn="249 to 267 West Short Street, downtown Lexington. Private shops and businesses: look from the sidewalk. Street parking and city garages downtown.",
  links=[L('National Register nomination: Downtown Commercial District, Lexington (1983)','https://npgallery.nps.gov/GetAsset/37aa3050-6b82-4657-97a8-b9f274ddd8df'),W('Downtown Commercial District (Lexington, Kentucky)'),
         L('Lexington History Museum: Northern Bank of Kentucky (1835–1899)','https://www.wiki.lexhistory.org/node/397'),L('The Kaintuckeean: Short and Upper Streets, ca. 1898','https://www.thekaintuckeean.com/?p=642')],
  conf='mixed',brick='?',
  arch='H. L. Rowe',archw='Downtown Commercial District nomination (1983): built 1889-90 to the design of H. L. Rowe'),
N('western-pennsylvania-school-for-blind-children','Western Pennsylvania School for Blind Children','Pittsburgh','paw','inst','standing',40.44981,-79.95309,'site','view','walk','','1894',
  "The school was chartered in 1887, and in 1894 it built its permanent home in Oakland, one of the first large institutional buildings in that district, to a design by George S. Orth. It still serves the school it was built for, a private chartered school for children who are blind or visually impaired; a sky bridge over North Bellefield Avenue was added in 2017–18 to join its buildings.",
  look="A long three- and four-story building with stepped gables, dormers and a row of round arches at the entrance, its tan brick banded with darker red-brown stripes; the stripes were copied on the school's newer additions. Interior not checked.",
  hook="Striped brick school of 1894, still a school for the blind.",
  accn="201 North Bellefield Avenue at Bayard Street, Oakland. A working school: look from the sidewalk; a marker on Bayard Street in front honours a founder. Metered street parking.",
  links=[W('Western Pennsylvania School for Blind Children'),L('Father Pitt: Western Pennsylvania School for Blind Children, Oakland','https://fatherpitt.com/?p=19983'),
         L('Wikimedia Commons photograph, February 3, 2026','https://commons.wikimedia.org/wiki/File:Western_Pennsylvania_School_for_Blind_Children,_Oakland,_Pittsburgh,_2026-02-03.jpg')],
  brick='some',bcol='mixed',
  arch='George S. Orth',archw='Father Pitt (Pittsburgh architecture blog): George S. Orth was the architect of this school, built in 1894'),
]

PIN_NOTES={
 'upper-cox-brook-covered-bridge':'Wikipedia article coordinate; it falls where the road crosses the brook on the aerial.',
 'slaughter-house-covered-bridge':'Wikipedia article coordinate, moved about 24 m onto the bridge roof seen where the road crosses the river on the aerial.',
 'town-clock-building-dubuque':'Wikipedia\'s coordinate, which marks the building at 823 to 825 Main Street (the clock\'s own entry is in Town Clock Plaza).',
 'northern-bank-building-lexington':'Address lookup of 249 West Short Street.',
 'western-pennsylvania-school-for-blind-children':'Wikipedia article coordinate.',
}
