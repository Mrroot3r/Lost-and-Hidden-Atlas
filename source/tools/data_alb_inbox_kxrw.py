# December 7, 2026: the daily inbox run. Five places from the ten form submissions waiting, all Albany points sent
# December 5 and 6, 2026, none signed by the owner's phone (two carried a signature of the first kind, which cannot be
# checked). Each place was named from OpenStreetMap's building at or next to the reader's point and written up only
# from sources opened in this run: Wikipedia's articles on the Washington Park Historic District and Washington Park
# Lake (tools/wiki_raw.py), the Washington Park Conservancy's page (park hours), a Times Union article on the Engine 1
# firehouse and the city's firehouse list, the Hoxsie blog's post on the Ogden architects, and the "Albany Grave Digger"
# genealogy blog on Albany's German Lutheran churches (web fetch tool). Not checked: service times of either church (no
# page of either church's own could be opened), which building St. Paul's congregation worships in (1856 or 1872),
# the brick of every place but the bridge, and pictures (the pictures job does that).
from data_b import N
def L(t,u): return [t,u]
BATCH={'key':'alb_inbox_kxrw','label':'Albany: places readers sent in round Washington Park','added':'2026-12-07 20:49'}
WPHD=L('Wikipedia: Washington Park Historic District (Albany, New York)','https://en.wikipedia.org/wiki/Washington_Park_Historic_District_(Albany,_New_York)')
WPL=L('Wikipedia: Washington Park Lake','https://en.wikipedia.org/wiki/Washington_Park_Lake')
WPC=L('Washington Park Conservancy: Features & Structures (park hours)','https://www.washingtonparkconservancy.org/?p=24696')
TU=L('Times Union: 1892 Albany firehouse floor strengthened to handle modern pumper','https://www.timesunion.com/local/article/Repairs-underway-to-reinforce-Albany-firehouse-6471206.php')
AFD=L('City of Albany: Firehouses','https://www.albanyny.gov/281/Firehouses')
HOX=L('Hoxsie!: Albany Architects: The Ogdens','https://hoxsie.org/2015/02/16/albany_architects_the_ogdens/')
PEW=L('Sts. Mary & George Coptic Orthodox Church, 820 Madison Avenue (church directory listing)','https://www.pewsearch.com/churches/sts-mary-george-coptic-orthodox-church-albany-ny')
AGD=L('Finding your Past (the Albany Grave Digger): Concise History of German Lutheran Churches in Albany','https://findingyourpast.blogspot.com/2017/07/concise-history-of-german-lutheran.html')
PLACES=[
N('washington-park-lake-footbridge-albany','Washington Park Lake footbridge (1875)','Albany','alb','landmark','standing',42.65795,-73.77373,'exact','public','walk','','1875',
  'A wrought-iron footbridge across Washington Park Lake at its narrowest point. It went up in 1875, when the work on the park moved to the stretch along Madison Avenue between Lake and Robin streets. Its lamps burned gas at first and were made electric in 1881. Both Wikipedia articles on the park call it the only structure left from the park as first built. A reader marked the bridge on the map on December 5, 2026.',
  'From either shore path: the slim iron span over the narrow middle of the lake, with lamps along it. Not checked on the ground for this entry.',
  'The one piece of Washington Park left from 1875.',
  'In Washington Park, a city park, open sunrise to sunset every day (Washington Park Conservancy). Street parking round the park is limited to 90 minutes from 9 to 6 on weekdays and unrestricted otherwise; check the signs at events. Dogs on a leash.',
  [WPHD,WPL,WPC],brick='no',tip='2026-12-05'),
N('albany-engine-1-firehouse-washington-western','Engine 1 firehouse (Washington Square station), Albany','Albany','alb','civic','standing',42.65930,-73.76855,'site','view','walk','','1892',
  'The firehouse in the fork of Western and Washington avenues, home of the Albany Fire Department\'s Engine 1 and Rescue 1 (the city\'s list of firehouses calls it Midtown). The Times Union wrote that it dates to 1892 and is the city\'s second-oldest firehouse still in use, a sandstone and granite building in the Richardsonian Romanesque style designed by Ernest Hoffman, as the 1993 book Albany Architecture gives it. Its bay floor was too weak for a modern pumper, and the city had steel columns set in the basement under it, the rusted reinforcing bar repaired and a cracked lintel mended. A reader marked a firehouse here on December 5, 2026.',
  'From the corner: the sandstone and granite front facing the junction of Western and Washington avenues. Interior not checked.',
  'An 1892 Romanesque firehouse still sending out Engine 1.',
  'A working city firehouse: see it from the sidewalk and keep clear of the apparatus doors. Park on the street where the signs allow.',
  [TU,AFD],brick='?',tip='2026-12-05',arch='Ernest Hoffman',archw='Times Union, citing Albany Architecture (1993): "designed by Ernest Hoffman"'),
N('st-pauls-lutheran-church-western-ave-albany','St. Paul\'s Evangelical Lutheran Church, Western Avenue, Albany','Albany','alb','worship','standing',42.65896,-73.76871,'site','view','walk','','1856; 1872',
  'The church of Albany\'s German Lutherans. They left the First Lutheran Church on August 8, 1841 and two days later incorporated as the German Evangelical Church of the City of Albany. They bought a Methodist church on State Street and dedicated it on May 10, 1842; outgrowing it, they sold it to the Universalists and built a church at 10 Western Avenue, opposite Lexington Avenue, for $8,000, dedicated January 13, 1856, as the Second German Evangelical Lutheran Church. The genealogy blog that tells this says the "present church" was built in 1872, when the name became the German Evangelical Lutheran St. Paul\'s congregation, but it does not say where; whether the building at 10 Western Avenue is the church of 1856 or of 1872 is not confirmed. A reader marked it on the map on December 5, 2026.',
  'From Western Avenue at the corner of State Street. What the building shows was not checked for this entry.',
  'A German Lutheran congregation of 1841 at the head of Western Avenue.',
  'An active Lutheran church at 10 Western Avenue. See it from the sidewalk; service times were not checked (no page of the church\'s own was found). Park on the street where the signs allow.',
  [AGD],brick='?',tip='2026-12-05',conf='mixed'),
N('madison-avenue-presbyterian-church-albany','Madison Avenue Presbyterian Church (Sts. Mary & George Coptic Orthodox Church)','Albany','alb','worship','standing',42.65982,-73.78116,'site','view','walk','','1897',
  'The church at 820 Madison Avenue, built in 1897 as the Madison Avenue Presbyterian Church to designs by Edward Ogden & Son, the Albany firm of Edward Ogden and his son Charles; the Hoxsie blog lists it among the firm\'s buildings that survive. It is now the Sts. Mary & George Coptic Orthodox Church. A reader marked it on the map twice on December 5, 2026.',
  'From Madison Avenue. What the building shows was not checked for this entry.',
  'An 1897 Presbyterian church, now a Coptic Orthodox parish.',
  'An active Coptic Orthodox church at 820 Madison Avenue. See it from the sidewalk; service times were not checked (the church\'s own site could not be opened). Park on the street where the signs allow.',
  [HOX,PEW],brick='?',tip='2026-12-05',arch='Edward Ogden & Son',archw='Hoxsie!: "Madison Avenue Presbyterian (820 Madison, 1897)" among the works of Edward Ogden & Son'),
N('5-englewood-place-albany','5 Englewood Place (Robert W. Gibson), Albany','Albany','alb','landmark','standing',42.65870,-73.77188,'exact','view','walk','','1879–1887',
  'A mansion on Englewood Place, the short street on the north edge of Washington Park. It was part of Robin Street until the 1870s, was laid out in lots in 1879, and its large houses and carriage houses went up between 1879 and 1887. Numbers 5 and 7 were designed by Robert Gibson, the architect of the Cathedral of All Saints. After 1997 number 5 became the University at Albany president\'s residence. A reader marked a spot in front of it on December 5 and twice on December 6, 2026.',
  'From Englewood Place or the park path below it. What the house shows was not checked for this entry.',
  'A Washington Park mansion by the architect of Albany\'s Episcopal cathedral.',
  'A private residence: see it from the street or the park only.',
  [WPHD],brick='?',tip='2026-12-06',arch='Robert W. Gibson',archw='Wikipedia, Washington Park Historic District: "5 and 7 Englewood Place were designed by Robert Gibson, who also designed the All Saints Cathedral"'),
]
PIN_NOTES={
 'washington-park-lake-footbridge-albany':'The reader\'s point; on the leaf-off aerial it falls on the footbridge across the narrow middle of the lake.',
 'albany-engine-1-firehouse-washington-western':'On the building at the point of the fork between Washington and Western avenues, about 12 m north of OpenStreetMap\'s point for "Albany Engine Company Number 1", read off the leaf-off aerial; the reader\'s point (42.65918, -73.76911) is about 45 m west, on the State Street row.',
 'st-pauls-lutheran-church-western-ave-albany':'OpenStreetMap\'s building for Saint Paul\'s Evangelical Lutheran Church, 10 Western Avenue; the reader\'s point (42.65901, -73.76854) is about 15 m east.',
 'madison-avenue-presbyterian-church-albany':'OpenStreetMap\'s building for Sts. Mary & George Coptic Orthodox Church (old name Madison Avenue Presbyterian Church), 820 Madison Avenue; the reader\'s two points (42.66000, -73.78112) are about 20 m north, in the street; on the aerial the pin is on the church roof.',
 '5-englewood-place-albany':'OpenStreetMap\'s building for 5 Englewood Place; the reader\'s points (42.65873, -73.77170) are about 15 m east, at the front; on the aerial the pin is on the house.',
}
