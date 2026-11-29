# Columbia, Missouri: standing buildings and two sets of columns named in a video about the city's old buildings,
# each checked against Wikipedia, the National Register record, the University of Missouri Archives' building pages
# and the churches' and owners' own pages.
from data_b import N
from data_ma import W

def NR(n, label): return [label + ' (National Register record)', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def MUA(b, label): return [label + ' (University of Missouri Archives, MU in Brick and Mortar)', 'https://muarchives.missouri.edu/historic/buildings/' + b + '/']
DT = 'Downtown Columbia street; parking not checked.'
MU = 'University of Missouri campus, open ground; the buildings are in university use. Parking not checked: the university has visitor parking garages, but rules and fees were not read.'

BATCH={'key':'columbia_mo_eawd','label':'Columbia, Missouri: the Columns, Jesse Hall, churches, theatres and the courthouse','added':'2026-11-29 00:41'}

PLACES=[
N('the-columns-columbia-mo','The Columns (Academic Hall ruins)','Columbia','mo','curio','ruins',38.94628,-92.32878,'exact','public','walk','burned','1840–1843; burned 1892',
  'Six columns 43 feet tall, all that is left of the portico of Academic Hall, the first building of the University of Missouri, built in 1840 to 1843 to plans by Stephen Hills and the first public university building west of the Mississippi. Academic Hall burned on January 9, 1892, the fire started by an electric chandelier during a debate. The curators voted in August 1893 to take the columns down as unsafe and unsightly; townspeople protested, an architect found them sound, and the vote was reversed that December. They are a contributing structure of the Francis Quadrangle Historic District and were conserved in 2017.',
  'Six Ionic columns of limestone drums from the Hinkson Creek valley, standing free in the middle of the Francis Quadrangle lawn in front of Jesse Hall. They line up along Eighth Street, the Avenue of the Columns, with the four columns of the old courthouse at the north end.',
  'Six columns left standing in a lawn after the university\'s first building burned in 1892.',
  MU+' The Quadrangle is open ground at the south end of Eighth Street.',
  [W('The Columns (Columbia, Missouri)'), W('Francis Quadrangle'), W('Jesse Hall'), NR('73001036','Francis Quadrangle Historic District')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours='', arch='Stephen Hills', archw='Wikipedia, The Columns and Francis Quadrangle: Academic Hall was designed by Stephen Hills'),

N('jesse-hall-columbia-mo','Jesse Hall','Columbia','mo','civic','standing',38.94523,-92.32869,'exact','public','walk','','1892–1895',
  'Built as "New Academic Hall" after the old Academic Hall burned in 1892, with its dome finished in 1895, and renamed in 1922 for the retiring university president Richard Henry Jesse. It was designed by the Missouri architect Morris Frederick Bell and is his largest surviving work. It holds the chancellor\'s office and the university\'s main offices, and Jesse Auditorium, the largest hall in Columbia. Its dome rises about 180 feet over the south end of the Francis Quadrangle, part of the Francis Quadrangle Historic District on the National Register.',
  'The domed administration building at the head of the Quadrangle, behind the six columns of the old Academic Hall. A statue of Governor David R. Francis stands just northeast of its entrance. Interior not checked; Jesse Auditorium is used for concerts and shows.',
  'The domed hall that replaced the university\'s first building within three years.',
  MU,
  [W('Jesse Hall'), W('Francis Quadrangle'), MUA('Jesse','Jesse Hall'), NR('73001036','Francis Quadrangle Historic District')],
  conf='', th=None, thn=None, brick='?', hours='', arch='Morris Frederick Bell', archw='Wikipedia, Jesse Hall: "designed by Missouri architect Morris Frederick Bell"; the National Register record names Bell for the district'),

N('walter-williams-hall-columbia-mo','Walter Williams Hall','Columbia','mo','civic','standing',38.94757,-92.32791,'exact','public','walk','','1935–1937',
  'A building of the Missouri School of Journalism, the first school of journalism in the world, designed in 1935, built in 1936 and dedicated on May 10, 1937. The university archives give Jamieson & Spearl as the architects. It is named for Walter Williams, who founded the school in 1908, was its dean until 1930 and president of the university from 1930 to 1934. It stands at the northeast corner of the Francis Quadrangle.',
  'The journalism building at the northeast corner of the Quadrangle, with an archway through its tower that looks onto the Quad. Interior not checked.',
  'The home of the world\'s first school of journalism.',
  MU,
  [MUA('WalterWilliams','Walter Williams Hall'), W('Francis Quadrangle')],
  conf='', th=None, thn=None, brick='?', hours='', arch='Jamieson and Spearl', archw='University of Missouri Archives, Walter Williams Hall: "Architectural consultant: Jamieson & Spearl"'),

N('memorial-union-columbia-mo','Memorial Union and Tower','Columbia','mo','civic','standing',38.94502,-92.32530,'exact','public','walk','','1923–1926; wings 1950–1963',
  'The University of Missouri\'s student union and its memorial to the students and alumni who died in the First World War. Money was raised from 1921 and the Simon Construction Company began the Gothic tower in January 1923; the tower was dedicated on November 20, 1926. The Depression held up the wings: the north wing followed in 1950 and the south wing in 1962 to 1963. Jamieson and Spearl, who designed most of the campus buildings from 1902 into the 1950s, were the architects. The tower holds the Baird chimes and a clock.',
  'The Gothic tower between the north and south wings, at 518 Hitt Street. Interior not checked; the building is the students\' union, with dining rooms and meeting rooms, and its opening hours were not read.',
  'A Gothic tower for the university\'s dead of the First World War.',
  MU,
  [W('Memorial Union (University of Missouri)'), MUA('Union','Memorial Union')],
  conf='', th=None, thn=None, brick='?', hours='', arch='Jamieson and Spearl', builder='Simon Construction Company', archw='Wikipedia, Memorial Union: "designed by Jamieson and Spearl"; "The Simon Construction Company began work on the tower in January 1923"'),

N('rothwell-gymnasium-columbia-mo','Rothwell Gymnasium','Columbia','mo','civic','standing',38.94112,-92.32561,'exact','public','walk','','1904–1906',
  'The university gymnasium, designed in 1904 by Cope and Stewardson of St. Louis and built in 1906, named for Gideon F. Rothwell, president of the Board of Curators (the man who, by one account, ordered the Columns pulled down in 1893). It stood with Rollins Field among the university\'s first athletic grounds south of the academic buildings, and had additions in 1949 and a remodelling in 1973. With Brewer Fieldhouse it is now part of the Student Recreation Center.',
  'The old gymnasium on Hitt Street, now joined into the Student Recreation Center. What of the 1906 front shows today was not checked against a source; the university archives show it under building work in 2004. Interior not checked.',
  'The 1906 university gym now buried in a modern recreation centre.',
  MU,
  [MUA('Rothwell','Rothwell Gymnasium'), W('University of Missouri')],
  conf='mixed', th=None, thn=None, brick='?', hours='', arch='Cope and Stewardson', archw='University of Missouri Archives, Rothwell Gymnasium: "Architectural consultant: Cope and Stewardson; St. Louis, MO"'),

N('senior-hall-columbia-mo','Senior Hall, Stephens College','Columbia','mo','civic','standing',38.95038,-92.32309,'exact','view','walk','','1841; enlarged 1870 and 1890',
  'Built in 1841 as a house for Oliver Parker on the eight-acre tract where the college first stood, it was bought in 1857 by the Columbia Baptist Female College, which became Stephens College, one of the oldest women\'s colleges in the country. Enlarged in 1870 and 1890, it was the college\'s only dormitory until 1918. It was restored from 1987 and rededicated in 1990; its auditorium was pulled down in 2000 to save money. Listed on the National Register in 1977; the record names C. B. Clarke and M. Frederick Bell as its architects.',
  'The old dormitory on Waugh Street, on the Stephens College campus, now used for other purposes. Interior not checked.',
  'An 1841 house that became a women\'s college dormitory.',
  'Stephens College campus, private. View from Waugh Street and East Broadway. '+DT,
  [W('Senior Hall (Columbia, Missouri)'), W('Stephens College'), NR('77000799','Senior Hall')],
  conf='', th=None, thn=None, brick='?', hours='', arch='C. B. Clarke; Morris Frederick Bell', archw='National Register record 77000799: "Architects: Clarke, C.B.; Bell, M. Frederick"'),

N('williams-hall-columbia-college-mo','Williams Hall, Columbia College','Columbia','mo','civic','standing',38.95762,-92.32635,'exact','view','walk','','by 1851',
  'The first building of Christian Female College, chartered in 1851 as the first women\'s college west of the Mississippi chartered by a state legislature, and now Columbia College. It was an unfinished mansion of James Bennett on 29 wooded acres, which the trustees bought for $5,500; the first classes were held in it. For years it was the main classroom building and a dormitory, holding about a hundred people by 1900, when St. Clair Hall was built beside it. In the 1950s it became Practice Hall, with music rooms, and in 1969 was named for the college\'s first president, John Augustus Williams. Its wings and Victorian ornament have been taken off.',
  'A plain, square brick building in the middle of the Columbia College campus, smaller and simpler than in old pictures of the college. Interior not checked.',
  'The unfinished mansion where a women\'s college began in 1851.',
  'Columbia College campus, private. View from the campus walks off Rogers Street; visitor rules not checked. '+DT,
  [W('Columbia College (Missouri)'), ['Columbia Home magazine: Williams Hall','https://comomag.com/2017/07/26/williams-hall']],
  conf='', th=None, thn=None, brick='?', hours=''),

N('first-christian-church-columbia-mo','First Christian Church','Columbia','mo','worship','standing',38.95279,-92.32678,'exact','open','walk','','1893; education building 1929',
  'A Disciples of Christ church, the second on this site, built in 1893 to plans by T. N. Bell of Chicago in Richardsonian Romanesque style: a square bell tower, high contrasting gables, round arches and heavy rough-faced stone. Eugene Groves designed the education building added in 1929. It is still a working church and was listed on the National Register in 1991.',
  'The rough stone church with its square tower at 101 North Tenth Street, in the North Village Arts District. Interior not checked.',
  'A rough-stone Romanesque church of 1893 on Tenth Street.',
  'A working church; anyone may come to Sunday worship. Times are from the church\'s own page. '+DT,
  [W('First Christian Church (Columbia, Missouri)'), NR('91001590','First Christian Church'), ['First Christian Church','https://www.firstchristian.org/']],
  conf='', th=None, thn=None, brick='?', hours='Sundays 8:30 and 10:30 a.m.; in summer one service, 9:30 a.m.', arch='T. N. Bell; Eugene Groves', archw='Wikipedia and the National Register record: the church "designed by T.N. Bell of Chicago"; the education building "designed by Eugene Groves"'),

N('missouri-united-methodist-church-columbia','Missouri United Methodist Church','Columbia','mo','worship','standing',38.94925,-92.32714,'exact','open','walk','','1925–1930',
  'The congregation formed the first Methodist church in Columbia in 1837. This Late Gothic Revival church of Indiana Bedford limestone on Ninth Street was built between 1925 and 1930; the National Register record names John A. Epple as architect. Its sanctuary seats 1,000, and it has a large Skinner pipe organ of 1928 (Opus 750). Listed on the National Register in 1980.',
  'A Gothic limestone church with a bell tower at 204 South Ninth Street, across from the Missouri Theatre. Its stained glass, among it the big History of Methodism window at the back of the sanctuary, is called some of the most detailed in mid-Missouri. Interior not checked otherwise; it can be seen at services.',
  'A limestone Gothic church with a Skinner organ and a window of Methodist history.',
  'A working church; anyone may come to services. Times are from the church\'s own page. '+DT,
  [W('Missouri United Methodist Church'), NR('80002312','Missouri United Methodist Church'), ['Missouri United Methodist Church: New to MUMC','https://moumc.org/new-to-mumc']],
  conf='', th=None, thn=None, brick='?', hours='Sundays 8 a.m. chapel, 9:30 a.m. modern, 11 a.m. traditional', arch='John A. Epple', archw='National Register record 80002312: "Architects: Epple, John A."'),

N('missouri-theatre-columbia-mo','Missouri Theatre','Columbia','mo','civic','standing',38.94919,-92.32783,'exact','open','walk','','1928–',
  'A movie palace and vaudeville house designed by the Boller Brothers, said to be modelled on the Paris Opera, which opened on October 5, 1928, at a cost of over $400,000. It is Columbia\'s only surviving movie palace from before the Depression. The University of Missouri leased it from 2011 and has owned it since July 1, 2014; it is the home of the Missouri Symphony Orchestra and one of the main stages of the university\'s School of Music. Listed on the National Register in 1979.',
  'The theatre takes up most of the block of Ninth Street between Locust and Elm streets, at 203 South Ninth Street. Its auditorium is decorated in the baroque and rococo manner of Louis XIV and XV, and is seen by going to a performance.',
  'A 1928 opera-house-style movie palace on Ninth Street.',
  'Owned by the University of Missouri and open for performances; see the university\'s arts page for what is on. Box office hours were not found on that page. '+DT,
  [W('Missouri Theatre (Columbia, Missouri)'), NR('79001349','Missouri Theater'), ['Mizzou Arts: Missouri Theatre','https://mizzouarts.missouri.edu/missouri-theatre']],
  conf='', th=None, thn=None, brick='?', hours='?', arch='Boller Brothers', archw='Wikipedia and the National Register record: "designed ... by the Boller Brothers"'),

N('hall-theatre-columbia-mo','Hall Theatre','Columbia','mo','civic','standing',38.95028,-92.32727,'exact','view','walk','','1916–',
  'Opened on August 28, 1916 as a house for vaudeville and films, built by Thomas Calvin Hall of Moberly, who also built the Varsity Theatre (now The Blue Note) in Columbia. It became an art-film house by the 1960s, closed for summers, and was bought in 1987 by a man who meant to make it a conference centre. Its main interior is gone; the building has since held a restaurant, and a 2026 radio report calls it unused.',
  'The stone-fronted building at 102 South Ninth Street, where the name "Hall" cut in the stone of the front is said to be the only sign left that it was a theatre. Whether it is in use now was not checked. Interior not checked.',
  'A 1916 movie palace whose only trace is its name in stone.',
  'Privately owned. View from Ninth Street. '+DT,
  [['Cinema Treasures: Hall Theatre','https://cinematreasures.org/theaters/5107'], ['KBIA: The winding history of Columbia\'s Hall Theatre','https://www.kbia.org/podcast/reverberations/2026-05-05/the-winding-history-of-columbias-hall-theatre-from-movie-palace-to-panera']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('boone-county-courthouse-columbia-mo','Boone County Courthouse','Columbia','mo','civic','standing',38.95309,-92.32900,'exact','view','walk','','1906–1909',
  'The third courthouse on this square, built in 1906 to 1909 for around $100,000 to plans by John H. Felt, with J. A. McCarter as contractor; it was set at the corner of the square so that the four columns of its predecessor could stay. It is the seat of the 13th Judicial Circuit, which covers Boone and Callaway counties, and a contributing building of the Downtown Columbia Historic District. The first courthouse here held a studio of George Caleb Bingham.',
  'The courthouse at 705 East Walnut Street in the county government square, with war memorials on the lawn. Interior not checked.',
  'The 1909 courthouse built off to one side to spare the old columns.',
  'Boone County\'s working courthouse; the building is open for court business, and visitor rules and hours were not checked. View from Walnut Street and the square. '+DT,
  [W('Boone County Courthouse (Missouri)'), ['Columbia Home magazine: Boone County Courthouse','https://comomag.com/2014/09/25/boone-county-courthouse/']],
  conf='', th=None, thn=None, brick='?', hours='', arch='John H. Felt', builder='J. A. McCarter', archw='Wikipedia, Boone County Courthouse: architect John H. Felt; Columbia Home magazine: "completed by contractor J.A. McCarter"'),

N('old-courthouse-columns-columbia-mo','Courthouse Columns (1847 courthouse)','Columbia','mo','curio','ruins',38.95271,-92.32860,'exact','public','walk','','1846–1847; razed 1909',
  'Four Doric columns, all that is left of Boone County\'s second courthouse, which faced south down Eighth Street so that its columns lined up with those of Academic Hall at the university. The sources differ on its date: a local preservation group gives 1847, and Columbia Home magazine says $15,000 had been set aside for it by 1846. When the present courthouse was nearly done in 1909 the old one was razed; townspeople protested and the columns were kept. The magazine says the architect is believed to have been W. M. Winter.',
  'Four columns standing on their own at the head of Eighth Street where it meets Walnut Street, the north end of the Avenue of the Columns; looking south down the street you see Jesse Hall and the Academic Hall columns.',
  'The four columns at one end of an avenue that has six more at the other.',
  'Boone County government square, open ground on Walnut Street at Eighth Street. '+DT,
  [W('Avenue of the Columns'), ['CoMo Preservation: Avenue of the Columns, part one','https://www.comopreservation.org/historiccomoblog/avenueofthecolumnspart1'], ['Columbia Home magazine: Boone County Courthouse','https://comomag.com/2014/09/25/boone-county-courthouse/']],
  conf='mixed', th=None, thn=None, brick='?', hours='', apart='boone-county-courthouse-columbia-mo: the columns of the razed 1847 courthouse, standing apart from the present 1909 building'),
]

PIN_NOTES={
'the-columns-columbia-mo':'Wikipedia\'s coordinate for The Columns, on the middle of the Quadrangle lawn. The aerial shows the pin on it.',
'jesse-hall-columbia-mo':'OpenStreetMap\'s point for Jesse Hall. The aerial shows the pin on it.',
'walter-williams-hall-columbia-mo':'OpenStreetMap\'s point for Walter Williams Hall. The aerial shows the pin on it.',
'memorial-union-columbia-mo':'OpenStreetMap\'s point for the Memorial Union, 518 Hitt Street. The aerial shows the pin on it.',
'rothwell-gymnasium-columbia-mo':'OpenStreetMap\'s outline named Rothwell Gym, within the Student Recreation Center. The aerial shows the pin on it.',
'senior-hall-columbia-mo':'OpenStreetMap\'s point for Historic Senior Hall on Waugh Street. The aerial shows the pin on it.',
'williams-hall-columbia-college-mo':'OpenStreetMap\'s point for Williams Hall on the Columbia College campus. The aerial shows the pin on it.',
'first-christian-church-columbia-mo':'Address lookup of 101 North Tenth Street. The aerial shows the pin on it.',
'missouri-united-methodist-church-columbia':'Address lookup of 204 South Ninth Street. The aerial shows the pin on it.',
'missouri-theatre-columbia-mo':'Address lookup of 203 South Ninth Street. The aerial shows the pin on it.',
'hall-theatre-columbia-mo':'Address lookup of 102 South Ninth Street, the address Cinema Treasures gives. The aerial shows the pin on it.',
'boone-county-courthouse-columbia-mo':'Address lookup of 705 East Walnut Street. The aerial shows the pin on it.',
'old-courthouse-columns-columbia-mo':'OpenStreetMap\'s point named Courthouse Columns, on Walnut Street at Eighth Street. The aerial shows the pin on it.',
}
