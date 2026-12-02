# November 30, 2026: Delaware, sixth pass, Sussex and Kent counties. Ground taken with tools/choose.py --thinnest.
# Facts come only from sources read in this session: the Park Service's Register records and nomination forms
# (where the form's text could be read) and Wikipedia articles read as raw text. Hours and owners were mostly not
# found on the pages of whoever runs these places, and each entry says so.
from data_b import N
from data_ma import W

NPS='https://npgallery.nps.gov/AssetDetail/NRIS/'

BATCH={'key':'de_rwqn','label':'Delaware: lost follies and churches, farms and houses, Sussex and Kent','added':'2026-11-30 10:31'}

PLACES=[
N('portsville-lighthouse-site','Portsville "Lighthouse" site','Portsville','de','curio','gone',38.56222,-75.62917,'area','view','drive','','1932-1934',
  'A folly, not a working lighthouse. Judge Edward R. Koch, a New York State supreme court justice, bought the property on Broad Creek in 1930. He had the old Portsville shirt factory moved against the back of an early-1800s one-room house, then had local carpenters raise a six-story shingled tower between 1932 and 1934, built of cypress spars cut from the creek edge. The Register form (1987) calls it the only folly from before World War II still standing in Delaware; the small light room on top had been blown off in a storm in 1979. Wikipedia says the tower was torn down in the mid-1990s because of its condition, and that the house burned in February 2010 and was taken down that July. Wikipedia adds that the state keeps the site as a fishing access area.',
  'Nothing of the tower or house is reported to remain; the site is a creek-side lot on the north side of County Road 493 above Broad Creek. What is there now was not checked.',
  'Delaware\'s oldest folly, a make-believe lighthouse, burned in 2010.',
  'Wikipedia says the state of Delaware keeps the site as a fishing access area (about 1.8 acres), but the public-land layer on the map does not show it and no state page was found to confirm that, hours or parking. Look from the road and read any signs on arrival.',
  [['National Register record: Portsville Lighthouse',NPS+'87001514'],W('Portsville Lighthouse')],
  brick='?'),

N('blackwater-presbyterian-church-site','Blackwater Presbyterian Church site','Clarksville','de','worship','gone',38.54556,-75.16194,'site','view','drive','','1767, rebuilt 1893',
  'Built in 1767, a small frame chapel (35 by 30 feet) and the oldest Presbyterian church building in southern Delaware; the Register form says a marble plaque inside gave 1767 and the rebuilding in 1893. The congregation began in 1763 under Rev. Charles Tennent, and was dissolved in 1921; the Tunnell family held reunions there from 1927 and a DAR chapter repaired it. The form describes cypress clapboards on the west wall, a gallery on lambs-tongue posts, plain pews, two Victorian stoves and a brick wall around the churchyard. Wikipedia says the church was structurally unsound and was demolished in May 2018.',
  'The churchyard at the corner of Routes 54 and 346. Whether the brick wall or any graves can be seen from the road was not checked.',
  'A 1767 Presbyterian chapel in the Blackwater country, pulled down in 2018.',
  'The form (1976) lists a trust at Laurel as owner; the present owner was not checked. Look only from the road.',
  [['National Register record: Blackwater Presbyterian Church',NPS+'76000583'],W('Blackwater Presbyterian Church')],
  brick='?'),

N('teddys-tavern-ellendale','Teddy\'s Tavern (Blue Hen Garage), Ellendale','Ellendale','de','landmark','standing',38.81472,-75.43861,'site','view','drive','','1923, tavern from 1937',
  'Built about 1923 as the Blue Hen Garage, a service station for motorists on the new Du Pont Highway, and turned into a roadside tavern in 1937. Wikipedia describes a one-story brick building in Mission/Spanish Revival style with a low parapet, exposed rafter ends and a porch held up by four heavy conical brick-and-concrete columns, and says it is one of the few pre-1940 service stations or roadside taverns left in Delaware. Another summary of the Register form calls it blue and yellow painted stucco over a wood frame; the two descriptions were not reconciled.',
  'The conical porch columns and the low Spanish-style parapet beside the old highway. Whether it is still open as a tavern or package store was not found.',
  'A 1923 garage that became a roadside tavern.',
  'It stands on the east side of Du Pont Boulevard (U.S. 113), 0.6 mile north of Route 16. Present use, owner, hours and parking were not checked; look from the road.',
  [['National Register record: Teddy\'s Tavern',NPS+'91000911'],W('Teddy\'s Tavern')],
  brick='?'),

N('indian-mission-school-millsboro','Indian Mission School (Nanticoke Indian Center), Millsboro','Millsboro','de','inst','standing',38.60605,-75.21175,'site','view','drive','','1948',
  'A one-story stuccoed masonry school with a gable roof and a concrete-block entrance porch, built in 1948 to replace a one-room frame school destroyed by fire. The Register form says the Nanticoke community built it after early-twentieth-century school reforms placed their children in schools with Black students and teachers, and that it became the focus of the Nanticoke Indian Association, which owns the lot (210 by 175 feet). Wikipedia calls it the Nanticoke Indian Center.',
  'The plain stuccoed schoolhouse on Route 24 with its six-over-six and nine-over-nine windows and block porch. Interior not checked.',
  'The 1948 school the Nanticoke community built for itself.',
  'Owned by the Nanticoke Indian Association (per the 1979 form). It stands on Route 24 between County Roads 312A and 313A. Visiting hours were not found; look from the road or contact the Association. Parking not checked.',
  [['National Register record: Indian Mission School',NPS+'79003312'],W('Indian Mission School')],
  brick='no'),

N('egglinton-hall-milford','Egglinton Hall, Milford','Milford','de','landmark','standing',38.90944,-75.42083,'site','view','drive','','c. 1790, porch 1828',
  'A house built about 1790 by Henry Egglinton, noted for its Greek Revival features, above all the two-story porch added in 1828. The Rev. Truston P. McColley, a Methodist preacher, businessman and president of the 1852 Delaware Constitutional Convention, lived here from 1828 to 1874; Wikipedia says he helped start southern Delaware\'s peach industry and organized a railroad at Milford.',
  'The two-story porch. Interior not checked.',
  'A c. 1790 house with a two-story Greek Revival porch.',
  'Treated as private; ownership and any opening were not found. Look from the public street. Parking not checked.',
  [['National Register record: Egglinton Hall',NPS+'83001359'],W('Egglinton Hall')],
  brick='?'),

N('hopkins-covered-bridge-farm-lewes','Hopkins Covered Bridge Farm, near Lewes','Lewes','de','landmark','standing',38.71944,-75.22056,'area','view','drive','','c. 1868, barn 1925',
  'A farm with a house built about 1868: two stories, five bays, frame, with vernacular Gothic details, a three-bay porch and a two-story rear wing. Wikipedia lists a dairy barn designed by Rodney O\'Neil (1925, 1936), a milk house of 1925 and a silo of about 1938-1939.',
  'The Gothic-detailed farmhouse and the dairy barn and silo. Interior not checked.',
  'A working dairy farm of the 1920s with a Gothic house.',
  'Treated as private farmland; the pin is the Register\'s approximate point. Look only from the public road. Parking not checked.',
  [['National Register record: Hopkins\' Covered Bridge Farm',NPS+'91000912'],W('Hopkins Covered Bridge Farm')],
  brick='no',arch='Rodney O\'Neil',archw='Wikipedia: dairy barn designed by Rodney O\'Neil (1925, 1936)'),

N('messick-house-georgetown','Dr. John W. Messick House and Office, Georgetown','Georgetown','de','landmark','standing',38.6917,-75.3836,'site','view','drive','','1876',
  'Built in 1876 as a doctor\'s house and office at 144 East Market Street: a one-and-a-half-story L-shaped frame house with a two-story five-bay rear wing and a recessed turret forming a fourth bay, in Late Gothic Revival style under a Second Empire mansard roof (Wikipedia).',
  'The turret and mansard roof on a small-town street. Interior not checked.',
  'A country doctor\'s turreted house of 1876.',
  'Treated as private; present use not checked. Look from East Market Street. Parking not checked.',
  [['National Register record: Dr. John W. Messick House and Office',NPS+'87001499'],W('Dr. John W. Messick House and Office')],
  brick='no'),

N('gardiner-wright-mansion-georgetown','Gardiner Wright Mansion (The Marsh House), Georgetown','Georgetown','de','landmark','standing',38.68527,-75.38322,'site','view','drive','','1841',
  'Built in 1841: a two-story stuccoed brick house of two parallel rectangular sections joined by a two-story brick central hall, described by Wikipedia as a Regency mansion. It was renovated heavily in the late 1940s. A wood shed and a two-level milk house also stand on the property.',
  'The stuccoed brick block and its central hall. Interior not checked.',
  'A Regency-style brick mansion of 1841.',
  'Treated as private; present use not checked. Look from the street. Parking not checked.',
  [['National Register record: Gardiner Wright Mansion',NPS+'79000650'],W('Gardiner Wright Mansion')],
  brick='no'),

N('golden-mine-milford','Golden Mine, Milford','Milford','de','landmark','standing',38.90528,-75.48556,'area','view','drive','','c. 1763 to before 1780',
  'A cypress-shingled frame house with a brick wing, on a tract of about 800 acres held by land companies from 1686 to 1763. The Register form says it is uncertain whether it was built before or after 1763; if before, it is a rare surviving house of a tenant on an absentee landlord\'s land. Before 1780 it was enlarged to its present size. Inside, the form describes an original hall with a large cooking fireplace, a winding stair, exposed beaded joists and a paneled single-board partition setting off a small \'preacher\'s room\' with a corner fireplace, and says the end walls have windows, unusual for a Delaware house of its date.',
  'The steep gable roof, double front doors and cypress shingles. Interior as described in 1978; present condition not checked.',
  'A colonial farmhouse with a paneled partition and a preacher\'s room.',
  'Treated as private; the pin is the Register\'s approximate point. Look only from the public road. Parking not checked.',
  [['National Register record: Golden Mine',NPS+'78000891'],W('Golden Mine')],
  brick='?'),

N('mifflin-marim-complex-dover','Mifflin-Marim Agricultural Complex, near Little Creek','Dover','de','landmark','standing',39.21111,-75.50167,'area','view','drive','','after 1818',
  'A five-bay, center-hall, two-story brick house built after 1818 but on an eighteenth-century model: raised foundation, Flemish-bond front, Federal mantels with reeded pilasters, and faded stencilled borders of ships, anchors and fleurs-de-lis in the parlor and stair hall. A group of nineteenth- and early-twentieth-century outbuildings (barn, stable, frame corn crib and granary on brick piers, sheds) stands to the north and east. The form puts it east of Route 9 about two miles south of Leipsic, near Bombay Hook National Wildlife Refuge marsh.',
  'The brick farmhouse and its well-kept outbuildings among flat potato, corn and soybean fields. Interior as described in 1984.',
  'A brick farm of the 1820s built to look like the 1770s.',
  'Treated as private farmland; look only from Route 9. Parking not checked.',
  [['National Register record: Mifflin-Marim Agricultural Complex',NPS+'84000269'],W('Mifflin-Marim Agricultural Complex')],
  brick='yes'),

N('delaware-state-museum-dover','Delaware State Museum (Old Presbyterian Church), Dover','Dover','de','inst','standing',39.15609,-75.52717,'area','open','drive','','1790',
  'A museum complex on Meeting House Square, Dover, centred on the Old Presbyterian Church of 1790, a two-story, three-bay, nearly square brick early-Federal meeting house with a belfry over an enclosed stair; its octagonal cupola was removed in the 1800s and later restored. The complex also has a brick chapel of 1880, a brick gas-plant office, and the Johnson Victrola Museum. The adjoining cemetery holds John M. Clayton and John Haslet. Wikipedia says Meeting House Square was set out in 1717.',
  'The brick meeting house with its belfry, and the graves beside it.',
  'A 1790 brick meeting house that is now the state museum.',
  'Run by the state of Delaware. No current hours page could be read; check with the Division of Historical and Cultural Affairs before going. Parking not checked.',
  [['National Register record: Delaware State Museum Buildings',NPS+'72000278'],W('Delaware State Museum Buildings')],
  hours='?',brick='yes'),

N('byrds-ame-church-clayton','Byrd\'s A.M.E. Church, Clayton','Clayton','de','worship','standing',39.29222,-75.62722,'site','view','drive','','1894',
  'A small Queen Anne style church on Smyrna Avenue at the eastern edge of Clayton, cornerstone-dated 1894, built by Black railroad workers and their families who had walked to Mt. Friendship church west of town. Wikipedia says it was named for the Rev. E. Byrd, who served it and Mt. Friendship.',
  'The small Queen Anne church beside open fields and the railroad. Interior not checked.',
  'A railroad families\' Methodist church of 1894.',
  'Service times were not found on a page of the congregation\'s own. Look from the street. Parking not checked.',
  [['National Register record: Byrd\'s AME Church',NPS+'82001023'],W('Byrd\'s AME Church')],
  brick='?',stone='1894',stonew='Wikipedia: the original main block is cornerstone-dated 1894'),

N('st-josephs-industrial-school-clayton','St. Joseph\'s Industrial School, Clayton','Clayton','de','inst','standing',39.29361,-75.63694,'site','view','drive','','1896 to 1972',
  'A former Black Catholic boys\' school opened in 1896 by the St. Joseph Society of the Sacred Heart (the Josephites) during segregation, and closed in 1972; the Register district covers an Italianate chapel of 1896, an entry arch of 1896, a Colonial Revival administration building and rectory of 1951, St. Michael\'s Hall of 1960 and three marble statues. A prayer center used it in 1973, and a foundation bought it in 2002 for a charter school; Wikipedia says a military academy was using the three main buildings as of 2014.',
  'The Italianate chapel and the entry arch. Present use was not checked.',
  'A segregation-era Catholic trade school, now a school again.',
  'A school campus; present use not checked, so assume no public access. Look from the road. Parking not checked.',
  [['National Register record: St. Joseph\'s Industrial School',NPS+'02001491'],W('St. Joseph\'s Industrial School')],
  brick='?',arch='Gaudreau and Gaudreau',archw='National Register record lists the architects as Gaudreau and Gaudreau'),

N('wheel-of-fortune-leipsic','Wheel of Fortune, near Leipsic','Leipsic','de','landmark','standing',39.21472,-75.51278,'area','view','drive','','18th century',
  'A two-story, five-bay, one-room-deep whitewashed brick Georgian house of the 1700s with a two-story rear wing that held the kitchen and servants\' rooms, a meat house and a milk house. The name is older than the house: the land along Muddy Branch was called Wheel of Fortune at least three years before John Chance bought it in 1738 (Wikipedia). Congressman John A. Nicholson owned it before 1888, and U.S. Senator James H. Hughes bought it in 1910. The Historic American Buildings Survey recorded it.',
  'The whitewashed brick front with its one-bay portico. Interior not checked.',
  'A whitewashed Georgian farmhouse with a gambler\'s name.',
  'Treated as private; look only from the public road. Parking not checked.',
  [['National Register record: Wheel of Fortune',NPS+'73000498'],W('Wheel of Fortune (house)')],
  brick='no',bcol='painted'),

N('fennimore-store-leipsic','Fennimore Store, Leipsic','Leipsic','de','landmark','standing',39.24083,-75.51417,'site','view','drive','','1840-1860',
  'A two-story, hip-roofed weatherboarded frame store of 1840-1860 with a full-width porch on two sides, in the plain commercial style of the mid-1800s. Wikipedia says it has housed a general store, a grocery and gas station, a muskrat skinner\'s store and an antique shop in different years.',
  'The wraparound porch on the old port town\'s street. Interior not checked.',
  'A port-town store that skinned muskrats.',
  'Present use and hours were not found. Look from the street. Parking not checked.',
  [['National Register record: Fennimore Store',NPS+'82002314'],W('Fennimore Store')],
  brick='no'),

N('ruth-mansion-house-leipsic','William Ruth Mansion House, Leipsic','Leipsic','de','landmark','standing',39.24028,-75.51417,'site','view','drive','','after 1807',
  'Built soon after 1807 for William Ruth, a merchant who shipped local produce to Philadelphia from the port of Leipsic (then called Fast Landing, renamed in 1814) and a trustee of the first free school in Delaware. The builder took the main stair\'s step-end brackets from Owen Biddle\'s 1805 pattern book, The Young Carpenter\'s Assistant. The north section was added about 1841, and the house has nine fireplaces, six in the original brick L-shaped block, with the kitchen crane still in place (Wikipedia).',
  'The old brick block and its later additions. Interior as described by Wikipedia; not checked.',
  'A merchant\'s house with a stair copied from a pattern book.',
  'Treated as private. Look from the street. Parking not checked.',
  [['National Register record: Ruth Mansion House',NPS+'73000496'],W('Ruth Mansion House')],
  brick='?'),
]

