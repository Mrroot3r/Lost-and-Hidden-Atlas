# Six Connecticut town centres taken from National Register historic districts, each as one place.
# Facts come from the linked sources. Pins were set on the Connecticut leaf-off aerial (spring 2023).
from data_b import N
from data_ma import W

BATCH={'key':'towns_onyd','label':'Connecticut town centres','added':'2026-12-21 08:30'}

def NPS(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def LP(p): return ['National Register nomination text (Living Places)','https://www.livingplaces.com/CT/'+p+'_Historic_District.html']

PLACES=[
N('new-milford-green-ct','New Milford Green and downtown','New Milford','ct','town','standing',41.57733,-73.41067,'area','public','walk','','1770s–1935',
  'New Milford grew round a long green above the Housatonic River, and boomed after the Housatonic Railroad opened in 1840. From about 1880 to 1920 the valley grew high-grade tobacco for cigar wrappers, and sorting and packing it gave work to a large share of the town. A fire in 1902 destroyed the block between Railroad, Bank and Main Streets, which was rebuilt in masonry.',
  'A grass green about a quarter mile long with a bandstand. Look for the Congregational Church of 1833 on the green, with its Doric portico; the brick Town Hall of 1875 at Church and Main Streets; the stone Episcopal church of 1882; the Romanesque library of 1897 by the Bridgeport architect Joseph Northrup; and the Water Witch Hose Firehouse of 1889 on Church Street. Bank Street and Railroad Street have rows of brick and stone commercial blocks from around 1900. The building dates are from the 1985 nomination.',
  'One of the longest greens in Connecticut, with a tobacco town around it.',
  'Public streets, sidewalks and the green. Houses and businesses are private: look from the street. Church and library opening times were not checked. Parking was not checked: look for signed public parking.',
  links=[LP('Litchfield_County/New_Milford_Town/New_Milford_Center'),NPS('86001255'),W('New Milford Center Historic District')],
  conf='', brick='some', bcol='red'),

N('thompson-hill-common-ct','Thompson Hill common','Thompson','cte','town','standing',41.95858,-71.86277,'area','public','walk','','1750–1935',
  'Thompson Hill was the centre of its town, with a meetinghouse from 1735, and prospered where two turnpikes crossed after 1797. The railroad of the 1850s passed it by, and the 1987 nomination says that every business on the hill closed except a cabinet and coffin shop. The mill villages in the valleys took over, and early in the 1900s wealthy families built summer estates here.',
  'White clapboard houses and public buildings round the common where Routes 193 and 200 meet. The Vernon Stiles Inn (about 1814, with a brick addition of about 1820) stands at the crossing of the old turnpikes; Lafayette is named among its guests in 1825. Also look for the Old Town Hall of 1842 with its four-column portico and tower, the Congregational Church of 1856, the small fieldstone public library of 1902, and the Gothic Revival William H. Mason House of about 1845.',
  'The hilltop the railroad missed.',
  'Public roads and the common. The houses are private, and the two large old estates on the edge belong to the Marianapolis School and the Marian Fathers: look from the road. Hours at the inn, the Old Town Hall and the library were not checked. Parking was not checked.',
  links=[LP('Windham_County/Thompson_Town/Thompson_Hill'),NPS('87002186'),W('Thompson Hill Historic District'),['Thompson Historical Society','https://thompsonhistorical.org/?p=8488']],
  conf='', brick='?'),

N('south-coventry-village-ct','South Coventry village','Coventry','cte','town','standing',41.76778,-72.29941,'area','public','walk','','1716–1940',
  'South Coventry began around 1707 near Lake Wangumbaug. Mill Brook falls 250 feet in two miles from the lake to the Willimantic River, and a string of mills made cloth, silk, paper boxes and rifle cartridges there. Many wooden mills burned from the late 1800s on, and the Depression and the hurricane of 1938 closed most of the rest.',
  'A village strung along Main Street (Route 31), with stone millponds, dams and mill ruins along the brook. Look for the First Congregational Church of 1849, with six Ionic columns; the Methodist church of 1867, which lost the top of one tower in 1938; the brick Booth and Dimock Memorial Library of 1912; the old town office of 1876; and the Bidwell hotel building of 1822. The Wellwood store is dated to about 1784 in the nomination and to 1787 by Wikipedia. The green and the Nathan Hale monument of 1846 are south along Lake Street.',
  'A mill village along a falling brook, with a monument to Nathan Hale.',
  'Public streets and sidewalks. Houses and mill buildings are private: look from the road, and do not go into mill ruins on private ground. Shop, tavern, library and church hours were not checked. Parking was not checked: look for signed public parking.',
  links=[LP('Tolland_County/Coventry_Town/South_Coventry'),NPS('91000482'),W('South Coventry Historic District')],
  conf='mixed', brick='?'),

N('canterbury-center-ct','Canterbury Center','Canterbury','cte','town','standing',41.69835,-71.97120,'area','public','walk','','1705–1940s',
  'Canterbury bought land for a green and meetinghouse in 1705, and turnpikes later made the crossroads busier. The railroad went through neighbouring towns instead, and by the end of the 1800s only one general store was left here. Finnish farming families arrived in the early 1900s.',
  'A small village of old houses and barns where Routes 14 and 169 meet, with fine early 1800s houses on three of the four corners. The Prudence Crandall House has its own entry on the Atlas. Also look for the former Center District School of about 1860, with its belfry (the public library when the district was listed in 1998); Frank Hoxsie\'s store of 1898 at 3 North Canterbury Road; the Grange hall of 1915; Finnish Hall of 1924; and Cleveland Cemetery, begun about 1720, up North Canterbury Road. The church on the green was built in 1965 after a fire and is not old.',
  "The crossroads where Prudence Crandall's school stood.",
  'Public roads and the green. Houses are private: look from the road. Routes 14 and 169 are through highways, so take care crossing. Hours of the library and halls were not checked.',
  links=[LP('Windham_County/Canterbury_Town/Canterbury_Center'),NPS('97001446'),W('Canterbury Center Historic District')],
  conf='', th=[41.69900,-71.96847], thn='Connecticut park and ride lot on Lovell Lane', brick='?'),

N('columbia-green-ct','Columbia Green','Columbia','cte','town','standing',41.70195,-72.30215,'area','public','walk','','1735–1941',
  'This crossroads has been the centre of Columbia since its first meetinghouse of 1724, when the parish was still part of Lebanon and known as Lebanon Crank. The minister Eleazar Wheelock opened a school here in 1754 for Native American and English pupils; it moved to New Hampshire in 1769 and became Dartmouth College. Widening Route 66 in 1935 left the green cut by two highways.',
  'Old houses and public buildings round the meeting of Routes 66 and 87. Look for the Wheelock House of about 1735; the Congregational Church of 1832; the chapel of 1870; the former Saxton B. Little Library of 1902; Yeomans Hall, rebuilt in 1941 after a fire; and the old burying ground, with stones carved by Benjamin and Zerubbabel Collins. The nomination says the old schoolhouse near the green served Wheelock\'s school and later the district; a local history site says a 1755 school building Wheelock used survives in Lebanon.',
  'The small crossroads where the school that became Dartmouth began.',
  'Public roads, the green and the burying ground; handle no stones. Houses are private: look from the road. The roads through the green are busy state highways. Building hours and parking were not checked.',
  links=[LP('Tolland_County/Columbia_Town/Columbia_Green'),NPS('90001759'),W('Columbia Green Historic District'),['Historic Buildings of Connecticut: Columbia','https://historicbuildingsct.com/category/towns/columbia/']],
  conf='mixed', brick='?'),

N('guilford-green-ct','Guilford Green and town centre','Guilford','ctsw','town','standing',41.28231,-72.68160,'area','public','walk','','1639–1912',
  'English Puritans led by Henry Whitfield settled Guilford in 1639 and laid out a large green. The town lived mainly by farming and fishing, with a spell of shipbuilding, and later canned tomatoes, quarried pink granite and ran foundries. The green was once a grazing ground and graveyard; the gravestones were cleared in the 1820s.',
  'Houses from the late 1600s to the early 1900s fill the streets round the green. Look for the First Congregational Church of 1829 to 1830 at the head of the green, built by Ira Atwater; Christ Episcopal Church of 1838; the Town Hall of 1893 to 1894 with its stone tower; the Music Hall of 1849 on Whitfield Street, moved there by oxen in 1866; and the Hyland House, a saltbox of about 1713 on Boston Street. The Henry Whitfield House has its own entry on the Atlas.',
  'A green laid out by the first settlers, with three centuries of houses round it.',
  'Public streets, sidewalks and the green. Most houses are private: look from the street. The Hyland House is a museum that its own page says is open at weekends from late spring to autumn; check its dates and admission before going. Parking was not checked: look for signed public parking.',
  links=[['Guilford Preservation Alliance walking guide (S. B. McCulloch)','https://guilfordpreservation.org/wp-content/uploads/2012/02/a_walking_guide_rev.pdf'],NPS('76001988'),W('Guilford Historic Town Center'),['Hyland House Museum','https://hylandhouse.org']],
  conf='', brick='some', bcol='red'),
]

PIN_NOTES={
 'new-milford-green-ct':'Pin is on the green, set by eye on the aerial.',
 'thompson-hill-common-ct':'Pin is the crossing at the common, set by eye on the aerial.',
 'south-coventry-village-ct':'Pin is on Main Street among the church and library, set by eye on the aerial after an address lookup.',
 'canterbury-center-ct':'Pin is the crossing of Routes 14 and 169, set by eye on the aerial.',
 'columbia-green-ct':'Pin is the crossing of Routes 66 and 87, set by eye on the aerial.',
 'guilford-green-ct':'Pin is on the green, set by eye on the aerial.',
}
