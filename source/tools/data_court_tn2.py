# Tennessee county courthouses the Atlas did not have, Rutherford County to Maury County (the second part), with the state Supreme Court and the old Memphis Custom House.
# Read from the National Register forms and records, the Wikipedia articles, Courthouses.co and VanShaver.com.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def CO(s): return ['Courthouses.co', 'https://courthouses.co/us-states/o-u/tennessee/' + s + '/']
def ACC(a): return 'A working county courthouse at ' + a + '; the grounds are public. Visiting hours were not checked.'

BATCH={'key':'court_tn2','label':'County courthouses, Tennessee (part 2)','added':'2026-12-22 19:47'}

PLACES=[
N('rutherford-county-courthouse-murfreesboro','Rutherford County Courthouse','Murfreesboro','tn','gov','standing',35.84604,-86.39202,'exact','view','drive','','1859',
  'One of six Tennessee courthouses built before the Civil War and still in public use. The state legislature had met in the courthouse that stood here before it, which burned in 1822. On July 13, 1862, Nathan Bedford Forrest\'s cavalry stormed this one and freed prisoners the Union army had condemned to hang, and the marks of the bullets are still in the brick. In 1923 a performer billed as the Human Fly fell to his death while climbing it.',
  look='Red brick with four tall white columns on each main front and an eight-sided glazed cupola whose dome carries the clock. The cupola is a replacement: a storm took the first, in 1913 by the National Register form and in 1912 by another account. The low side wings are from 1960. Interior not checked.',
  hook='Civil War bullet marks are still in the brick.',
  accn='A county building in the middle of the square at 1 Public Square; the grounds are public. The courts moved to a new building in 2018. Visiting hours were not checked.',
  links=[W('Rutherford County Courthouse (Tennessee)'), NF('41279b06-37d1-4c63-b1c7-53ab6eb91598'), CO('rutherford-county'), NR('73001826')],
  conf='mixed', brick='yes', bcol='red', arch='James H. Yeaman', builder='James H. Yeaman', archw='Courthouses.co names him as architect and contractor; the National Register form says the architect is not known'),

N('sequatchie-county-courthouse-dunlap','Sequatchie County Courthouse','Dunlap','tn','gov','standing',35.37132,-85.38735,'exact','view','drive','','1911',
  'Sequatchie County was made in 1857 and rented rooms for its courts for more than fifty years before it built a courthouse of its own. W. K. Brown and Brothers designed and built it for $12,000, soon after doing the same for Bledsoe County, the next county up the valley.',
  look='Two stories of red brick under a hipped roof. Four white Tuscan columns stand in front of an arched door with a broad fanlight over it. Interior not checked.',
  hook='The county waited 54 years for a courthouse of its own.',
  accn=ACC('307 Cherry Street'),
  links=[W('Sequatchie County Courthouse'), NF('0dd783dd-895b-463f-ac84-e04932395723'), CO('sequatchie-county'), NR('80003853')],
  brick='yes', bcol='red', arch='W. K. Brown and Brothers', builder='W. K. Brown and Brothers', archw='Courthouses.co names the firm as architect and contractor'),

N('sevier-county-courthouse-sevierville','Sevier County Courthouse','Sevierville','tn','gov','standing',35.86767,-83.56600,'exact','view','drive','','1895–1896',
  'The bricks were made by Isaac Dockery, a noted African American brick mason of Sevierville, and the base is hand-shaped limestone from a quarry close by. The McDonald Brothers of Louisville drew it and C. W. Brown of Lenoir City built it for about $22,000. The big clock cost more than $1,300 of that and still runs.',
  look='Red brick over pale limestone, with gold domes and small minaret-like points on the corner towers. The clock tower climbs to 130 feet on a frame of heart-pine timbers ten inches thick. A statue of Dolly Parton by Jim Gray is on the lawn. The lobby floor is white marble.',
  hook='Gold domes, a 130-foot clock tower and Dolly Parton on the lawn.',
  accn=ACC('125 Court Avenue'),
  links=[W('Sevier County Courthouse (Tennessee)'), NF('b803c4f4-ebbb-4eb5-90cf-28c8651f112e'), CO('sevier-county'), NR('71000832')],
  brick='yes', bcol='red', arch='McDonald Brothers', builder='C. W. Brown', archw='National Register form'),

N('smith-county-courthouse-carthage-tn','Smith County Courthouse','Carthage','tn','gov','standing',36.25162,-85.95234,'exact','view','drive','','1877–1879',
  'Smith County\'s first court met in 1799 in Tilman Dixon\'s house at Dixon Springs. This courthouse is the town\'s one big piece of the Second Empire style, begun in 1877. The records do not agree on who drew it: the National Register gives Henry C. Jackson, and another account gives E. P. Turner with Jackson as the builder. The courts have since moved to a modern building at the edge of town.',
  look='Three stories of red-brown brick, the top one inside a steep mansard roof, with a square cupola on top that has a small mansard roof of its own. Interior not checked.',
  hook='A mansard roof with a smaller mansard on top of it.',
  accn='The old county courthouse at 211 Main Street North; the grounds are public. It was being repaired in 2012, and present visiting hours were not checked.',
  links=[W('Smith County Courthouse (Tennessee)'), NF('17d91c8f-0e74-4d37-8d11-8613c73f0473'), CO('smith-county'), NR('79002483')],
  conf='mixed', brick='yes', bcol='red', arch='Henry C. Jackson; E. P. Turner', builder='Henry C. Jackson', archw='The National Register record names Jackson as architect; Courthouses.co names Turner as architect and Jackson as contractor'),

N('tipton-county-courthouse-covington-tn','Tipton County Courthouse','Covington','tn','gov','standing',35.56418,-89.64630,'exact','view','drive','','1889–1890',
  'The third courthouse on the square, after a frame one of 1825 and a brick one of the early 1830s. The McDonald Brothers of Louisville designed it and W. F. Boon and Son built it. It once had a tall tower over the front; only the stump is left. The courts moved to newer justice buildings, and the county kept this one and renovated it in 1976 and 1977.',
  look='Two stories of red brick with gabled wings, a hipped roof and a small porch on four white columns. Above the porch is the cut-off base of the lost tower. Interior not checked.',
  hook='The square block over the porch is what is left of its tower.',
  accn='A county building at 111 West Washington Avenue; the grounds are public. Visiting hours were not checked.',
  links=[CO('tipton-county')],
  brick='yes', bcol='red', arch='McDonald Brothers', builder='W. F. Boon and Son', archw='Courthouses.co names both'),

N('williamson-county-courthouse-franklin-tn','Williamson County Courthouse','Franklin','tn','gov','standing',35.92460,-86.86883,'exact','view','drive','','1858–1859',
  'John W. Miller designed and built this for about $27,600, just before the war. Its four columns are iron, thirty feet tall, and were cast at a furnace in the western part of the county. In 1888 a mob took Amos Miller, a Black man of 23, out of the courtroom and hanged him from the balcony. A statue called March to Freedom now stands outside. The last scene of the film At Close Range (1986) was shot at the courthouse.',
  look='Two stories of red brick behind a deep white portico, with a clock in the gable above the columns. A walkway joins it to the judicial center of 2002 to 2004. Interior not checked.',
  hook='The four white columns are cast iron.',
  accn=ACC('305 Public Square'),
  links=[W('Williamson County Courthouse (Tennessee)'), CO('williamson-county')],
  brick='yes', bcol='red', arch='John W. Miller', builder='John W. Miller', archw='Courthouses.co names him as architect and contractor'),

N('tennessee-supreme-court-building-nashville','Tennessee Supreme Court Building','Nashville','tn','gov','standing',36.16497,-86.78475,'exact','view','drive','','1936–1937',
  'Built in just over a year beside the Capitol, partly with federal Depression money, for $616,261.60. Thomas Marr of Marr and Holman finished the drawings and died of a stroke soon after, in March 1936, before the work was put out to bid. The building was opened and dedicated on December 4, 1937.',
  look='A plain, pale box in the stripped classical style of the 1930s: a granite base, then walls of the Holston limestone sold as "Tennessee Marble", with tall bronze doors. The court\'s name is cut in the band at the top with grooved Doric blocks and their pegs around it. The forecourt is a checkerboard of brown Crab Orchard stone and gray granite.',
  hook='Tennessee marble that is really limestone.',
  accn='A working state court building at 401 7th Avenue North; seen from the street and its forecourt. Visiting hours were not checked.',
  links=[W('Tennessee Supreme Court Building (Nashville)'), NF('7b8acf90-745f-4347-b2be-038073ca5f6b'), NR('14000084')],
  brick='no', bcol='none', arch='Marr and Holman', builder='Rock City Construction Company', archw='National Register form',
  lego='yes', trig='yes', legow='National Register form: "On either side of this name area are triglyphs with guttae below"',
  stone='TENNESSEE SUPREME COURT', stonew='National Register form: carved in the frieze'),

N('memphis-custom-house-law-school','United States Custom House and Post Office (University of Memphis Law School)','Memphis','tn','gov','standing',35.14575,-90.05457,'exact','view','drive','','1876–1885, 1903, 1930',
  'Three buildings in one. James G. Hill\'s Italian villa with two tall towers took from 1876 to 1885 to open as custom house, post office and federal court. A wing was added in 1903, and in 1929 and 1930 the whole was wrapped in a grand limestone front that cost $1.5 million, at the wish of Senator K. D. McKellar. The palaces of the Place de la Concorde in Paris were the model. Since 2010 it has been the University of Memphis law school.',
  look='A long limestone front with paired Corinthian columns, with bronze door panels of Pony Express riders. The towers of the first building still rise behind it, and its old outer walls show in the basement. In front are the marker from which road distances to Memphis are measured and a small red granite garden for veterans. One courtroom was restored for practice trials.',
  hook='A Paris-style front wrapped round an Italian villa.',
  accn='A university law school at 1 North Front Street; seen from the street. Public access inside was not checked.',
  links=[W('University of Memphis, School of Law campus'), NF('3c172845-45fb-4af4-9545-5dbe24f4b7cf'), NR('80003873')],
  brick='no', bcol='none', arch='James G. Hill; James Knox Taylor; James A. Wetmore', archw='National Register form: Hill in 1876, Taylor for the 1903 wing, Wetmore for the 1929 to 1930 work'),

N('henry-county-courthouse-paris-tn','Henry County Courthouse','Paris','tn','gov','standing',36.30230,-88.32594,'exact','view','drive','','1896–1897',
  'Reuben H. Hunt of Chattanooga drew this and used nearly the same design for Elbert County, Georgia. The tower clock was built to run on two weights that were wooden boxes filled with horseshoes and scrap iron. Its bell is older than the building: it came from a girls\' school run by the Odd Fellows that burned in 1890, and the people of Paris are said to have given silver dollars to sweeten its tone.',
  look='Red brick and pale stone with a heavy round entrance arch, corner towers of different shapes and a clock tower 113 feet tall. The cornerstone at the northeast corner names the architect and the builder. Inside, old doors and banisters are left, but a lowered ceiling hides the courtroom gallery.',
  hook='The clock ran on boxes of old horseshoes.',
  accn=ACC('101 West Washington Street'),
  links=[W('Henry County Courthouse (Tennessee)'), CO('henry-county')],
  conf='mixed', brick='yes', bcol='red', arch='Reuben H. Hunt', builder='E. M. Wallen', archw='Wikipedia: both names are on the cornerstone'),

N('hawkins-county-courthouse-rogersville','Hawkins County Courthouse','Rogersville','tn','gov','standing',36.40657,-83.00627,'exact','view','drive','','1836–1837',
  'The second oldest courthouse still in use in Tennessee. John Dameron, who designed and built it, took a plan that Thomas Jefferson had made for Botetourt County, Virginia, and enlarged it. In 1862 the county gave its bell to the Confederacy. The south addition and a new cupola came in 1929, when the stairs also went back inside; they had been on the outside since 1870.',
  look='Red brick laid in Flemish bond behind a portico of plain white Tuscan columns, with three-part Palladian windows and carved wood trim. A white cupola sits on the roof. Interior not checked.',
  hook='An 1836 courthouse grown from a Jefferson plan.',
  accn=ACC('100 East Main Street'),
  links=[W('Hawkins County Courthouse'), CO('hawkins-county')],
  brick='yes', bcol='red', arch='John Dameron; Allen N. Dryden', builder='John Dameron', archw='Courthouses.co names Dameron for the building and Dryden for the 1929 addition'),

N('maury-county-courthouse-columbia-tn','Maury County Courthouse','Columbia','tn','gov','standing',35.61484,-87.03389,'exact','view','drive','','1904–1906',
  'J. E. R. Carpenter designed this for $120,000; he was a partner in Carpenter and Blair of New York. The building carries hard history. In 1927 a mob hanged Henry Choate from it, and in February 1946 it was a rallying point in the Columbia race riot. The courts moved to a new judicial center in 2023 and 2024.',
  look='Three stories of gray stone and concrete in the middle of the square, with columned porticoes on the east and west and a domed clock tower. Inside, a central hall rises to a stained-glass skylight.',
  hook='A gray stone courthouse with a stained-glass skylight.',
  accn='A county building in the middle of the square at 41 Public Square; the grounds are public. The courts have moved out, and visiting hours were not checked.',
  links=[W('Maury County Courthouse'), CO('maury-county')],
  brick='no', bcol='none', arch='J. E. R. Carpenter', builder='Hugger Brothers', archw='Courthouses.co names both'),
]