PIN_NOTES={
 'portsville-lighthouse-site':'From the Register record and Wikipedia; the pin marks the site of the vanished folly.',
 'blackwater-presbyterian-church-site':'From the Register record and Wikipedia; the pin marks the site of the vanished church.',
 'teddys-tavern-ellendale':'From the Register record and Wikipedia; checked on the aerial.',
 'indian-mission-school-millsboro':'From the Register record and Wikipedia; checked on the aerial.',
 'egglinton-hall-milford':'From the Register record and Wikipedia; checked on the aerial.',
 'hopkins-covered-bridge-farm-lewes':'From the Register record and Wikipedia; checked on the aerial.',
 'messick-house-georgetown':'From the Register record and Wikipedia; checked on the aerial.',
 'gardiner-wright-mansion-georgetown':'From the Register record and Wikipedia; checked on the aerial.',
 'golden-mine-milford':'From the Register record and Wikipedia; checked on the aerial.',
 'mifflin-marim-complex-dover':'From the Register record and Wikipedia; checked on the aerial.',
 'delaware-state-museum-dover':'From the Register record and Wikipedia; checked on the aerial.',
 'byrds-ame-church-clayton':'From the Register record and Wikipedia; checked on the aerial.',
 'st-josephs-industrial-school-clayton':'From the Register record and Wikipedia; checked on the aerial.',
 'wheel-of-fortune-leipsic':'From the Register record and Wikipedia; checked on the aerial.',
 'fennimore-store-leipsic':'From the Register record and Wikipedia; checked on the aerial.',
 'ruth-mansion-house-leipsic':'From the Register record and Wikipedia; checked on the aerial.',
}
