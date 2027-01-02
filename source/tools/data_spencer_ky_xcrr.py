# January 2, 2027: Spencer County, Kentucky (Taylorsville and around). Found from the National Register listings the Atlas
# lacked and from the Taylorsville and Camp Branch district nominations; the Park Service's records and forms were read for
# all of them. The state's survey points were used only to find buildings. Pins were set on Kentucky's 3-inch leaf-off
# imagery, and Esri pictures of 2025 were used to see which buildings still stand. Interiors were not visited.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'spencer_ky_xcrr','label':'Kentucky: Spencer County','added':'2027-01-02 18:13'}
NPG='https://npgallery.nps.gov/AssetDetail/NRIS/'
def R(name,ref): return L('National Register record: '+name,NPG+ref)
TD=R('Taylorsville Historic District, whose nomination describes this building','92000296')
NOPARK=' Parking not checked.'
PLACES=[
N('beechland-taylorsville','Beechland (Jacob Yoder House)','Taylorsville','ky','mansion','standing',38.06088,-85.33982,'exact','view','drive','','1804',
  'Jacob Yoder, a Revolutionary War soldier and river trader, built this house in 1804. The nomination says he was the first to take a load of goods down the Ohio and Mississippi by flatboat from Pennsylvania to New Orleans, in 1782, and that he helped pay for John Fitch\'s early steamboat trials. It was also known as Vaucluse.',
  'A five-bay, three-story brick house with a one-story west wing, the front laid in Flemish bond, with an arched doorway under a spider-web fanlight. The porches are thought to be later additions. A roof still shows on a 2025 aerial. Interior not checked.',
  'A tall 1804 brick house built by a flatboat pioneer.',
  'A private house off Yoder Lane, north of Taylorsville, set back among fields: do not go up the drive without permission. It may not show well from the road.'+NOPARK,
  [R('Beechland','76000945')],
  stars=2,brick='yes',bcol='red',builder='Jacob Yoder',archw='National Register record and nomination: Jacob Yoder, builder'),

N('stone-house-plum-creek-whitfield','Stone House on Plum Creek','Whitfield','ky','house','standing',38.10190,-85.43626,'exact','view','drive','','c.1800',
  'A dry-stone farmhouse of about 1800 in a level valley beside Plum Creek. A physician and surgeon, Dr. F. B. Collins, lived here in the late 1800s. The survey for the nomination called it a very typical early Kentucky stone house.',
  'Two stories and three bays of roughly squared limestone, with a water table, keyless stone arches over the windows and small attic windows beside the chimneys, whose tops were rebuilt in brick. The nomination notes an unexplained row of wooden blocks set in the front wall. Interior not checked.',
  'An early limestone farmhouse by a creek.',
  'A private house at the meeting of KY 1060 and KY 1319: look from the road.'+NOPARK,
  [R('Stone House on Plum Creek','87000213')],
  stars=2,brick='no'),

N('van-dyke-house-rivals','Van Dyke House','Rivals','ky','house','standing',38.10263,-85.30148,'exact','view','drive','','c.1825–1850',
  'A stone house of the second quarter of the 1800s on the east side of Brashears Creek, north of Rivals. The state surveyor who saw it in 1984 called it an excellent, unaltered early stone house with its original woodwork.',
  'One and a half stories of grey limestone laid in regular courses, three bays, with a chimney at each end flanked by little square upstairs windows and a transom over the center door. The nomination also lists a rock fence in front, a stone root cellar and an old barn. Interior not checked.',
  'Coursed grey limestone, with its rock fence.',
  'A private house on Buck Henry Foster Lane: look from the road.'+NOPARK,
  [R('Van Dyke House','87000181')],
  stars=2,brick='no'),

N('riverview-school-high-grove','Riverview School','High Grove','ky','school','standing',37.99909,-85.48850,'exact','view','drive','','1917',
  'A one-room frame school built soon after the land was bought in 1917, on a bluff above the bends of the Salt River, across the road from Riverview Church. Later it served as an antique store, and in 1993 it was used as a second home.',
  'A weatherboarded one-room building with ornamental shingles in the front gable, four windows down each side and a stone foundation. The front porch roof is gone. A 2025 aerial shows it still roofed. Interior not checked.',
  'A one-room school on a river bluff.',
  'Private property on the northeast side of US 31E, about a mile north of High Grove: look from the roadside.'+NOPARK,
  [R('Riverview School','93001595')],
  stars=2,brick='no'),

N('lw-ross-house-taylorsville','L. W. Ross House','Taylorsville','ky','house','standing',38.03280,-85.33788,'exact','view','drive','','c.1896',
  'A Queen Anne house of about 1896, on a knoll at the east edge of town. L. W. Ross, a Taylorsville lawyer, was county attorney from 1914 to 1918 and died in 1941; the deed of 1896 required him to fence the land.',
  'A two-story frame house with an octagonal corner tower under a conical roof and finial, a wrap-around porch, patterned shingles and bargeboards in the gables and a stained-glass stair window. It has been sided in vinyl. A stone wall with old iron gates fronts the road. Interior not checked.',
  'A corner tower on a knoll above Highway 44.',
  'A private house on the north side of KY 44 just east of town: look from the road.'+NOPARK,
  [R('L.W. Ross House','92000299')],
  stars=3,brick='no'),

N('minor-chapel-ame-taylorsville','Minor Chapel A.M.E. Church','Taylorsville','ky','worship','standing',38.03293,-85.34283,'exact','view','walk','','c.1895',
  'The church of a Black congregation that split from Taylorsville\'s Methodist church and first met in a schoolhouse on Garrard Street. The building is not on an 1882 map and is believed to have been up by 1895; an 1895 penny was found in the wall during repairs. In 1991 about twelve elderly members still worshipped here.',
  'A small weatherboarded church with a square tower at the front corner and hexagon and saw-tooth shingles in the gable, on a low dry-laid limestone foundation. Services and interior not checked.',
  'A small corner-towered church of the Black community.',
  'On Jefferson Street, just north of Second Baptist Church: look from the street.'+NOPARK,
  [R('Minor Chapel A.M.E. Church','92000300')],
  stars=2,brick='no'),

N('all-saints-church-taylorsville','All Saints Church','Taylorsville','ky','worship','standing',38.03324,-85.34449,'exact','view','walk','','c.1830–1843',
  'Spencer County\'s first Catholic congregation formed about 1808 some five miles away, built a log church there in 1815, and moved to Taylorsville in 1830. This brick church was built between 1830 and 1843, and is one of the oldest buildings in town.',
  'A small Gothic Revival brick church on the hill north of the courthouse, with a square bell tower and steeple above the front. The nomination describes a barrel-vault-like ceiling inside, which was not checked. A larger newer church building stands beside it.',
  'A small early Gothic church on the only high ground in town.',
  'A church on Main Cross Street; Mass times not checked. Look from the drive.'+NOPARK,
  [R('All Saints Church','92000302')],
  stars=3,brick='yes',bcol='red'),

N('spencer-county-courthouse-taylorsville','Spencer County Courthouse','Taylorsville','ky','gov','standing',38.03133,-85.34494,'exact','view','walk','','1914',
  'The county\'s courthouse of 1914, built by the General Construction Company of Louisville. A courthouse of 1828 burned in 1865 and was replaced before 1870. A two-story addition of 1974 joined this one to the old People\'s Bank building next door.',
  'A two-story Classical Revival brick courthouse with a pedimented portico on tall Ionic columns, on a foundation scored to look like stone. The nomination says the courtroom keeps its balustrade and panelled partition; interior not checked.',
  'A columned courthouse on the corner of the square.',
  'A public building at Main Street and Main Cross Street; office hours not checked. Parking not checked.',
  [TD],
  stars=3,brick='yes',bcol='red',builder='General Construction Company of Louisville',archw='National Register district nomination: builder'),

N('taylorsville-main-street','Taylorsville Main Street','Taylorsville','ky','shop','standing',38.03073,-85.34555,'site','view','walk','','c.1895–1900',
  'Fires in 1898, 1899 and 1913 swept this end of town, so the store blocks date from after them. The Charles Hough & Co. building of about 1895 was the only one on the south side of Main Street to survive the 1898 fire. Around it are the W. P. Beard, Montgomery, Bank of Taylorsville and W. T. Froman buildings of 1899 and the Jablow building of about 1900.',
  'A run of one- and two-story brick store fronts between Washington and Main Cross streets, with pressed-metal cornices, metal window caps, round attic vents and fancy brickwork upstairs; several ground floors have been remodelled, among them the Peoples\' Bank front of about 1960. The one-story Bank of Taylorsville has arched doors and windows between brick piers.',
  'A block of turn-of-the-century store fronts rebuilt after fire.',
  'Public sidewalk on the south side of Main Street; the buildings are private businesses. Parking not checked.',
  [TD],
  stars=2,brick='yes'),

N('taylorsville-methodist-church','Taylorsville Methodist Church','Taylorsville','ky','worship','standing',38.03041,-85.34730,'exact','view','walk','','c.1842',
  'A brick church of about 1842, one of the oldest buildings in town. After flood damage, in 1913 and 1914 the floor, windows, walls and roof were raised and the inside was redone. A two-story block wing was added behind in 1953.',
  'A brick church with a projecting central bell tower, paired doors under a big half-round fanlight and a round window above it, and pointed front windows. Services and interior not checked.',
  'A church raised up after a flood.',
  'A church on the south side of Main Street; services not checked. Look from the street.'+NOPARK,
  [TD],
  stars=2,brick='yes'),

N('first-baptist-church-taylorsville','First Baptist Church','Taylorsville','ky','worship','standing',38.03059,-85.34654,'exact','view','walk','','1915',
  'Built in 1915 on the site of a sanctuary of the 1850s. The nomination calls it an excellent small-town example of early Collegiate Gothic. A brick education building was added behind in 1925.',
  'A brick church with a square corner tower with a crenellated top, a parapet gable, pointed windows and brick buttresses along the sides. Newer wings adjoin it. Services and interior not checked.',
  'A castle-like corner tower on Main Street.',
  'A church on the south side of Main Street; services not checked. Look from the street.'+NOPARK,
  [TD],
  stars=2,brick='yes'),

N('william-polk-house-taylorsville','William Polk House','Taylorsville','ky','house','standing',38.03039,-85.34786,'exact','view','walk','','c.1835',
  'A brick house of about 1835 that was also an early tavern. It grew a wing at the east end, probably by the 1850s, and later window changes made the openings smaller.',
  'A two-story brick house with a Flemish-bond front, end chimneys and a transom over the door. The nomination says the original wood trim has been removed inside; interior not checked.',
  'One of the town\'s oldest brick houses, once a tavern.',
  'A private building at the southwest corner of Main and Point streets: look from the sidewalk.'+NOPARK,
  [TD],
  stars=2,brick='yes'),

N('richard-basye-house-taylorsville','Richard Basye House','Taylorsville','ky','house','standing',38.02990,-85.34596,'exact','view','walk','','c.1818',
  'The oldest building in Taylorsville when the nomination was written: a two-story log dog-trot house of about 1818 that served as an early tavern.',
  'A five-bay gabled house; early weatherboards cover the logs and the open passage between them. The nomination lists a massive stone chimney at one end, a brick chimney at the other and a high limestone foundation. Interior not checked.',
  'A log dog-trot tavern hiding under weatherboards.',
  'A private house at Garrard and Washington streets: look from the street.'+NOPARK,
  [TD],
  stars=2,brick='no'),

N('camp-branch-school-taylorsville','Camp Branch School','Taylorsville','ky','school','standing',37.98469,-85.32318,'exact','view','drive','','1914',
  'The school of Camp Branch, a Black hamlet three miles south of Taylorsville with its own churches and blacksmiths. In 1914 a contract for a new schoolhouse went to E. M. Magruder for $407. It served about twenty pupils in the 1930s and 1940s, some arriving by horse buggy in winter, and had closed by the 1950s.',
  'A small two-bay weatherboarded school on a rough stone foundation, its gable end to the curve of the road, with a stove flue in the middle of the roof. A neighbor had recently restored it in 1993. The roof was still there on a 2025 aerial. Interior not checked.',
  'A restored one-room school of a Black community.',
  'Private property beside KY 55: look from the road.'+NOPARK,
  [R('Camp Branch Historic District, whose nomination describes the school','93001594')],
  stars=2,brick='no',builder='E. M. Magruder',archw='National Register district nomination: the school board awarded him the building contract in May 1914'),
]
PIN_NOTES={
 'beechland-taylorsville':'On the roof of the main house on Kentucky leaf-off imagery.',
 'stone-house-plum-creek-whitfield':'On the house roof seen beside the survey point on Kentucky leaf-off imagery.',
 'van-dyke-house-rivals':'On the house roof on Kentucky leaf-off imagery.',
 'riverview-school-high-grove':'On the school roof on Kentucky leaf-off imagery.',
 'lw-ross-house-taylorsville':'On the house roof on Kentucky leaf-off imagery.',
 'minor-chapel-ame-taylorsville':'On the church roof on Kentucky leaf-off imagery.',
 'all-saints-church-taylorsville':'On the old church roof on Kentucky leaf-off imagery.',
 'spencer-county-courthouse-taylorsville':'On the front block of the courthouse roof.',
 'taylorsville-main-street':'In the middle of the store row on the south side of Main Street.',
 'taylorsville-methodist-church':'On the church roof on Kentucky leaf-off imagery.',
 'first-baptist-church-taylorsville':'On the church roof next to the corner tower.',
 'william-polk-house-taylorsville':'On the house roof at the southwest corner of Main and Point.',
 'richard-basye-house-taylorsville':'On the gabled house at the corner of Garrard and Washington.',
 'camp-branch-school-taylorsville':'On the schoolhouse roof in the curve of KY 55.',
}
