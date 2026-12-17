# Auburn and Cayuga County, New York: National Register listings and marked buildings the Atlas did not yet have.
# Auburn: the button works and silk mill, the Case Memorial-Seymour Library, the county courthouse and clerk's office,
# the old post office and federal courthouse, St. Peter's Episcopal church complex, and three houses tied to the
# anti-slavery story, a judge and the first use of the electric chair (Hosmer, Belt-Gaskin, Dwight).
# Weedsport: the First Baptist Church and the 1884 firehouse. Meridian: the Ingham house. Sennett: the Federated Church.
# Union Springs and the lake shore: the 1840 Presbyterian church (Frontenac museum), the 1859 Quaker meeting house
# (Springport Free Library), the Howland-Chase stone house and the Yawger house.
# Read from Wikipedia, the National Register records, the Dwight house nomination form, Historical Marker Database pages,
# Clio, Tour Cayuga, and the Seymour Library's and Frontenac Museum's own pages.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def HM(n, t): return ['Historical marker: ' + t, 'https://www.hmdb.org/m.asp?m=' + n]

BATCH={'key':'aub_swty','label':'Auburn and Cayuga County, New York','added':'2026-12-17 16:08'}

PLACES=[
N('auburn-button-works-logan-silk-mills','Auburn Button Works and Logan Silk Mills','Auburn','cny','industry','standing',42.92792,-76.56476,'exact','view','walk','burned','1879–1880',
  'A three-part brick factory with Italianate touches, built in 1879–1880 at 9-11 Logan Street for two firms: the Auburn Button Works and the Logan Silk Mills. The silk mill made the silk for the gown Caroline Harrison wore at her husband Benjamin Harrison\'s inauguration in 1889, and went out of business the next year; the Wegman Piano Company took its space, and the button works stayed until about 1900. A fire on May 1, 1914 swept the west wing and destroyed its third floor. Later tenants made automobile and mill supplies, shoes and marine hardware, or used it as a warehouse.',
  look='A three-story main block with a two-story west wing and a three-story east wing, brick on a stone foundation. Its present use was not checked; the interior is not open to visitors as far as any source says.',
  hook='The mill that wove a First Lady\'s inaugural gown.',
  accn='A privately owned industrial building on Logan Street, a few hundred metres south-east of downtown Genesee Street. Look from Logan Street; do not go onto the property.',
  links=[W('Auburn Button Works and Logan Silk Mills'), NR('07001014','Auburn Button Works and Logan Silk Mills')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('case-memorial-seymour-library-auburn','Case Memorial-Seymour Library (Seymour Public Library)','Auburn','cny','civic','standing',42.92862,-76.57130,'exact','open','walk','','1898–1903',
  'Auburn\'s public library, designed by the New York firm Carrère and Hastings in the Beaux-Arts style; work began in 1898 and it opened in 1903. It was paid for by Willard E. Case on condition that the library be free to the people of Auburn: the Seymour Library Association it housed had been founded on a bequest from the banker James Skinner Seymour and run on membership fees (the Dwight house nomination). It was enlarged in 1972 and is still the city\'s library.',
  look='A square, two-story, three-bay building of brick laid in Flemish bond with limestone, under a hipped roof, with the 1972 addition. The library and its History Discovery Center are open; the interior was not described in what was read.',
  hook='A Carrère and Hastings library in a small city, built on the promise that it would be free.',
  accn='Seymour Public Library, 176 Genesee Street, across from the county courthouse. Hours from the library\'s own website; its local-history room (History Discovery Center) closes in December and January. Street parking downtown.',
  links=[W('Case Memorial-Seymour Library'), NR('80002594','Case Memorial-Seymour Library'), ['Seymour Public Library','https://seymourlibrary.org/library-of-things/']],
  conf=None, th=None, thn=None, brick='?', hours='Monday to Wednesday 9 a.m. to 7 p.m., Thursday and Friday 9 a.m. to 6 p.m., Saturday 9 a.m. to 5 p.m.',
  arch='Carrère and Hastings', archw='National Register record (Carrere & Hastings) and Wikipedia'),

N('cayuga-county-courthouse-auburn','Cayuga County Courthouse and Clerk\'s Office','Auburn','cny','civic','standing',42.93000,-76.56889,'exact','view','walk','burned','1835–1836, rebuilt 1922–1924',
  'The county courthouse was built in 1835–1836 to John I. Hagaman\'s design, a Greek Revival temple with a massive Greek Doric portico. A fire destroyed everything but its front and side walls, and it was rebuilt and enlarged in 1922–1924 by Carl Tallman and Samuel Hillger as a Neoclassical stone building that keeps Hagaman\'s portico. Beside it is the County Clerk\'s Office of 1882, by Green and Wicks in a late Victorian Italianate style.',
  look='A two-and-a-half-story temple-fronted stone courthouse whose great Doric columns are the 1836 portico, joined to the smaller 1882 clerk\'s office. Both are working county buildings; the interiors were not checked.',
  hook='An 1836 Doric portico that outlived the courthouse behind it.',
  accn='Cayuga County\'s courthouse at 152-154 Genesee Street, downtown. Look from the street; courts and county offices are inside, with security at the door. Street parking.',
  links=[W('Cayuga County Courthouse and Clerk\'s Office'), NR('91000721','Cayuga County Courthouse and Clerk\'s Office')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='John I. Hagaman; Green and Wicks; Carl Tallman; Samuel Hillger', archw='Wikipedia, from the Register nomination (1836 courthouse by Hagaman, 1882 clerk\'s office by Green and Wicks, 1922-24 rebuilding by Carl Tallman and Samuel Hillger; its infobox spells the last Tillger); the National Register record gives Hagaman, John I., et al.'),

N('old-post-office-courthouse-auburn','Old Post Office and Federal Courthouse','Auburn','cny','civic','standing',42.93046,-76.56974,'site','view','walk','','1888–1890',
  'Auburn\'s federal building, built in 1888–1890 to a design from the office of the Treasury\'s Supervising Architect, Mifflin E. Bell, in the Richardsonian Romanesque style. It was enlarged in 1913–1914 to James M. Elliot\'s design and again in 1937. The government gave it up in the 1980s and Cayuga County took it over; it still holds a courtroom of the United States District Court for the Northern District of New York.',
  look='A massive, lopsided limestone-and-brick block of two and a half stories with a three-story tower at the south-west corner, a stair tower and two heavy round-arched Romanesque entrances. A working court and county building; interior not checked.',
  accn='157 Genesee Street, across the street from the county courthouse. Look from the sidewalk; there is security inside. Street parking downtown.',
  links=[W('Old Post Office and Courthouse (Auburn, New York)'), NR('91000722','US Post Office, Former, and Federal Courthouse')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Mifflin E. Bell; James M. Elliot', archw='Wikipedia (designed by the office of the Supervising Architect of the Treasury, Mifflin E. Bell; 1913-14 addition by James M. Elliot); the National Register record gives U.S. Treasury et al.'),

N('st-peters-episcopal-church-auburn','St. Peter\'s Episcopal Church complex (Saints Peter and John)','Auburn','cny','worship','standing',42.92994,-76.57118,'site','view','walk','cemeteries','1868–1870',
  'An Episcopal parish on a site it has held since about 1812, when the first St. Peter\'s stood here and the first burials were made. The present church was built in 1868–1870 to Henry Dudley\'s Gothic Revival design, and the H-shaped parish house, by William J. Beardsley, was finished about 1930. A small burial plot holds Enos T. Throop (1784–1874), governor of New York from 1829 to 1833. The parish is now Saints Peter and John Episcopal Church.',
  look='A church of rock-faced limestone laid in random ashlar with dressed limestone trim: nave with side aisles, a short transept, a bell tower and spire set off to one side, and a large rose window in the front gable. The churchyard with burials from about 1812 and Governor Throop\'s plot are part of the complex. Interior not checked.',
  hook='A governor\'s grave beside a downtown Gothic church.',
  accn='169 Genesee Street, downtown, a short walk west of the county courthouse. An active parish: look from the street and the churchyard edge. No page from the parish giving service times was read.',
  links=[W('St. Peter\'s Episcopal Church Complex (Auburn, New York)'), NR('01001508','St. Peter\'s Episcopal Church Complex')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='Henry Dudley; William J. Beardsley', archw='Wikipedia (church 1868-70 by Henry Dudley; parish house about 1930 by William J. Beardsley) and the National Register record (Dudley, Henry; Beardsley, William)'),

N('hosmer-house-auburn','William and Mary Hosmer House','Auburn','cny','landmark','standing',42.92989,-76.57606,'exact','view','walk','','1840s',
  'A modest side-hall Greek Revival frame house, thought to have been built in the 1840s and enlarged after the Civil War. It was the home of William Hosmer, an editor and author who wrote against slavery, and his wife Mary. It was listed on the National Register in 2006.',
  look='A two-story, three-bay frame house with its door to one side, in a plain Greek Revival manner. A private home.',
  accn='Private house at 29 Washington Street, west of downtown. Look from the street only.',
  links=[W('William and Mary Hosmer House'), NR('06000262','William and Mary Hosmer House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('dwight-house-auburn','Charles Chauncey Dwight House (Hopkins-Dwight House)','Auburn','cny','landmark','standing',42.94147,-76.56732,'exact','view','drive','','1835, remodeled after 1871',
  'A brick house built about 1835 for Captain George Brown Chase on land he had bought north of the village, and bought in 1871 by Charles Chauncey Dwight, a Union Army officer and state Supreme Court justice, who remodeled it in the Queen Anne style and lived here until his death in 1902. In 1889 Dwight presided over the case that tested whether death by electricity was cruel and unusual; he ruled that it was not, and William Kemmler was executed at Auburn Prison on August 6, 1890, the first use of the electric chair. Dwight was also a founder and long the president of the Seymour Library Association.',
  look='A two-and-a-half-story house, brick with frame parts, on a limestone foundation, with heavy stone lintels, faux half-timbering and curving stickwork in the gables, a slate cross-gabled roof with dormers, and decorative brick chimneys with yellow clay chimney pots. A mid-1800s wooden barn stands to the west. The nomination says much of the interior survives; it is a private home.',
  hook='The house of the judge who let the electric chair go ahead.',
  accn='Private house at 149 North Street, on the west side of the street. Look from North Street only.',
  links=[W('Charles Chauncey Dwight House'), NR('15000818','Dwight, Charles Chauncy, House'), ['National Register form','https://npgallery.nps.gov/GetAsset/f104f5dc-9e4d-4841-9c64-9327cc2d3cc7']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('belt-gaskin-house-auburn','Belt-Gaskin House','Auburn','cny','landmark','standing',42.92015,-76.57578,'exact','view','drive','','about 1868',
  'A small two-story frame house on what was Cornell Street, near Harriet Tubman\'s home. Thomas and Rachael Belt (or Bell), born about 1805 in Maryland, almost certainly in slavery, came to New York in the 1840s, seem to have gone to Canada after the Fugitive Slave Law of 1850, and came back after the Civil War; they bought the lot from Horace and Mary Fitch on November 5, 1868. Tax records suggest the house went up in two parts, one by 1868 and one between 1869 and 1874. Philip and Mary Gaskin bought it in 1927.',
  look='A two-story, three-bay frame house. A private home.',
  hook='A freedom seekers\' house a few streets from Harriet Tubman\'s.',
  accn='Private house at 77 Chapman Avenue (formerly Cornell Street), south Auburn. Look from the street only. The Harriet Tubman National Historical Park is about 1.5 km away on South Street.',
  links=[W('Belt-Gaskin House'), NR('05001135','Belt--Gaskin House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('first-baptist-church-weedsport','First Baptist Church of Weedsport','Weedsport','cny','worship','standing',43.04739,-76.56192,'exact','view','walk','','1839, rebuilt 1870',
  'A Baptist meetinghouse built in 1839 and enlarged in 1854, which in 1870 was so remade that only its core is left inside the main block. A Fellowship Building was added behind it in 1921, joined by a short link. It was listed on the National Register in 2002.',
  look='An L-shaped church of load-bearing brick on a limestone foundation, mixing Romanesque and Renaissance Revival details, with an engaged bell tower and the 1921 Fellowship Building at the back. Interior not checked.',
  accn='2707 Liberty Street, a block east of Seneca Street in the village centre. Look from the street; no page from the congregation giving service times was read. The 1884 firehouse is just east at Liberty and South streets.',
  links=[W('First Baptist Church of Weedsport'), NR('02001640','First Baptist Church of Weedsport'), HM('157012','First Baptist Church of Weedsport')],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('weedsport-firehouse','Weedsport Firehouse (1884)','Weedsport','cny','civic','standing',43.04787,-76.56124,'site','view','walk','','1884',
  'A firehouse built in 1884 of local brick to hold the village\'s new steam pumper, an 1878 Silsby engine. A Pomeroy Foundation marker put up in 2014 says the bell in its belfry is the original one.',
  look='A brick firehouse with a belfry and its original bell, seen in 2015 photographs behind the marker at the south end of the parking lot at 8892 South Street. Its present use was not checked.',
  accn='At the corner of South and Liberty streets in the village centre; the marker stands at the south end of the parking lot at 8892 South Street. Look from the street.',
  links=[HM('83763','Firehouse')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('ingham-house-meridian','William Smith Ingham House','Meridian','cny','landmark','standing',43.16624,-76.53759,'site','view','drive','','1835',
  'A Greek Revival house of 1835 in the village of Meridian, its gable end turned to the street as a temple front. The Wikipedia article gives its building year once as 1985, plainly a slip for the 1835 that the Register record and the article\'s own category give. A late-1800s carriage house stands with it.',
  look='A two-story, three-bay, side-hall frame house with a temple front: a portico of four Ionic columns. A carriage house is on the lot. A private home.',
  accn='Private house at 3069 West Main Street (NY 370) in Meridian. Look from the road only.',
  links=[W('William Smith Ingham House'), NR('05000263','Ingham, William Smith, House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('sennett-federated-church','Sennett Federated Church and Parsonage','Sennett','cny','worship','standing',42.99413,-76.53335,'site','view','drive','','1848 (parsonage 1818)',
  'The hamlet\'s church, built for its Congregational church, whose members, like the Baptists\', were committed to abolition and the Underground Railroad; the two congregations joined as the Federated Church in 1929. Wikipedia dates the church to 1848, probably taking in part of an 1820 building; the 1932 state marker in front calls it the oldest church in Sennett, built 1820, remodeled 1847, and Presbyterian from 1870. The parsonage began in 1818 as a 16-by-24-foot frame house and grew into a Greek Revival gable-and-wing house.',
  look='A pillared Greek Revival front, now wrapped in vinyl siding (put on in the 1990s) that covers the cornices, eaves and two of the four front pillars; early 1900s stained glass behind plastic sheets. The parsonage stands beside it. Interior not checked.',
  hook='An Underground Railroad congregation\'s church hiding under vinyl.',
  accn='777 Weedsport-Sennett Road (NY 12C) at Turnpike Road in the hamlet of Sennett, north-east of Auburn. Look from the road; no page from the church giving service times was read.',
  links=[W('Sennett Federated Church and Parsonage'), NR('05001130','Sennett Federated Church and Parsonage'), HM('159145','Oldest Church')],
  conf='mixed', th=None, thn=None, brick='?', hours='?',
  arch='Edward Munson; James M. Servis', archw='National Register record (Munson, Edward; Servis, James M.)'),

N('presbyterian-church-1840-union-springs','1840 Presbyterian Church (Frontenac Historical Society Museum)','Union Springs','cny','worship','standing',42.84365,-76.69085,'exact','open','walk','','1840',
  'A Greek Revival church built in 1840 by the First Presbyterian Society on land given by the Howland family (Clio names George Howland, a sea captain from New Bedford); Farrand Kitchel was the builder. Since 1994 it has housed the museum of the Frontenac Historical Society.',
  look='The 1840 Greek Revival church building, now the Frontenac Museum, with exhibits on the Civil War, Native American history and life on Cayuga Lake, and work by local artists. A Pomeroy marker stands in front.',
  accn='Frontenac Historical Society and Museum, 178 Cayuga Street (NY 90), Union Springs. Hours from the museum\'s own website; closed the last weekend of July, and from mid-October to mid-May open only by appointment (315-889-7273). Street parking.',
  links=[HM('128004','1840 Church'), ['Frontenac Historical Society Museum','https://frontenacmuseum.org'], ['Clio: Frontenac Historical Society & Museum','https://theclio.com/entry/73121']],
  conf=None, th=None, thn=None, brick='?', hours='Mid-May to mid-October: Saturday and Sunday 1 to 4 p.m.; otherwise by appointment',
  builder='Farrand Kitchel', archw='Pomeroy Foundation marker (Farrand Kitchel, builder)'),

N('springport-quaker-meeting-house-union-springs','Friends Meeting House (Springport Free Library)','Union Springs','cny','worship','standing',42.84286,-76.69210,'exact','open','walk','','1859',
  'A meeting house built in 1859 for the Society of Friends. The Scipio Monthly Meeting sold it in 1910 to the Springport Free Library, which opened in it to the public in December 1910 and is still there.',
  look='The former Quaker meeting house, now the village library, with a 2019 Pomeroy marker in front and a plaque on the building about the 1910 opening. Interior not described in what was read.',
  accn='Springport Free Library, 171 Cayuga Street (NY 90) at Chase Avenue, Union Springs. No page from the library giving its hours was read.',
  links=[HM('241215','Meeting House')],
  conf=None, th=None, thn=None, brick='?', hours='?'),

N('howland-chase-house-union-springs','Charles Howland-William H. Chase House','Union Springs','cny','landmark','standing',42.84408,-76.68999,'site','view','drive','','about 1840',
  'A Greek Revival limestone house built about 1840, which Wikipedia calls remarkably intact, with a stone barn, shed and smokehouse beside it. It stands well back from Cayuga Street (NY 90) in Union Springs.',
  look='A two-story, five-bay, center-hall house of limestone with a large two-story rear wing making an L, and a stone barn, stone shed and stone smokehouse. Set back from the road; a private home.',
  accn='Private house at 188 Cayuga Street (NY 90), Union Springs. Look from the road only.',
  links=[W('Charles Howland-William H. Chase House'), NR('04001456','Howland, Charles-- William H. Chase House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('peter-yawger-house-arcadia','Peter Yawger House (Arcadia)','Union Springs','cny','landmark','standing',42.89026,-76.70681,'site','view','drive','','1835–1840',
  'A Greek Revival house on the east shore of Cayuga Lake, its land running from the lake to Route 90. Wikipedia dates it 1838–1840 and the roadside marker "ca. 1835"; the marker names it Arcadia and calls it one of the finest Palladian-inspired Greek Revival houses in the Finger Lakes. Peter Yawger was a state assemblyman and businessman. Andres Casas and Terence Dewis restored it and had it listed on the National Register in 2004.',
  look='A one-and-a-half-story brick main block, five bays by three under a gable roof, with a one-story kitchen wing and a front portico on four massive fluted Ionic columns. A private home.',
  accn='Private house on NY 90 about a mile south of the Aurelius-Springport town line road, north of Union Springs. Look from the road only; do not stop on the highway shoulder in traffic.',
  links=[W('Peter Yawger House'), NR('04000283','Yawger, Peter, House'), HM('145777','Peter Yawger House')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'auburn-button-works-logan-silk-mills':'OpenStreetMap building at 9 Logan Street (nom.py); checked on the aerial.',
 'case-memorial-seymour-library-auburn':'OpenStreetMap library point for Seymour Library, 176 Genesee Street (nom.py); checked on the aerial.',
 'cayuga-county-courthouse-auburn':'OpenStreetMap courthouse point, Genesee Street (nom.py); checked on the aerial.',
 'old-post-office-courthouse-auburn':'OpenStreetMap address point for 157 Genesee Street (nom.py); checked on the aerial.',
 'st-peters-episcopal-church-auburn':'The address point for 169 Genesee Street fell on the street; moved 71 m west onto the gabled church whose spire throws a long shadow on the leaf-off aerial.',
 'hosmer-house-auburn':'OpenStreetMap building at 29 Washington Street (nom.py), matching the Register list point; checked on the aerial.',
 'dwight-house-auburn':'OpenStreetMap building at 149 North Street (nom.py), matching the Register list point; checked on the aerial.',
 'belt-gaskin-house-auburn':'OpenStreetMap address point for 77 Chapman Avenue (nom.py), matching the Register list point; checked on the aerial.',
 'first-baptist-church-weedsport':'OpenStreetMap address point for 2707 Liberty Street (nom.py), beside the marker\'s position; checked on the aerial.',
 'weedsport-firehouse':'Moved from the marker\'s position (south end of the parking lot) about 50 m north onto the brick building at the north end of the lot, 8892 South Street on OpenStreetMap, which the marker page\'s photo looking north from the marker calls the firehouse.',
 'ingham-house-meridian':'Register list point (Wikipedia); the address did not geocode; checked on the aerial.',
 'sennett-federated-church':'The Register list point fell in a field 190 m north; moved onto the church with a pillared front and a steeple shadow on the west side of NY 12C just south of Turnpike Road, beside the 1932 marker\'s position, which stands in front of the church.',
 'presbyterian-church-1840-union-springs':'OpenStreetMap museum point for the Frontenac Historical Society, 178 Cayuga Street (nom.py); checked on the aerial.',
 'springport-quaker-meeting-house-union-springs':'OpenStreetMap library point for Springport Free Library, 171 Cayuga Street (nom.py), beside the marker; checked on the aerial.',
 'howland-chase-house-union-springs':'Register list point (Wikipedia); the house is set back from Cayuga Street; checked on the aerial.',
 'peter-yawger-house-arcadia':'Register list point (Wikipedia), matching the marker\'s position on NY 90; checked on the aerial.',
}