PIN_NOTES={
 'rutherford-county-courthouse-murfreesboro':"OpenStreetMap's point, moved 21 m onto the courthouse in the middle of the square, whose white cupola shows on the satellite picture.",
 'sequatchie-county-courthouse-dunlap':"OpenStreetMap's courthouse point and paths, moved onto the large dark hipped roof they lead to.",
 'sevier-county-courthouse-sevierville':"OpenStreetMap's building, moved 17 m onto the old courthouse, whose gold corner domes show on the satellite picture.",
 'smith-county-courthouse-carthage-tn':"OpenStreetMap's point, which matches the street address; the ring is on the building in the middle of the block.",
 'tipton-county-courthouse-covington-tn':"OpenStreetMap's point, moved 13 m onto the courthouse in the middle of the square; the point for the street address is far off.",
 'williamson-county-courthouse-franklin-tn':"OpenStreetMap's point, which matches the street address; it is on the courthouse beside the traffic circle.",
 'tennessee-supreme-court-building-nashville':"OpenStreetMap's building and the street address, moved 21 m to the middle of the flat gray roof.",
 'memphis-custom-house-law-school':"OpenStreetMap's point, moved 44 m to the middle of the long building with two courts.",
 'henry-county-courthouse-paris-tn':"OpenStreetMap's point; it is on the courthouse among the trees of the square.",
 'hawkins-county-courthouse-rogersville':"OpenStreetMap's point, moved onto the long dark roof with the cross front at the corner of Main Street.",
 'maury-county-courthouse-columbia-tn':"OpenStreetMap's point, moved 24 m onto the courthouse in the middle of the square.",
}
