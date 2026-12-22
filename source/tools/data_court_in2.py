# Indiana county courthouses the Atlas did not have, second part: the ones at the end of the county list and the ones that came from the
# National Register and Wikipedia lists. Read from the National Register forms, the Wikipedia articles and Courthouses.co.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def CO(s): return ['Courthouses.co', 'https://courthouses.co/us-states/h-l/indiana/' + s + '/']
def ACC(a): return 'A working county courthouse at ' + a + '; the grounds are public. Visiting hours were not checked.'

BATCH={'key':'court_in2','label':'County courthouses, Indiana (part 2)','added':'2026-12-22 20:23'}

PLACES=[
N('tipton-county-courthouse-tipton','Tipton County Courthouse','Tipton','in','gov','standing',40.28162,-86.04078,'exact','view','drive','','1893–1894',
  'Adolph Scherrer had finished the Indiana statehouse in 1888, taking over when its first architect died, and a few years later he drew this for a small farm county. Pearce and Morgan of Indianapolis built it in 1893 and 1894 at a cost of $170,988. Sources call it the county\'s third courthouse or its fourth, and give the tower anywhere from 170 to 206 feet.',
  look='A big Romanesque pile of pale rough stone with slate roofs, iron cresting and a tall square clock tower at the northwest corner. The clock faces are ten feet across and made of wood. The National Register form says the stone is Berea limestone from Ohio; another source says sandstone. Inside are patterned tile floors, marble wainscot and white oak.',
  hook='By the man who finished the Indiana statehouse.',
  accn=ACC('the Public Square'),
  links=[W('Tipton County Courthouse (Tipton, Indiana)'), NF('4107c0ac-8a1c-4f4f-aadf-d31f8fa42841'), NR('84001665')],
  conf='mixed', brick='no', bcol='none', arch='Adolph Scherrer', builder='Pearce and Morgan', archw='National Register form'),

N('union-county-courthouse-liberty','Union County Courthouse','Liberty','in','gov','standing',39.63507,-84.93038,'exact','view','drive','','1890–1891',
  'A very large courthouse for a very small county, and plenty of landowners said so at the time. They argued that the 1850s building could be fixed up. The commissioners tore it down in the summer of 1890 all the same, and by July 1891 had this one, designed by G. W. Bunting and Son of Indianapolis, for about $140,000. That was ten times what the old one had cost.',
  look='Rough stone walls that flare out at the ground, a wide arched entrance and a four-story clock tower in the middle of the north front with a pointed slate roof. Bands of carved leaves run round the building and frame the clocks, and slim stone turrets hang beside the gables. Look at the windows, which have small panes round a large one. An iron staircase runs from basement to attic.',
  hook='It cost ten times as much as the courthouse it replaced.',
  accn=ACC('Courthouse Square'),
  links=[W('Union County Courthouse (Indiana)'), NF('0aa7c85e-3625-4885-8b98-73bf8cf57940'), NR('87000103')],
  brick='no', bcol='none', arch='G. W. Bunting and Son', builder='William McKay', archw='National Register form'),

N('vermillion-county-courthouse-newport','Vermillion County Courthouse','Newport','in','gov','standing',39.88480,-87.40918,'exact','view','drive','','1923–1925',
  'Newport lost three courthouses to fire. The last went at half past one in the morning of May 27, 1923, after a lightning strike, only a few years after the bigger town of Clinton had finally given up trying to take the county seat away. John B. Bayard and the engineer Halbert L. Fillinger designed this one. It was dedicated on June 11, 1925, at a final cost of $357,838, and nearly the same building went up again for Sullivan County.',
  look='A three-story block of buff Indiana limestone with two-story Corinthian columns on all four sides, so alike that it is hard to pick out the front. Clocks sit at the roofline. Under the little balconies over the doors, the brackets are carved like triglyphs, the grooved blocks of a Greek temple. An art-glass skylight lights the middle.',
  hook='Lightning took the courthouse before it, the third to burn.',
  accn=ACC('255 South Main Street'),
  links=[W('Vermillion County Courthouse'), NF('4df3f899-ba05-4507-8944-ee90c24b3438'), NR('07001283')],
  brick='no', bcol='none', arch='John B. Bayard; Halbert L. Fillinger', builder='Jasper N. Good and Company', archw='National Register form',
  trig='yes', legow='National Register form, of the brackets under the balconies over the doors: "detailed as a scrolled-top triglyph"'),

N('warren-county-courthouse-williamsport','Warren County Courthouse','Williamsport','in','gov','standing',40.28788,-87.29384,'exact','view','drive','','1907–1908',
  'The courthouse with a 155-foot tower that stood here burned early on a Sunday morning, January 20, 1907, though most of the records were carried out. Joseph W. Royer of Urbana, Illinois, designed the new one. Its cornerstone was laid on October 12 of the same year and it was dedicated on November 26, 1908.',
  look='Speckled buff brick on a ground floor of deeply grooved limestone, with a roof edge of bright red-orange tile and no tower. Two old brass cannons bought from the federal government stand outside. The halls are fifteen feet wide, with pink marble along the walls and small white tiles laid like a carpet.',
  hook='Two brass cannons guard the door.',
  accn=ACC('125 North Monroe Street'),
  links=[W('Warren County Courthouse (Indiana)'), NF('6d213f20-4fdb-49cd-968d-aea424e9db9d'), NR('08000195')],
  brick='no', bcol='buff', arch='Joseph W. Royer', builder='Jahr and Cope', archw='National Register form'),

N('washington-county-courthouse-salem-in','Washington County Courthouse','Salem','in','gov','standing',38.60573,-86.10075,'exact','view','drive','','1886–1888',
  'The stone came from a quarry a mile southwest of town and was cut right on the square. McDonald Brothers of Louisville designed it in the style of the Boston architect H. H. Richardson, and it was begun while he was still alive, which makes it one of the first of its kind among Indiana\'s courthouses. Lightning struck the tower in 1934 and damaged the bell, which had to be recast. The clock went on working.',
  look='Rough limestone from the ground to the top, with battlements at the corners, stone balls on the gables and a porch of five round arches on stubby columns. The clock tower changes shape as it rises, from square to eight-sided to round, and ends in a steep cone. The clock is driven by weights of crushed stone, 350 pounds of it.',
  hook='The tower goes from square to eight-sided to round.',
  accn=ACC('the Public Square'),
  links=[W('Washington County Courthouse (Indiana)'), NF('ae3b85e3-5aea-4909-93e4-10abaf426c4a'), NR('80000047')],
  brick='no', bcol='none', arch='McDonald Brothers', archw='National Register form'),

N('wayne-county-courthouse-richmond','Wayne County Courthouse','Richmond','in','gov','standing',39.82836,-84.89712,'exact','view','drive','','1890–1893',
  'One of the largest courthouses in Indiana, 214 feet long, and one that cost more than $400,000. James W. McLaughlin of Cincinnati designed it, and William S. Kaufman of New Castle supervised the work and went on to remodel the courthouse at Connersville. Historians have pointed out how much it owes to H. H. Richardson\'s courthouse in Pittsburgh.',
  look='A mountain of rough Indiana limestone with granite at its feet, steep roofs, great round arches and an eight-sided tower at the northeast corner. Inside, a marble staircase climbs an open well ringed by polished red granite columns. Glazed tile fireplaces, art glass and much of the first furniture were still there when it was listed in 1978. The painted walls were not.',
  hook='Polished red granite columns ring the stairwell.',
  accn=ACC('the center of downtown Richmond'),
  links=[W('Wayne County Courthouse (Indiana)'), NF('e0105f80-1be2-4bb5-a5cb-4651cbff96cc'), NR('78000042')],
  brick='no', bcol='none', arch='James W. McLaughlin', archw='National Register form and Wikipedia'),

N('wells-county-courthouse-bluffton','Wells County Courthouse','Bluffton','in','gov','standing',40.73947,-85.17184,'exact','view','drive','','1889–1891',
  'It stands on the bluff that gave Bluffton its name, tucked into the back corner of its lot so that the front has room for a plaza. George W. Bunting was the architect and Christian Boeseker the builder. Before the old courthouse came down its walnut woodwork was made into canes and given to people who had lived in the county fifty years or more. Masons laid the new cornerstone on August 29, 1889, and the county took over the finished building in January 1891. The courtroom ceiling was lowered in the 1920s, and the painted one is still up there in the dark above it, grey and buff with laurel leaves and rosettes.',
  look='Buff sandstone from Michigan over a footing of white limestone, with a tall clock tower at the northeast corner and a round turret hanging off the side of it. The two sides that face the street are richly carved and the other two are nearly plain. Inside are golden oak, patterned tile and a stained glass figure of Justice behind the judge.',
  hook='A painted ceiling is hidden above the courtroom.',
  accn=ACC('100 West Market Street'),
  links=[W('Wells County Courthouse (Indiana)'), NF('9cec80e4-78bc-4667-929c-a45fd19a73fc'), NR('79000028')],
  brick='no', bcol='none', arch='George W. Bunting', builder='Christian Boeseker', archw='National Register form'),

N('whitley-county-courthouse-columbia-city','Whitley County Courthouse','Columbia City','in','gov','standing',41.15643,-85.48915,'exact','view','drive','','1888–1890',
  'The county got by with a wooden courthouse of 1841, built for $411.50, long after it had stopped working. It was too small to hold a safe that burglars could not blow open, as some had done in 1865, and bad chimneys shut down the court in 1881. Politicians were afraid to mention taxes, so thirty of the richest men in the county pushed for a new building themselves. Brentwood S. Tolan\'s design cost $164,000. A local lawyer, Thomas R. Marshall, spoke when the cornerstone was laid, and was later Vice President of the United States.',
  look='Smooth Indiana limestone in the French manner, with bell-topped round turrets on two sides, steep slate roofs on the others and a tall dome with four clocks and a torch on the tip. Look for the carved head of a woman between a goose and a wolf over a door. Inside, some of the floors between the stairs are glass blocks, set there to let daylight down from the dome.',
  hook='Glass floors carry daylight down through the building.',
  accn=ACC('Van Buren and Main Streets'),
  links=[W('Whitley County Courthouse (Indiana)'), NF('8fd3c142-2bb1-467f-a94a-93d3f5227b8e'), NR('79000029')],
  brick='no', bcol='none', arch='Brentwood S. Tolan', archw='National Register form'),

N('jackson-county-courthouse-brownstown','Jackson County Courthouse','Brownstown','in','gov','standing',38.87841,-86.04136,'exact','view','drive','','1870, 1911',
  'In 1869 the bigger town of Seymour came within 32 signatures of taking the county seat, and Brownstown\'s answer was to build a new courthouse at once. That building of 1870 is still here in disguise. In 1911 Elmer E. Dunlap took off its mansard roof, added wings and wrapped it all in classical brick and stone. Lightning set the tower alight at the end of the 1950s, and the newer brick at the top is a slightly different shade.',
  look='Brick on a rough limestone base with a square clock tower on the west side. Inside is an open hall under an arched skylight of yellow, green and brown glass, with murals of county history painted in the 1930s by Carl Reinbold at its ends. The iron fence of 1872 still goes all the way round the square. Inside it are the old town pump, the bell from the fire and a Sherman tank.',
  hook='An 1870 courthouse hidden inside one of 1911.',
  accn=ACC('111 South Main Street'),
  links=[W('Jackson County Courthouse (Indiana)'), NF('faf0cb53-a83f-40fa-a0cd-4104c21d3d42'), NR('11000911')],
  brick='?', arch='Elmer E. Dunlap; David Bolen', builder='Travis Carter and Company', archw='National Register form: Bolen and Carter for 1870, Dunlap for 1911'),

N('shelby-county-courthouse-shelbyville-in','Shelby County Courthouse','Shelbyville','in','gov','standing',39.52121,-85.77767,'exact','view','drive','','1936–1937',
  'Built in the Depression without the county going into debt. The Public Works Administration gave 45 percent of the $250,000 or so, and the county found most of its own share in back taxes. D. A. Bohlen and Son of Indianapolis designed it, and it opened on May 12, 1937. The courthouse before it had been taken down in 1936 after more than eighty years.',
  look='A crisp Art Deco block of limestone with five tall bays between fluted flat columns, carved panels of flowers and zigzags, and lamps to match beside the steps. The lobby is marble from floor to ceiling, with a herringbone floor and a marble stair that splits in two. A Civil War soldier of 1931 stands on the east lawn.',
  hook='An Art Deco courthouse paid for with back taxes and a federal grant.',
  accn=ACC('407 South Harrison Street'),
  links=[W('Shelby County Courthouse (Indiana)'), NF('03155a63-f7e7-44be-8605-3d70e802fedd'), NR('11000917')],
  brick='no', bcol='none', arch='D. A. Bohlen and Son', archw='National Register form',
  stone='1936', stonew='National Register form, which quotes the cornerstone at the north corner'),

N('laporte-county-courthouse-la-porte','LaPorte County Courthouse','La Porte','in','gov','standing',41.61129,-86.72214,'exact','view','drive','','1892–1894',
  'The third courthouse on this square is the red one, built of sandstone from Lake Superior. Brentwood S. Tolan of Fort Wayne designed it and Charles A. Moses of Chicago built it between 1892 and 1894, for $328,000. The first courthouse here had cost $3,975.',
  look='Deep red stone with peaked roofs all round and a big square clock tower rising from the middle, open at the top under a green pointed roof. Look for carved faces: there are said to be at least 45. Inside is a skylight of 270 pieces of glass, with stained glass and gilded friezes.',
  hook='At least 45 gargoyle faces, in Lake Superior red stone.',
  accn=ACC('813 Lincolnway'),
  links=[W('LaPorte County Courthouse'), CO('laporte-county')],
  brick='no', bcol='none', arch='Brentwood S. Tolan', builder='Charles A. Moses', archw='Wikipedia for the architect; Courthouses.co for the builder'),

N('kosciusko-county-courthouse-warsaw','Kosciusko County Courthouse','Warsaw','in','gov','standing',41.23864,-85.85731,'exact','view','drive','','1882–1884',
  'Warsaw was named for the capital of Poland because the county is named for the Polish general Thaddeus Kosciuszko. The county\'s first courthouse was put up in 1837 and burned the same year. This is the fourth, by Thomas J. Tolan and Brentwood S. Tolan of Fort Wayne, father and son, and Hiram Iddings built it for $197,800.',
  look='Three stories of limestone, thickly carved with scrolls and garlands, with a mansard roof, big dormers and an eight-sided silver dome with a clock. The front faces south. A Civil War cannon, a Second World War gun and a tank stand at the corners of the shady square. Across the street to the east is the castle-like stone jail of 1870.',
  hook='A silver dome, a tank and a jail like a castle.',
  accn=ACC('100 West Center Street'),
  links=[W('Warsaw Courthouse Square Historic District'), NF('8581f0be-d409-4f22-ab46-6d1359399951'), CO('kosciusko-county'), NR('82000046')],
  brick='no', bcol='none', arch='Thomas J. Tolan; Brentwood S. Tolan', builder='Hiram Iddings', archw='Courthouses.co'),

N('porter-county-courthouse-valparaiso','Porter County Courthouse','Valparaiso','in','gov','standing',41.46730,-87.06035,'exact','view','drive','','1883–1885',
  'It is missing its top. A 168-foot tower stood here until December 27, 1934, when the courthouse caught fire on a night below zero and the flames went up through the tower and scattered ashes over the city. Fire companies came from Gary and La Porte. Walter Scholer\'s rebuilding cost $172,000, more than the $125,909 the whole building had cost in the first place, and left the tower off.',
  look='A flat-topped block of pale limestone from Ellettsville, with six columns across the north and south fronts, an iron balcony behind them and a clock set in the recessed top story. J. C. Cochrane of Chicago designed the original in the 1880s. Interior not checked.',
  hook='A tower fire at below zero took its top off.',
  accn=ACC('16 East Lincolnway'),
  links=[W('Porter County Courthouse (Indiana)'), CO('porter-county')],
  brick='no', bcol='none', arch='J. C. Cochrane; Walter Scholer', builder='J. D. Wilson', archw='Courthouses.co'),
]

PIN_NOTES={
 'tipton-county-courthouse-tipton':'The listed point was about 1 km too far west, beside the railroad. The pin is now on the slate roofs of the courthouse, as seen on the satellite picture.',
 'union-county-courthouse-liberty':'Pin moved about 45 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'vermillion-county-courthouse-newport':'Pin moved about 22 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'warren-county-courthouse-williamsport':'Pin moved about 34 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'washington-county-courthouse-salem-in':'Pin moved about 20 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'wayne-county-courthouse-richmond':'Pin moved about 9 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'wells-county-courthouse-bluffton':'Pin moved about 9 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'whitley-county-courthouse-columbia-city':'Pin moved about 5 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'jackson-county-courthouse-brownstown':'Pin moved about 9 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'shelby-county-courthouse-shelbyville-in':'Pin moved about 15 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'laporte-county-courthouse-la-porte':'Pin moved about 12 m from the listed point onto the courthouse roof, as seen on the satellite picture.',
 'kosciusko-county-courthouse-warsaw':'Pin is on the courthouse roof, as seen on the satellite picture.',
 'porter-county-courthouse-valparaiso':'Pin is on the courthouse roof, as seen on the satellite picture.',
}
