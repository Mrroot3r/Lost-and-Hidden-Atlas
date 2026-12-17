# Elmira and Chemung County, and Corning, Painted Post, Bath, Hornell, Campbell and Atlanta in Steuben County, New York:
# National Register listings and landmarks the Atlas did not yet have. Elmira: Emmanuel Episcopal (cast concrete made to
# look like stone) and the F. M. Howell box works; Elmira Heights' 1896 village hall; St. Matthew's in Horseheads. Corning:
# the 1930s Gothic armory, the World War Memorial Library and the Centerway Bridge. Painted Post's First Baptist. Bath: the
# 1860 courthouse, the Baptist church, the Ward feed mill and the Erie freighthouse. Hornell's St. Ann's Federation Building;
# the Wood Road truss bridge at Campbell; the Presbyterian church at Atlanta.
# Read from Wikipedia, the National Register records and two forms (St. Matthew's, the Bath Baptist church), the New York
# State Military Museum, The Clio, the Historical Marker Database, courthouses.co, the New York Conference of Mayors and WLEA.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def HM(n, t): return ['Historical Marker Database: ' + t, 'https://www.hmdb.org/m.asp?m=' + n]

BATCH={'key':'stchem_zcgo','label':'Elmira, Corning and Steuben County, New York','added':'2026-12-17 16:25'}

