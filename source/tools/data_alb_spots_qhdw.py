# December 5, 2026: buildings the owner of the Atlas marked from his desk (his "Spot many" pins over buildings drawn on an
# old topographic map that still show on today's map), in West Hill, Arbor Hill and Sheridan Hollow, Albany. Twelve spots
# were sent; seven are written up here, the rest are leads in notes/alb_spots_qhdw.md. Sources opened in this session:
# the National Register form for St. Casimir's Church Complex (100001964), Wikipedia, the Clio, the state military
# museum's armory page, Landmark Consulting and The Evangelist on St. Casimir's, the findingyourpast blog's parish
# histories, Hoxsie's 1922 list of Albany schools, and the Clinton Avenue Historic District nomination as Living Places
# prints it. Not checked: interiors, who owns several of these now, and present use at 193 Central Avenue.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'alb_spots_qhdw','label':'Albany: the owner\'s desk-scouted spots, West Hill and Sheridan Hollow','added':'2026-12-05 20:12'}
CASF=L('National Register nomination: St. Casimir\'s Church Complex (100001964)','https://npgallery.nps.gov/GetAsset/27f50277-58c6-4c17-8143-9ec572b27307')
CASR=L('National Park Service record: St. Casimir\'s Church Complex','https://npgallery.nps.gov/AssetDetail/NRIS/100001964')
ARMC=L('The Clio: Washington Avenue Armory','https://theclio.com/entry/155728')
ARMD=L('New York State Military Museum: Albany, Washington Avenue Armory','https://museum.dmna.ny.gov/armories-arsenals/albany-washington-avenue-armory')
ARMS=L('Washington Avenue Armory (venue site)','https://albanyarmory.com/')
LUTH=L('Finding Your Past: a concise history of German Lutheran churches in Albany','https://findingyourpast.blogspot.com/2017/07/concise-history-of-german-lutheran.html')
OLAB=L('Finding Your Past: Our Lady of Angels, Albany','https://findingyourpast.blogspot.com/2017/04/our-lady-of-angels-albany-ny.html')
OLAP=L('Wikimedia Commons: Our Lady of Angels Church, Albany (photograph)','https://commons.wikimedia.org/wiki/File:Our_Lady_of_Angels_Church,_Albany,_New_York.jpg')
HOX=L('Hoxsie: the schools of Albany in 1922','https://hoxsie.org/2013/04/01/schools_of_albany_1922/')
CLLP=L('Living Places: Clinton Avenue Historic District (from the National Register nomination)','https://www.livingplaces.com/ny/albany_county/albany_city/clinton_avenue_historic_district.html')
CLW=W('Clinton Avenue Historic District (Albany, New York)')
PLACES=[
N('st-casimirs-church-complex-albany','St. Casimir\'s Church Complex','Albany','alb','worship','standing',42.660631,-73.76366,'site','view','walk','','1896-1924',
  'The parish of St. Casimir was set up in 1893 for Polish immigrants in Albany. Each parishioner agreed to give five dollars to the building fund or to help dig the foundations, and four lots on Sheridan Avenue were bought for $2,200. The church, red brick Gothic Revival with carved brownstone trim, was designed by William C. Schade and built by the contractor John J. Kelly: its cornerstone was blessed on July 26, 1896, the first Mass was said in the basement that Christmas, and it was dedicated on October 24, 1897. The parish school followed in 1904 to 1906 (M. L. and H. G. Emery, red brick with bands of glazed brick) and the convent in 1923 to 1924 (Gander, Gander and Gander, dark raked brick). The wooden Queen Anne rectory between them was covered in aluminium siding in 1966. The last Mass was said in 2004 and the parish records went to Our Lady of Angels; the church is deconsecrated and its statues and Stations of the Cross were taken out, though the stained glass and marble side altars stayed, the Register form says. The complex was listed on the National Register in 2017. A homeless-services charity bought the school and convent to turn them into a food pantry, apartments and a health centre, Landmark Consulting reports; the buildings now have different owners.',
  'Four buildings facing each other across Sheridan Avenue: the school and convent on the north side (309 to 317), the rectory and church on the south side (320 and 324). The church front is smooth orange water-struck brick with thin red mortar joints and brownstone carving; its sides turn to a darker common brick. The convent\'s cornerstone and tablet read "ST. CASIMIR\'S CONVENT". Interiors not checked.',
  'A Polish parish that built its church partly with its own shovels.',
  'Private property, in several hands; the church is closed. See it from the public sidewalks of Sheridan Avenue. Park on the street where the signs allow.',
  [CASF,CASR],brick='some',bcol='mixed',arch='William C. Schade; M. L. and H. G. Emery; Gander, Gander and Gander',builder='John J. Kelly',archw='The National Register form names Schade for the church and Kelly as its contractor, the Emerys for the school (1904-06) and Gander, Gander and Gander for the convent (1923-24).'),
N('washington-avenue-armory-albany','Washington Avenue Armory (Tenth Battalion Armory)','Albany','alb','fort','standing',42.656988,-73.762355,'exact','view','walk','','1889-1891',
  'A Romanesque Revival armory built for the National Guard\'s Tenth Battalion to the design of the state architect Isaac G. Perry. Wikipedia gives 1890 as the year it was built; the Clio and the state military museum give 1891, and the Clio says it was handed to Lieutenant Colonel Finch on December 1, 1890. The walls are load-bearing brick on a stone foundation, trimmed with brick, glazed tile and stone; a round-towered administration block fronts the drill shed, with a conical tower at the corner of Washington Avenue and Lark Street. The drill shed was given new steel trusses by the WPA in the 1930s. The Guard left around 1990 (the Clio says 1989, the museum 1991); the state sold it, and in 2004 a sports company bought it and reopened it in 2005 as an arena and event hall. The Albany Patroons basketball team played here from 1982 to 1990, and two NBA games were played here in 1956. Part of the roof gave way in December 2007. It has been on the National Register since 1995.',
  'From Washington Avenue and Lark Street: the corner tower and round towers of the front block, and "STATE ARMORY" over the entrance. The long drill shed runs back behind them.',
  'A castle-towered drill hall that became the Albany Patroons\' home court.',
  'A privately owned event venue, open only for its events (see its own site for what is on); at other times see it from the public sidewalks. Park on the street where the signs allow. Opening hours not checked: none were given on any page read.',
  [W('Washington Avenue Armory'),ARMC,ARMD,ARMS],conf='mixed',brick='?',hours='?',arch='Isaac G. Perry',archw='Wikipedia and the state military museum name Isaac G. Perry as its architect.'),
N('st-johns-lutheran-church-central-ave-albany','St. John\'s Evangelical Lutheran Church','Albany','alb','worship','standing',42.661123,-73.7689,'site','view','walk','','1859',
  'A German Lutheran congregation formed on June 2, 1857 by 32 members who left St. Paul\'s, and incorporated in October 1858. It built its church at 160 Bowery, as Central Avenue was then called, and dedicated it on May 1, 1859; it took the name St. John\'s Evangelical Lutheran in 1918 and held its last German services in 1949. A property record gives the present building\'s date as 1885, so it may be a later rebuilding on the same lot: the two dates have not been settled. The congregation still worships here.',
  'On the south side of Central Avenue at number 160. Not seen from the ground; the aerial shows a large dark-roofed building at the address.',
  'A church founded by 32 people who walked out of another one.',
  'A working church. Its service times were not found on any page read; see it from the Central Avenue sidewalk at other times. Park on the street where the signs allow.',
  [LUTH,L('PropertyShark: 160 Central Avenue, Albany','https://www.propertyshark.com/mason/Property/4945066/160-Central-Ave-Albany-NY-12206/')],conf='mixed',brick='?',hours='?'),
N('our-lady-of-angels-church-albany','Our Lady of Angels Church (former)','Albany','alb','worship','standing',42.662105,-73.768722,'exact','view','walk','','1868-1871',
  'A German Catholic parish founded on June 19, 1867 and run by Franciscans. A malt house on the northeast corner of Central Avenue and Robin Street was razed for the church; work on the foundation began in September 1868, the cornerstone was laid on November 29, 1868, and the church was dedicated on March 26, 1871. When St. Casimir\'s closed, its records came here. The last Mass was said on April 3, 2005, and the parish was merged into Holy Family. Map data now names the building Blessed Hope Worship Center; whether that church uses it today has not been checked.',
  'Red brick, with a tall square corner tower carrying clock faces at the corner of Central Avenue and Robin Street, and the red brick friary beside it to the east.',
  'A Franciscan church built where a malt house stood.',
  'Privately owned; present use not confirmed. See it from the public sidewalks of Central Avenue and Robin Street. Park on the street where the signs allow.',
  [OLAB,OLAP,L('Wikipedia: List of suppressed parishes in the Roman Catholic Diocese of Albany','https://en.wikipedia.org/wiki/List_of_suppressed_parishes_in_the_Roman_Catholic_Diocese_of_Albany')],conf='mixed',brick='yes',bcol='red'),
N('albany-public-school-9-sheridan-ave','Former Albany Public School No. 9','Albany','alb','civic','standing',42.661144,-73.764511,'site','view','walk','','',
  'School No. 9, at 333 Sheridan Avenue, was a primary school with 218 pupils in 1922. Hoxsie wrote in 2013 that it still stood and was home to the Albany Community Action Partnership. When it was built, and by whom, has not been found.',
  'On the north side of Sheridan Avenue, a block west of St. Casimir\'s. Not seen from the ground; the aerial shows a building with an irregular roof at the spot.',
  'A 1920s primary school that went on to serve the neighbourhood another way.',
  'In use by a community agency; private. See it from the Sheridan Avenue sidewalk. Park on the street where the signs allow.',
  [HOX],conf='mixed',brick='?'),
N('st-lukes-methodist-church-clinton-ave-albany','St. Luke\'s Methodist Episcopal Church (former), Clinton Avenue','Albany','alb','worship','standing',42.662816,-73.764151,'exact','view','walk','','1883',
  'A Gothic Revival church of 1883 at the northwest corner of Clinton Avenue and Lexington Avenue, built for St. Luke\'s Methodist Episcopal congregation, which had formed in 1881 when Garrettson Station and the Central Avenue Methodist church merged. The National Register nomination for the Clinton Avenue Historic District called it vacant in 1988. New Life Church of Christ is listed at the address now.',
  'A long Gothic Revival church on the corner of Clinton and Lexington Avenues.',
  'An 1883 Gothic church on a Register-listed avenue, empty in the 1980s and in use again.',
  'A church; its service times were not found on any page read. See it from the Clinton Avenue sidewalk. Park on the street where the signs allow.',
  [CLLP,CLW,L('Empire Archival Discovery: St. Luke\'s Methodist Episcopal Church records','https://www.empireadc.org/search/catalog/nali_322'),L('NYGenWeb: Albany churches','https://albany.nygenweb.net/church-1.htm')],conf='mixed',brick='?',hours='?'),
N('hope-baptist-church-clinton-ave-albany','Hope Baptist Church (Star of Bethlehem Missionary Baptist Church)','Albany','alb','worship','standing',42.664611,-73.767313,'site','view','walk','','1888',
  'The Clinton Avenue Historic District nomination describes a brick church of 1888 beside the western end of McPherson Terrace, with round-arched windows and a corner tower under a pyramidal roof, and Wikipedia calls it the finest Romanesque building in the district. Its first name is taken here to be Hope Baptist; Star of Bethlehem Missionary Baptist Church is listed at 513 Clinton Avenue today. That the building at this spot is the one the nomination describes rests on where it stands, not on a source that names both.',
  'Round-arched windows and a corner tower with a pyramidal roof, on the north side of Clinton Avenue by McPherson Terrace.',
  'The district\'s best Romanesque building, still a Baptist church.',
  'A working church; its service times were not found on any page read. See it from the Clinton Avenue sidewalk. Park on the street where the signs allow.',
  [CLLP,CLW,L('Christianity.com directory: Star of Bethlehem Missionary Baptist Church','https://www.christianity.com/church-directory/star-of-bethlehem-missionary-baptist-church-14214')],conf='mixed',brick='?',hours='?'),
]
PIN_NOTES={
 'st-casimirs-church-complex-albany':'The owner\'s own spot from his desk scouting of the old topographic map, on the school at 309-315 Sheridan Avenue; the church is across the street to the south. The pin stands for the four buildings together.',
 'washington-avenue-armory-albany':'The owner\'s own spot from his desk scouting, on the armory\'s roof on the leaf-off aerial.',
 'st-johns-lutheran-church-central-ave-albany':'The owner\'s own spot from his desk scouting, at 160 Central Avenue; the aerial shows large buildings either side of the point.',
 'our-lady-of-angels-church-albany':'The owner\'s own spot from his desk scouting, on the church and its corner tower on the leaf-off aerial.',
 'albany-public-school-9-sheridan-ave':'The owner\'s own spot from his desk scouting, on a building at 333 Sheridan Avenue on the aerial.',
 'st-lukes-methodist-church-clinton-ave-albany':'The owner\'s own spot from his desk scouting, on the church at the corner of Clinton and Lexington Avenues on the leaf-off aerial.',
 'hope-baptist-church-clinton-ave-albany':'The owner\'s own spot from his desk scouting, near 513 Clinton Avenue.',
}
