# December 7, 2026: a "leads" session (PROMPTS.md job 3) from the queue. Four leads that stood up: a Lake Michigan light
# station kept as a museum, a Milwaukee normal school of 1885, a stone Methodist church in Asheville named in a video (the
# video is a tip, nothing here rests on it) and a bootlegger's flint-rock house near Hillsborough. Sources read: Wikipedia,
# the Port Washington Historical Society's page, the National Register record and form, OnMilwaukee (2017), North
# Carolina Architects & Builders (NCSU Libraries), the church's own newsletter, and the North Carolina Register form.
from data_b import N
from data_ma import W
BATCH={'key':'leads_efne','label':'Leads settled: a Lake Michigan light, a normal school, an Asheville church, a bootlegger\'s rock house','added':'2026-12-07 03:51'}

PLACES=[
N('port-washington-light-station','Port Washington Light Station (1860)','Port Washington','wi','light','standing',43.39105,-87.86773,'exact','open','walk','','1849; rebuilt 1859–1860',
  'A light was built on the north bluff above Port Washington harbour in 1849 and first lit on May 8 of that year, a tower and a separate keeper\'s house of Cream City brick. From 1859 it was rebuilt as one two-storey brick house with a tower on its roof, a design also used at Pilot Island and other lights round the lake. The breakwater light took over, and the old light was put out in 1903; in the 1930s the house was remodelled for the breakwater keepers and its tower taken off. The Coast Guard left in 1993, the Port Washington Historical Society took it over (owning it from 1997), and a new tower and lantern given by the Grand Duchy of Luxembourg, as a memorial to Americans who fought there in the Second World War, were set on it in 2002.',
  'A two-storey house of cream-coloured brick on a stone basement, with a stone reading 1860 in the front gable and the white lantern tower on its roof (photograph on Wikimedia Commons, 2009), restored as a museum of a keeper\'s life on the first floor. The historical society says the climb to the lantern room, which holds a replica fourth-order Fresnel lens, is the highlight of the tour; children must be at least 40 inches tall to climb.',
  '',
  'Owned and run by the Port Washington Historical Society, 311 Johnson Street. Admission $5 for adults and $2 for children 6 to 17 (society\'s page, read December 2026); group tours by reservation, 262-268-9150. An accessible door on the west side leads to the first-floor museum.',
  [['Port Washington Historical Society: 1860 Light Station','https://www.pwhistory.org/1860-light-station'],W('Port Washington Light')],
  hours='Closed for the season; reopens June 30 to September 19, 2027 (days and times not given)',brick='no',bcol='buff',
  stone='1860',stonew='Wikimedia Commons photograph Light-Station PortWashington Jul09.jpg (July 2009): a stone in the front gable reads 1860'),

N('milwaukee-normal-school-girls-tech','Milwaukee Normal School (Girls\' Trade and Technical High School)','Milwaukee','wi','civic','standing',43.04084,-87.93613,'site','view','walk','','1885–1932',
  'The State Normal School at Milwaukee, a college for training teachers, opened here on Wells Street in 1885 in a Queen Anne building by Edward Townsend Mix, enlarged in 1894. When the normal school moved away in 1909 (it grew into the University of Wisconsin–Milwaukee), the Milwaukee Public Schools bought the building for the Girls\' Trade and Technical High School, a school pressed for by Lizzie Black Kander that taught girls trades such as dressmaking and millinery. Tudor Gothic wings were added in 1918 and 1932; the Register form names Van Ryn & DeGelleke for the first and G. E. Wiley for the second. It was Wells Street Junior High from 1955 to 1979, and the Milwaukee Rescue Mission has used it since the late 1980s.',
  'Four joined buildings filling about two-thirds of a block at 18th and Wells Streets: the 1885 school with its 1894 addition, steep slate gables, brick quoins and a cut limestone foundation, its walls (red brick trimmed with yellow brick and limestone when built) painted cream; and the 1918 and 1932 wings of brown tapestry brick with stone-trimmed piers, carved stone hoods and figures of the trades over the 19th Street door (Register form, 1986). OnMilwaukee (2017) says the masonry is still painted cream. Interior not checked.',
  '',
  'Used by the Milwaukee Rescue Mission as a shelter and service centre (OnMilwaukee, 2017); not a place to visit. Seen from West Wells Street and North 19th Street.',
  [['National Register record: Milwaukee Normal School--Milwaukee Girls\' Trade and Technical High School','https://npgallery.nps.gov/AssetDetail/NRIS/86000123'],
   ['National Register form (1986)','https://npgallery.nps.gov/GetAsset/5f175455-7e1b-48bb-b165-6980aa948a1b'],
   W("Milwaukee Girls' Trade and Technical High School"),
   ['OnMilwaukee (2017): Urban Spelunking, Milwaukee Rescue Mission and former Girls\' Tech High','https://onmilwaukee.com/articles/spelunking-girls-tech-wells-street']],
  brick='no',bcol='painted',arch='Edward Townsend Mix; Van Ryn & DeGelleke; G. E. Wiley',
  archw='National Register form (1986): Edward Townsend Mix for the 1885 portion (Milwaukee Sentinel, 1882 and 1885), Van Ryn & DeGelleke for the 1918 portion, G. E. Wiley for the 1932 portion'),

N('central-methodist-church-asheville','Central United Methodist Church','Asheville','nc','worship','standing',35.59381,-82.55370,'exact','open','walk','','1902–1905; 1924',
  'Asheville\'s Methodist congregation, founded in 1837 (GPSmyCity), began raising money for a new church in 1899 and had Reuben H. Hunt draw it. The cornerstone was laid on August 25, 1902, on the site of the first church; the Sunday school was in use by 1904, and the first service in the auditorium was held on November 5, 1905. J. M. Westall of Asheville built it, with Samuel I. Bean as stonecutter and John T. Corbin as stonemason (North Carolina Architects & Builders). Hunt planned a large Sunday school addition and renovation in 1924.',
  'A church of grey rough-faced stone at 27 Church Street in downtown Asheville, with a tall square bell tower under a slate spire and pinnacles, and a large arched window in the gable beside it (photograph on Wikimedia Commons); the 1924 Sunday school addition stands behind. Interior not checked.',
  '',
  'An active United Methodist church. Sunday worship at 10 a.m., as the church\'s own newsletter for January and February 2026 gives it.',
  [['North Carolina Architects & Builders: Central Methodist Episcopal Church','https://ncarchitects.lib.ncsu.edu/buildings/B001591'],
   ['Stories from Central, January–February 2026 (church newsletter)','https://storage2.snappages.site/88SNPP/assets/files/2026-Jan-Feb-Stories-from-Central-Web-5.pdf'],
   ['GPSmyCity: Central United Methodist Church','https://www.gpsmycity.com/attractions/central-united-methodist-church-49702.html']],
  hours='Sunday worship 10 a.m.',brick='no',bcol='none',arch='Reuben H. Hunt',builder='J. M. Westall',
  archw='North Carolina Architects & Builders (NCSU Libraries): Reuben H. Hunt, architect; J. M. Westall, builder; Samuel I. Bean, stonecutter and stone contractor; John T. Corbin, stonemason'),

N('rigsbees-rock-house-hillsborough','Rigsbee\'s Rock House','Hillsborough','nc','landmark','standing',36.06015,-79.06594,'area','view','drive','','about 1928–1929',
  'A Tudor Revival country house built for Mack Rigsbee and his wife Julie, who bought the lots in 1927 and 1928; the Register form takes it to have been finished by late 1928 or early 1929. House, two-car garage, pump house, swimming pool, garden arch, planters and boundary wall are all of white flint rubble rock, said to have come from an Orange County farm. The form calls its main claim the link with Rigsbee, a convicted bootlegger: local stories, which the form reports as legend, tell of moonshine hidden in the deep roof spaces and made in a downstairs bathroom with a reinforced floor and an oversized drain. The Rigsbees lost the house to the mortgage in 1931; owners who bought it in 1986 restored it, and it was listed on the National Register in 1988.',
  'A one-and-a-half-storey house of white flint rubble under a steep hipped roof, on a lightly wooded lot of almost two acres with a low white flint wall on three sides, at the corner of Lawrence Road and the US 70 bypass about 2 miles east of Hillsborough (Register form); the old bypass is now mapped as US 70 Business. The pin is the road junction: the form puts the house on its northwest corner, which is wooded on the aerial, and the house itself was not picked out. Nothing read after the 1988 form says how it stands today.',
  '',
  'A private house: look from Lawrence Road only, and do not go onto the lot.',
  [W("Rigsbee's Rock House"),['North Carolina State Historic Preservation Office: National Register form (OR0302)','https://files.nc.gov/ncdcr/nr/OR0302.pdf']],
  conf='mixed',brick='?'),
]

PIN_NOTES={
 'port-washington-light-station':'ArcGIS PointAddress for 311 N Johnson Street; Wikipedia gives 43.391, -87.8677, the same spot.',
 'milwaukee-normal-school-girls-tech':'ArcGIS PointAddress for 1820 W Wells Street.',
 'central-methodist-church-asheville':'ArcGIS PointAddress for 27 Church Street.',
 'rigsbees-rock-house-hillsborough':'The junction of Lawrence Road and US 70 Business (the 1988 form\'s US 70 West Bypass), read off the aerial 120 m northeast of Wikipedia\'s point (36.05944, -79.06694) and checked against the OpenStreetMap roads; the form puts the house on the northwest corner. An ArcGIS intersection search for Lawrence Road and US 70 landed 1.1 km north, on another junction.',
}