PLACES=[
# ---- Elmira, Elmira Heights and Horseheads ----
N('emmanuel-episcopal-church-elmira','Emmanuel Episcopal Church','Elmira','wny','worship','standing',42.07994,-76.80278,'exact','view','walk','','early 1900s',
  'An Episcopal church in the High Victorian Gothic style. Its walls are cast concrete, moulded on the surface to look like rough-cut stone. The National Register record gives its period as 1900 to 1924; it was listed in 1998.',
  look='A Gothic church whose "stone" is cast concrete: look closely at the blocks to see it. Whether it is still a working parish and whether it opens were not checked; interior not checked.',
  hook='A Gothic church that only pretends to be stone.',
  accn='380 Pennsylvania Avenue. Look from the sidewalk; street parking (not checked).',
  links=[W('Emmanuel Episcopal Church (Elmira, New York)'), NR('98001395','Emmanuel Episcopal Church')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('elmira-heights-village-hall','Elmira Heights Village Hall (1896)','Elmira Heights','wny','civic','standing',42.12950,-76.82140,'site','view','walk','','1896',
  'The village of Elmira Heights had the Elmira firm of Pierce and Bickford, who drew Elmira\'s City Hall and county buildings, design its hall in 1896. Wikipedia calls it an example of the Chateauesque or Northern Renaissance Revival style, and it was listed on the National Register in 1982 for its architecture and its part in local government.',
  look='A Chateauesque village hall of 1896 on East 14th Street. OpenStreetMap now puts the village offices on Elmwood Avenue, so what the old hall is used for today was not checked; interior not checked.',
  hook='A little château for a village government.',
  accn='268 East 14th Street. Look from the street; street parking (not checked).',
  links=[W('Elmira Heights Village Hall'), NR('82003349','Elmira Heights Village Hall')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Pierce & Bickford', archw='National Register record (Pierce, J. H.; Bickford, H. H.) and Wikipedia (Pierce & Bickford)'),

N('fm-howell-company-elmira','F. M. Howell and Company works','Elmira','wny','industry','standing',42.08594,-76.79989,'site','view','walk','','1883–',
  'Fred M. Howell and John Aldrich founded the company in Elmira in 1883 to make wood and strawboard boxes for cigars and shoes; it went on to paperboard boxes, printed labels and wraps, cartons and plastic packaging. The National Register district of 1984 holds five buildings on the bank of the Chemung River: four on the east side of Pennsylvania Avenue and the Brand Building across the street. The record names Pierce and Bickford and Joseph Considine as architects and gives 1896 and 1910 as key years.',
  look='A group of Renaissance Revival factory buildings on both sides of Pennsylvania Avenue, with painted company signs on the Brand Building. Whether the firm still works here was not checked; not open to visitors.',
  hook='Elmira\'s cigar-box factory, still lettered with its name.',
  accn='79 to 105 and 50 Pennsylvania Avenue. Private industrial property: look from the street.',
  links=[W('F. M. Howell and Company'), NR('84002069','F. M. Howell and Company')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Pierce & Bickford; Joseph Considine', archw='National Register record (architects Pierce & Bickford, Cansidine, Joseph)'),

N('st-matthews-episcopal-church-horseheads','St. Matthew\'s Episcopal Church','Horseheads','wny','worship','standing',42.16496,-76.81956,'exact','view','walk','','1866–1867',
  'The parish began in 1862 with seven members meeting in a shop on Main Street. In August 1866 it hired John Cogan of Corning and Peter B. Howell of Horseheads to build a brick Gothic Revival church, finished and dedicated in October 1867 for $8,000, with brick from the Horseheads Brickyard. The steeple was taken down about 1890 when the tower was damaged; a parish house was added beside it in 1965.',
  look='A small brick Gothic church with a central tower, now capped by a pyramid roof where the steeple stood, arched windows with stone sills, and brick corbelling for ornament. Inside, the Register form says the wainscoting, wood doors, chancel furniture, a 1939 font and scalloped ceiling beams with bracketed ends survive. Teal Park and its Zim bandstand are just across Steuben Street. Interior not checked.',
  hook='A church built of Horseheads brick by a builder who later died building the Elmira Reformatory.',
  accn='408 South Main Street at Steuben Street. A working parish: look from the street. The form says the library across South Main has a parking lot. Service times not checked.',
  links=[NR('100001622','Saint Matthew\'s Episcopal Church'), ['National Register form: St. Matthew\'s Episcopal Church','https://npgallery.nps.gov/GetAsset/60cbfa30-c3a9-49d9-8ddc-588f0ce910fa']],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='John Cogan; Peter B. Howell', archw='Register form: "John Cogan of Corning, New York and Peter B. Howell of Horseheads were contracted to build a brick church"'),

# ---- Corning and Painted Post ----
N('corning-armory','Corning Armory (Corning YMCA)','Corning','wny','civic','standing',42.14825,-77.05434,'site','view','walk','','1934–1936',
  'A National Guard armory designed by William Haugaard in the Gothic Revival manner with terra cotta trim, put up in the mid-1930s to replace Corning\'s first arsenal of 1858. Wikipedia gives 1934, the Military Museum 1935 to 1936 and The Clio 1936. The Guard left in 1978, and the YMCA moved in; the building was listed on the National Register in 2003.',
  look='A T-shaped building: the two-story, seven-bay administration front with two lower wings, and the drill shed behind. The Clio and the Military Museum call it the YMCA\'s home, and OpenStreetMap still maps the Corning Community YMCA here; the YMCA\'s own page was not read, and interior was not checked.',
  hook='A Depression-era castle for the Guard that became a gym.',
  accn='127 Centerway. Look from the street; if the YMCA is there, its own rules apply. Parking not checked.',
  links=[W('Corning Armory'), NR('03000411','Corning Armory'), ['New York State Military Museum: Corning, Centerway Armory','https://museum.dmna.ny.gov/armories-arsenals/corning-armory-centerway'], ['The Clio: Corning Armory (YMCA)','https://theclio.com/entry/70481']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='William Haugaard', archw='National Register record (Haugaard, William), Wikipedia and the New York State Military Museum'),

N('world-war-memorial-library-corning','World War Memorial Library (Corning City Club)','Corning','wny','civic','standing',42.14170,-77.05518,'exact','view','walk','','1897–1929',
  'Built in 1897 as the clubhouse of the Corning City Club, to designs by Pierce and Bickford of Elmira, and damaged by fire in 1926. Corning wanted a war memorial and its library had outgrown the top floor of City Hall, so the club building was remodelled as the World War Memorial Library for the city\'s First World War dead; the marker says it opened on Memorial Day 1929, The Clio says 1930. The library moved out in 1975.',
  look='A two-and-a-half-story brick building, Colonial and Classical Revival, at Pine and West First streets, with a marker of 2021 in front. Wikipedia names Palmer Rogers of New York for the remodelling, the marker "Pierce & Dockstader". What it is used for now was not checked; not known to be open.',
  hook='A gentlemen\'s club that burned and came back as a war memorial library.',
  accn='149 Pine Street (the marker gives 147). Look from the sidewalk; street parking (not checked).',
  links=[W('World War Memorial Library'), NR('95000361','World War Memorial Library'), HM('282131','War Memorial Library'), ['The Clio: World War Memorial Library','https://www.theclio.com/entry/70578']],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='Pierce & Bickford; Palmer Rogers', archw='National Register record (Pierce and Bickford; Rogers, Palmer) and Wikipedia; the marker of 2021 says the 1920s redesign was by Pierce & Dockstader'),

N('centerway-bridge-corning','Centerway Bridge','Corning','wny','landmark','standing',42.14586,-77.05363,'exact','public','walk','','1921',
  'A concrete arch bridge of seven 92-foot spans, 752 feet long, over the Chemung River, designed by the concrete bridge engineer Abraham Burton Cohen and finished in 1921 to take traffic off the Bridge Street bridge. Voters approved it in 1920, and the Houghton family gave the city 100 acres in return. It was closed to cars in 1981 and set to be torn down; a "Save Our Bridge" campaign kept it, and it reopened in 1986 for people on foot, bicycles and tour buses, with more work in 2012 and 2013.',
  look='Seven open concrete arches across the Chemung River, now a walkway, with a marker on the bridge.',
  hook='The bridge Corning refused to let go.',
  accn='Public walkway, reached from Pine Street at the downtown end. Open to walkers and cyclists; cars are not allowed. Parking not checked.',
  links=[HM('144164','Centerway Bridge')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Abraham Burton Cohen', archw='Historical Marker Database, the Centerway Bridge marker: designed by concrete bridge engineer Abraham Burton Cohen'),

N('first-baptist-church-painted-post','First Baptist Church of Painted Post','Painted Post','wny','worship','standing',42.15827,-77.09436,'exact','view','walk','','1860, 1915',
  'The church was built in 1860. After a fire destroyed its tower and spire, Pierce and Bickford of Elmira enlarged and remodelled it in 1915, adding a new front. Wikipedia says the congregation, of the American Baptist Churches, is still active; it was listed on the National Register in 1999.',
  look='The 1860 gable-roofed sanctuary, 40 by 60 feet, behind a 1915 front wing with two massive square corner towers capped by louvered belfries with bell-curved roofs. Interior not checked.',
  hook='Two belfries where one spire burned.',
  accn='130 West Water Street. Look from the street; service times not checked. Street parking (not checked).',
  links=[W('First Baptist Church of Painted Post'), NR('99000088','First Baptist Church of Painted Post')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Pierce & Bickford', archw='National Register record and Wikipedia (1915 remodelling)'),

# ---- Bath ----
N('steuben-county-courthouse-bath','Steuben County Courthouse','Bath','wny','civic','standing',42.33264,-77.31747,'site','view','walk','','1859–1861',
  'Bath is the seat of Steuben County. Its first courthouse, of 1796, was a one-story frame building on the east side of Pulteney Square; the second, of brick, was built on the site in 1827 and burned in 1859. The present courthouse followed, built in 1859 and 1860 (the same page also gives 1860 and 1861) for $10,999 to plans by S. S. May and Brewster, with D. Rumsey and Reuben Noble as builders, and renovated in 1885.',
  look='A two-story red brick Greek Revival courthouse facing west onto Pulteney Square, with a portico of two large white columns under a pediment, tall narrow windows and a square white cupola topped by a smaller round one. Pulteney Square, laid out in 1793, is the village green in front. Interior not checked.',
  hook='The third courthouse on the square, built after the second burned.',
  accn='East side of Pulteney Square, with the county office buildings. A working court: look from the square, which is public. Street parking round the square (not checked).',
  links=[['courthouses.co: Steuben County Courthouse, Bath','https://courthouses.co/?p=11859'], W('Liberty Street Historic District (Bath, New York)')],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='S. S. May and Brewster', builder='D. Rumsey; Reuben Noble', archw='courthouses.co: architect S S May and Brewster, contractor D. Rumsey and Reuben Noble'),

N('first-baptist-church-bath','First Baptist Church of Bath (Bath Baptist Church)','Bath','wny','worship','standing',42.33471,-77.32109,'exact','view','walk','','1887–1888',
  'Bath\'s Baptists, organised in 1842, lost their wooden church to fire on January 18, 1887. Truman I. Lacey, a Binghamton architect and a Baptist, designed this Romanesque Revival church, and the local builders Thomas Fogarty and Lafayette Small put it up for $10,485: the cornerstone was laid on May 19, 1887, with pieces of the old church\'s bell inside, and the first service was held on January 18, 1888, a year to the day after the fire. A fellowship hall was added in 1952 and enlarged in 1981.',
  look='Red pressed brick on a rough-faced stone foundation, with round-arched windows and entrances, brick corbelling and a square corner tower tapering to an octagonal spire. The front is dominated by a rose window in a double brick arch with wooden tracery. Inside, the Register form describes curved wooden pews in an auditorium plan, a concealed baptistery and a pressed tin ceiling in the Judson parlour. Interior not checked.',
  hook='Rebuilt in a year to the day, with the old bell sealed in its cornerstone.',
  accn='14 Howell Street, facing Buell Street. A working church: look from the street; service times not checked. Street parking (not checked).',
  links=[NR('13000372','The First Baptist Society of Bath'), ['National Register form: The First Baptist Society of Bath','https://npgallery.nps.gov/GetAsset/97fa2d22-b25a-4cb1-9f1e-32c2212db6ca']],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Truman I. Lacey', builder='Fogarty & Small', archw='Register form: designed by Binghamton architect Truman I. Lacey, built by local builders Thomas Fogarty and Lafayette Small'),

N('ward-feed-mill-bath','M. J. Ward Feed Mill','Bath','wny','industry','standing',42.33232,-77.32335,'exact','view','walk','','about 1870–1909',
  'A feed mill and store of 1909 in the Italianate manner, with a storage barn and a house of about 1870 beside it and grain-handling and storage works added in 1976. The whole property was listed on the National Register as a small district in 1991.',
  look='The three-story mill and store with its grain works, the old barn and the house, near the Erie freighthouse. Whether it still trades was not checked; interior not checked.',
  hook='A country feed mill on the edge of the village.',
  accn='1 to 9 Cameron Street. Private property: look from the street.',
  links=[W('M. J. Ward Feed Mill Complex'), NR('91000236','M. J. Ward Feed Mill Complex')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('erie-freighthouse-bath','Erie freighthouse and its warehouses','Bath','wny','rail','standing',42.33333,-77.32611,'area','view','walk','','',
  'A small National Register district of 1991 round the junction of Cohocton Street and Railroad Avenue: the Erie Railroad\'s freighthouse, buildings where farm goods were sold and stored, and the old Bath Harness Company factory, six old buildings in all.',
  look='The freighthouse and the farm warehouses along the tracks, with the harness factory. Which building is which was not settled from here; not open to visitors.',
  hook='Where Bath\'s farm goods met the Erie.',
  accn='Cohocton Street at Railroad Avenue. Private buildings beside the railway: look from the street and stay off the tracks.',
  links=[W('Erie Freighthouse Historic District'), NR('91000235','Erie Freighthouse Historic District')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

# ---- Hornell, Campbell and Atlanta ----
N('st-anns-federation-building-hornell','St. Ann\'s Federation Building','Hornell','wny','civic','standing',42.32608,-77.66031,'exact','view','walk','','1910–1912',
  'St. Ann\'s Catholic Church built this four-story Neoclassical building from 1910 to 1912 for its educational and social work, to designs by Otis Dockstader of Elmira; the Register record also names John Keenan. It has a fireproof steel frame and, on the second floor, a two-story auditorium and dance hall 73 by 60 feet. The City of Hornell and the Krog Corporation renovated it with state money; it reopened in May 2015 with shops, nine apartments and the auditorium.',
  look='Red and yellow brick over a steel frame, with shop fronts either side of the central door. Inside is the restored auditorium, used as a banquet room; interior not checked.',
  hook='A parish dance hall over a row of shops, saved for lofts.',
  accn='38 Broadway. Shops and apartments: look from the street. Street parking (not checked).',
  links=[W('St. Ann\'s Federation Building'), NR('01000552','St. Ann\'s Federation Building'), ['New York Conference of Mayors: Federation Lofts and Community Arts Center','https://nycom.org/component/content/article/1263-federation-lofts-community-arts-center-2011-lgaa?catid=99'], ['WLEA: Federation building ready for business (2015)','https://wlea.net/federation-building-ready-for-biz/']],
  conf=None, th=None, thn=None, brick='some', bcol='mixed', hours='',
  arch='Otis Dockstader', builder='John Keenan', archw='Wikipedia (architect Otis Dockstader of Elmira); the National Register record lists Dockstader, Otis and Keenan, John'),

N('wood-road-truss-bridge-campbell','Wood Road Metal Truss Bridge','Campbell','wny','landmark','standing',42.25254,-77.21679,'exact','public','drive','','1897',
  'A Baltimore (petit) truss bridge built in 1897 by the Phoenix Iron Works of Phoenixville, Pennsylvania, to carry Wood Road over the Cohocton River. It was rehabilitated in 2003 and listed on the National Register in 2005.',
  look='A metal truss span of 1897 over the Cohocton River, rehabilitated in 2003; whether it is open to traffic was not checked.',
  hook='A Phoenix Iron Works truss on a back road.',
  accn='Wood Road over the Cohocton River, a public road; who owns the bridge was not checked (it is not on mapped public land). Look from the road ends and mind traffic; parking not checked.',
  links=[W('Wood Road Metal Truss Bridge'), NR('05000169','Wood Road Metal Truss Bridge')],
  conf=None, th=None, thn=None, brick='no', hours='',
  builder='Phoenix Iron Works', archw='Wikipedia: constructed in 1897 by the Phoenix Iron Works of Phoenixville, Pennsylvania'),

N('presbyterian-church-atlanta-ny','Presbyterian Church of Atlanta','Atlanta','wny','worship','standing',42.55341,-77.47348,'exact','view','drive','','1895',
  'A Queen Anne church of 1895 designed by Otis Dockstader of Elmira, built after a fire destroyed most of the village\'s downtown. Wikipedia says the inside follows the Akron plan and that the congregation, after nearly closing, is growing again. It was listed on the National Register in 2010.',
  look='Red pressed brick over a limestone basement, with the old horse shed beside it, turned in the 1920s into a Sunday school and Boy Scout hall. Wikipedia gives Sunday service at 11 a.m.; the church\'s own page was not read. Interior not checked.',
  hook='A brick church raised from a village fire.',
  accn='2 Main Street, Atlanta (town of Cohocton). Look from the street; street parking (not checked).',
  links=[W('Presbyterian Church of Atlanta'), NR('10000030','Presbyterian Church of Atlanta')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Otis Dockstader', archw='Wikipedia: the architect was Otis Dockstader of Elmira'),
]

PIN_NOTES={
 'emmanuel-episcopal-church-elmira':'ArcGIS PointAddress, 380 Pennsylvania Avenue; OpenStreetMap\'s church point is 20 m away.',
 'elmira-heights-village-hall':'ArcGIS interpolated the Register\'s address, 268 East 14th Street, onto the street crossing; moved onto the north side of the block beside OpenStreetMap\'s numbers 258 and 264, but which building is the 1896 hall was not picked out on the aerial: site.',
 'fm-howell-company-elmira':'ArcGIS PointAddress, 79 Pennsylvania Avenue, on the east-side buildings; the Brand Building at 50 Pennsylvania Avenue is about 90 m north-west: site.',
 'st-matthews-episcopal-church-horseheads':'ArcGIS PointAddress, 408 South Main Street; OpenStreetMap\'s church point is 10 m away.',
 'corning-armory':'OpenStreetMap\'s Corning Community YMCA building, 40 m north of the ArcGIS point for 127 Centerway, which fell on a flat white-roofed block; which part of the group is the 1930s armory was not settled on the aerial: site.',
 'world-war-memorial-library-corning':'OpenStreetMap building numbered 147 Pine Street (the marker\'s address), at Pine and West First streets; the first pin fell on Pine Street itself.',
 'centerway-bridge-corning':'OpenStreetMap\'s Centerway Bridge feature, mid-river.',
 'first-baptist-church-painted-post':'ArcGIS PointAddress, 130 West Water Street.',
 'steuben-county-courthouse-bath':'ArcGIS PointAddress, 3 East Pulteney Square (the address courthouses.co gives); the county buildings stand together here, so site.',
 'first-baptist-church-bath':'ArcGIS PointAddress, 14 Howell Street.',
 'ward-feed-mill-bath':'ArcGIS PointAddress, 9 Cameron Street.',
 'erie-freighthouse-bath':'The Register list\'s point near Cohocton Street and Railroad Avenue; which building is the freighthouse was not settled: area.',
 'st-anns-federation-building-hornell':'ArcGIS PointAddress, 38 Broadway.',
 'wood-road-truss-bridge-campbell':'ArcGIS street match for the Wood Road bridge over the Cohocton, 35 m from the Wikipedia point.',
 'presbyterian-church-atlanta-ny':'OpenStreetMap church building at 2 Main Street, Atlanta, 54 m from the Register point.',
}
