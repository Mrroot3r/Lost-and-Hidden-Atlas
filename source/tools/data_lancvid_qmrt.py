# November 28, 2026: Lancaster, Pennsylvania: standing buildings named in a video about the city's old buildings, each
# checked against sources opened for this batch (the video itself is only a tip). Sources read: SAH Archipedia
# (Buildings of Pennsylvania, George E. Thomas, 2012), Wikipedia (the city's Register list and the buildings' own
# articles), the National Register record for Central Market, Central Market's own page, Holy Trinity Lutheran
# Church's own page and the Fulton Theatre's visitor page. Interiors were not visited by any source opened unless the
# entry says so.
from data_b import N
from data_ma import W

def L(t,u):
    return [t,u]

def SA(n):
    return ['SAH Archipedia (Buildings of Pennsylvania)','https://sah-archipedia.org/buildings/PA-02-LA'+n]

def NR(n):
    return ['National Register record '+n,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

BATCH={'key':'lancvid_qmrt','label':'Pennsylvania: Lancaster, buildings named in a video','added':'2026-11-28 22:42'}

PARK='Downtown Lancaster, on a city street. The Fulton Theatre\'s visitor page says the city has 946 parking meters (a two-hour limit, 8 a.m. to 6 p.m., Monday to Saturday) and that the garages are run mostly by the Lancaster Parking Authority.'
FM='On the campus of Franklin & Marshall College, a private college, off College Avenue on the west side of the city. Look from the campus walks and the street; whether visitors may go in was not checked. Street parking on College Avenue and the streets round the campus; parking rules not checked.'

PLACES=[
N('central-market-lancaster-pa','Central Market','Lancaster','pae','civic','standing',40.03827,-76.30648,'exact','open','walk','','1889',
  'A public market on a lot set aside for one in the 1730s; King George II chartered the market in 1742 and the first market building went up on the site in 1757. The present hall was built in 1889 to plans by James H. Warner: wooden columns and Howe trusses carry the roof inside brick walls in the Richardsonian Romanesque manner. Wikipedia says it was the oldest market in the United States run by a city until it passed to a trust in 2005.',
  'The brick hall with two corner towers about 72 feet high framing a big gable on the south front, and a hipped and gabled terra-cotta roof. SAH Archipedia says a datestone on the east tower names the architect, the builder and the men who commissioned it. About 60 stands inside sell farm food, cheese, meat, baked goods and flowers.',
  '','23 North Market Street, behind Penn Square, run by the Central Market Trust. Open to all on market days; its own page gives the hours, which change in holiday weeks. '+PARK,
  [W('Central Market (Lancaster)'),SA('9'),NR('72001127'),L('Central Market (hours)','https://www.centralmarketlancaster.com/')],brick='?',
  arch='James H. Warner',archw='SAH Archipedia; Wikipedia',hours='Tuesday, Friday and Saturday 6 a.m. to 3 p.m. (holiday weeks differ: see its page)'),
N('lancaster-county-courthouse-pa','Lancaster County Courthouse (1850s)','Lancaster','pae','civic','standing',40.03857,-76.30394,'exact','view','walk','','1852–1928',
  'The county moved its court from Penn Square to this larger site a block east. The first part was designed by Samuel Sloan of Philadelphia and built in the 1850s; a north wing by James H. Warner followed in the 1890s, and C. Emlen Urban added the low wings beside the front stair and redid the inside in the 1920s. The dates differ: Wikipedia gives 1852 to 1855, 1896 to 1898 and 1926 to 1927, and SAH Archipedia gives 1852 to 1854, 1898 and 1928.',
  'A freestanding portico of local Cocalico sandstone with terra-cotta Corinthian capitals on the south, a second portico on the side, and a great copper-clad dome topped by a figure of Justice. SAH Archipedia says cast-iron columns from Sloan\'s inside survive. A plain modern annex of 1970 stands to the north. Interior not checked.',
  '','50 North Duke Street at East King Street, a county building in use. Look from the street; going in on court business was not checked. '+PARK,
  [W('Lancaster County Courthouse (Pennsylvania)'),SA('15')],conf='mixed',brick='?',
  arch='Samuel Sloan; James H. Warner; C. Emlen Urban',archw='SAH Archipedia; Wikipedia'),
N('first-reformed-church-lancaster-pa','First Reformed Church','Lancaster','pae','worship','standing',40.03955,-76.30481,'exact','view','walk','','1851–1854',
  'The church of the German Reformed congregation, now First Reformed United Church of Christ, built from 1851 to 1854 to plans by Jacob Wall of Baltimore, with work again in 1877. SAH Archipedia says Wall gave it two towers because they made more show for less money than one great tower, and that the towers copy on a small scale the steeple of Holy Trinity Lutheran a few streets away.',
  'The two-towered front on East Orange Street. SAH Archipedia says the nearly square hall inside has a shallow plaster dome that spreads the sound, in rich Victorian colours. Interior not checked.',
  '','40 East Orange Street, an active church. Look from the street; service times were not found (the address given for its website now shows an unrelated site). '+PARK,
  [SA('16')],brick='yes',bcol='red',arch='Jacob Wall',archw='SAH Archipedia'),
N('old-main-franklin-marshall','Old Main, Goethean Hall and Diagnothian Hall','Lancaster','pae','inst','standing',40.04541,-76.32003,'exact','view','walk','','1854–1857',
  'The first buildings of Franklin and Marshall College, formed in 1853 when Franklin College of Lancaster joined with Marshall College of Mercersburg. Old Main was built from 1854 to 1856 to plans by Dixon, Balburnie and Dixon, and the two society halls beside it were finished in 1857; the chapel was made larger in 1874. Wikipedia says the buildings served as a military hospital during the Civil War, after the Battle of Gettysburg.',
  'Old Main: three stories in the Gothic Revival style, T-shaped with wings, a four-story square entrance tower and five-story octagonal turrets. Goethean Hall and Diagnothian Hall stand either side, two and a half stories with steep gables and stepped gable ends. Interior not checked.',
  '',FM,
  [W('Old Main, Goethean Hall, and Diagnothian Hall'),SA('24')],brick='?',
  arch='Dixon, Balburnie & Dixon',archw='Wikipedia (from the National Register listing)'),
N('griest-building-lancaster-pa','W. W. Griest Building','Lancaster','pae','civic','standing',40.03828,-76.30600,'exact','view','walk','','1924–1925',
  'A fourteen-story office tower on Penn Square, designed by C. Emlen Urban and built in 1924 and 1925 for the Conestoga Traction Company, and named for William Walton Griest, a congressman and head of the city\'s utilities. It is a steel frame faced in granite, limestone and terra cotta, in the Italian Renaissance manner, shaped like a giant column with a base, a shaft and a crowning top.',
  'The tower on the north side of Penn Square, the second tallest building in the city. Wikipedia says a 53-foot tower was added on the roof in 1976, and that the twelfth floor once held a 300-seat auditorium with a painted ceiling. Interior not checked.',
  '','8 North Queen Street on Penn Square, an office building. Look from the square. '+PARK,
  [W('W. W. Griest Building'),SA('10')],brick='no',
  arch='C. Emlen Urban',archw='SAH Archipedia; Wikipedia'),
N('hamilton-watch-complex-lancaster','Hamilton Watch Complex','Lancaster','pae','industry','standing',40.03924,-76.32379,'site','view','walk','','1874–1980',
  'The works of the Hamilton Watch Company, which made watches here from its founding in 1892 until 1980. The first building was put up in 1874 and 1875 for the Adams and Perry Watch Manufacturing Company, to a Second Empire design by Clarence Luther Stiles of Chicago. The four-story brick works grew into a rough E with wings to the north; the main building is now apartments and condominiums, and the office building is a Montessori school.',
  'Two clock towers about 90 feet high with copper-trimmed mansard roofs and four-faced clocks, on Columbia Avenue. A separate four-story Art Deco office building stands between them, and the west wing is a plainer later design. Interior not checked.',
  '','On Columbia Avenue (Route 462) at the west edge of the city, now private homes and a school. Look from the street. Street parking nearby; rules not checked.',
  [W('Hamilton Watch Complex')],brick='?',
  arch='Clarence Luther Stiles',archw='Wikipedia: the first building'),
N('lancaster-county-prison-pa','Lancaster County Prison','Lancaster','pae','inst','standing',40.04028,-76.29241,'exact','view','walk','','1848–1851',
  'The county jail, designed by John Haviland, who also drew Eastern State Penitentiary in Philadelphia. SAH Archipedia dates it 1848 to 1850 and Wikipedia says it was built in 1851. It is styled as a castle, after Lancaster Castle in England, from which the city takes its name. Wikipedia says hangings were held here until 1912 and that it is still the county prison.',
  'Battlemented towers of orange Cocalico stone on East King Street, set among row houses.',
  '','625 East King Street. A working prison: look from the public sidewalk only. Street parking on East King Street and the side streets; rules not checked.',
  [W('Lancaster County Prison'),SA('6')],conf='mixed',brick='?',
  arch='John Haviland',archw='SAH Archipedia'),
N('lark-hall-lancaster-seminary','Lark Hall, Lancaster Theological Seminary','Lancaster','pae','inst','standing',40.04527,-76.31796,'exact','view','walk','','1893–1894',
  'The German Reformed seminary began at Carlisle in 1825, moved to York and Mercersburg, and followed Marshall College to Lancaster in 1871. In 1893 and 1894 it built this one building for classrooms, offices and a chapel, to plans by John Smith of Harrisburg; it was restored in 1977. In 2025 the seminary was taken over by Moravian University as part of its school of theology.',
  'A big round-headed entrance arch in the manner of H. H. Richardson, and parts of very different shapes, among them the half-round chapel. SAH Archipedia calls it a regional treasure. Interior not checked.',
  '','555 West James Street, on the seminary campus beside Franklin & Marshall College. Look from the street; whether visitors may go in was not checked. Street parking nearby; rules not checked.',
  [SA('25'),W('Lancaster Theological Seminary')],brick='?',
  arch='John Smith',archw='SAH Archipedia'),
N('holy-trinity-lutheran-lancaster-pa','Holy Trinity Lutheran Church','Lancaster','pae','worship','standing',40.03761,-76.30322,'exact','open','walk','','1761–1766',
  'The German Lutheran congregation, formed in 1730, built this church from 1761 to 1766, perhaps to plans by the local joiner Johannes Grosch; the steeple was added in 1794 by Abraham Colladay, a Philadelphia master builder. SAH Archipedia says the church was altered a little in the 1850s but its core remains. Thomas Mifflin and Thomas Wharton, early heads of the state, are buried in its churchyard.',
  'The tall steeple over a pedimented door on South Duke Street, and a state historical marker for Mifflin and Wharton on Duke Street. Interior not checked.',
  '','31 South Duke Street, an active church. Its own page gives Sunday worship; other times not checked. '+PARK,
  [W('Holy Trinity Lutheran Church (Lancaster, Pennsylvania)'),SA('14'),L('Holy Trinity Lutheran Church','https://trinitylancaster.org/')],brick='yes',bcol='red',
  arch='Abraham Colladay',archw='SAH Archipedia: the steeple of 1794',hours='Sunday worship 9:30 a.m.'),
N('fulton-opera-house-lancaster','Fulton Opera House','Lancaster','pae','civic','standing',40.03803,-76.30823,'exact','open','walk','','1852',
  'A public hall for lectures and shows, built in 1852 on the foundations of the old county jail and named Fulton Hall after Robert Fulton. In that jail in December 1763 the Paxton Boys killed the last of the Conestoga people held there. Edwin Forrest Durang made the hall an opera house in 1873, C. Emlen Urban rebuilt the auditorium in 1905, and after years as a cinema it was restored from the 1960s; the inside was redone in 1995. It is a National Historic Landmark and a working theatre.',
  'An Italianate front with a statue of Robert Fulton in the central niche, and inside a neo-Baroque auditorium with two balconies. Seen by going to a performance.',
  '','12 North Prince Street, run by the Fulton Theatre. Open for performances; see its calendar (opening times not read). '+PARK,
  [W('Fulton Opera House'),SA('12'),L('Fulton Theatre: visit','https://thefulton.org/visit/')],brick='?',
  arch='Sloan & Stewart; Edwin Forrest Durang; C. Emlen Urban',archw='SAH Archipedia',hours='?'),
N('lancaster-city-hall-old-post-office','City Hall (old Post Office)','Lancaster','pae','civic','standing',40.04031,-76.30433,'exact','view','walk','','1890–1892',
  'Built from 1890 to 1892 as the federal post office and courthouse, by the office of the federal government\'s architect: SAH Archipedia names William A. Freret with a question mark and says it was mostly built under his successors. When a new post office opened on West Chestnut Street in 1929 this building became Lancaster\'s city hall, in place of the old one on Penn Square.',
  'A projecting centre block between set-back wings, much in the Second Empire manner, and a tall tower with a balconied belfry.',
  '','120 North Duke Street, the city\'s offices. Look from the street; going in on city business was not checked. '+PARK,
  [SA('17')],apart='old-city-hall-lancaster-pa: the city hall of 1795 on Penn Square, two blocks away; this is the post office of 1892 that took over as city hall',
  brick='?',arch='William A. Freret',archw='SAH Archipedia, which names him with a question mark'),
N('soldiers-sailors-monument-lancaster-pa','Soldiers and Sailors Monument','Lancaster','pae','curio','standing',40.03796,-76.30569,'exact','public','walk','','1874',
  'A Gothic Revival Civil War memorial, 43 feet high, dedicated on July 4, 1874, to the Lancaster men of the Union army and navy. It stands where the old county courthouse stood, in which the Treaty of Lancaster with the Iroquois was signed in 1744 and the Continental Congress met on September 27, 1777.',
  'A granite pillar topped by a robed woman holding a sword and shield, the Genius of Liberty, in the middle of Penn Square at King and Queen Streets.',
  '','In Penn Square, a public square in the middle of the city. Cross with the traffic signals. '+PARK,
  [W('Soldiers and Sailors Monument (Lancaster, Pennsylvania)')],brick='no'),
N('st-james-episcopal-lancaster-pa','St. James\' Episcopal Church','Lancaster','pae','worship','standing',40.03993,-76.30347,'exact','view','walk','','1748–1893',
  'The Episcopal parish church, begun in 1748. Charles M. Burns of Philadelphia added a brick apse in 1871 and about twenty years later wrapped the colonial church in an Italian Romanesque skin, which SAH Archipedia says explains its odd proportions. Mercer tile floors were laid early in the 1900s.',
  'The Romanesque front and the brick apse at the back, and next door the Colonial Revival parish house of 1903 by C. Emlen Urban. Interior not checked.',
  '','North Duke Street at East Orange Street, an active church. Look from the street and the churchyard; service times were not checked (its website did not open). '+PARK,
  [SA('18')],brick='yes',bcol='red',arch='Charles M. Burns',archw='SAH Archipedia: the 1871 and 1893 work'),
N('thaddeus-stevens-college-lancaster','Thaddeus Stevens College of Technology','Lancaster','pae','inst','standing',40.03799,-76.28882,'site','view','walk','','1905–1910',
  'A trade school paid for by a bequest from Thaddeus Stevens, who asked that no pupil be refused or treated differently because of race or religion. It opened in 1905 as the Stevens Trade School and is now a public technical college. The first buildings were put up from 1906 to 1910 to plans by Paul and Seymour Davis, who borrowed the central clock tower and big windows from the factories of the day.',
  'A brick campus with Italianate detail and a clock tower on East King Street, with newer college buildings round it. Interior not checked.',
  '','750 East King Street, a public college. Look from the street; whether visitors may walk the campus was not checked. Street parking on East King Street; rules not checked.',
  [W('Thaddeus Stevens College of Technology'),SA('5')],brick='?',
  arch='Paul and Seymour Davis',archw='SAH Archipedia'),
]

PIN_NOTES={
 'central-market-lancaster-pa':'OpenStreetMap marketplace at 23 North Market Street; the street-address lookup gives the same spot The state leaf-off aerial shows the pin on the building.',
 'lancaster-county-courthouse-pa':'OpenStreetMap courthouse at 50 North Duke Street; Wikipedia gives a point about 40 m south-west The state leaf-off aerial shows the pin on the building.',
 'first-reformed-church-lancaster-pa':'OpenStreetMap church at 40 East Orange Street; the street-address lookup gives the same spot The state leaf-off aerial shows the pin on the building.',
 'old-main-franklin-marshall':'OpenStreetMap building named Old Main; Goethean Hall is about 40 m south and Diagnothian Hall 20 m north The state leaf-off aerial shows the pin on the building.',
 'griest-building-lancaster-pa':'OpenStreetMap building named W. W. Griest Building at 8 North Queen Street The state leaf-off aerial shows the pin on the building.',
 'hamilton-watch-complex-lancaster':'OpenStreetMap building named Hamilton Watch Complex; the complex spreads over several buildings, so the pin is site The state leaf-off aerial shows the pin on the building.',
 'lancaster-county-prison-pa':'OpenStreetMap prison at 625 East King Street; the street-address lookup gives the same spot The state leaf-off aerial shows the pin on the building.',
 'lark-hall-lancaster-seminary':'OpenStreetMap building named Lark Building on the seminary campus, at 555 West James Street The state leaf-off aerial shows the pin on the building.',
 'holy-trinity-lutheran-lancaster-pa':'OpenStreetMap church at 31 South Duke Street The state leaf-off aerial shows the pin on the building.',
 'fulton-opera-house-lancaster':'OpenStreetMap theatre at 12 North Prince Street The state leaf-off aerial shows the pin on the building.',
 'lancaster-city-hall-old-post-office':'Street-address lookup for Lancaster City Hall, 120 North Duke Street The state leaf-off aerial shows the pin on the building.',
 'soldiers-sailors-monument-lancaster-pa':'OpenStreetMap monument in Penn Square The state leaf-off aerial shows the pin on the building.',
 'st-james-episcopal-lancaster-pa':'OpenStreetMap church on North Duke Street; SAH Archipedia gives 119 North Duke Street and OpenStreetMap 103 The state leaf-off aerial shows the pin on the building.',
 'thaddeus-stevens-college-lancaster':'Street-address lookup for 750 East King Street; which building is the 1906 one with the clock tower was not settled, so the pin is site The state leaf-off aerial shows the pin on the building.',
}
