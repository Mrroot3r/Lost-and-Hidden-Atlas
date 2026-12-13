# Albany and Albany County, New York: National Register listings the Atlas did not yet have, in the city of Albany
# (Nut Grove, Hook and Ladder No. 4, the Whipple bowstring bridge and the Normanskill Farm, the Albany Perforated Wrapping
# Paper mill, the Mendelson lye works, St. Andrew's, First Congregational, Lincoln Park) and in Coeymans and Guilderland
# (the Ten Eyck and Coeymans-Bronck houses, the Mull house and cemetery, the Altamont fair's 1896 hall).
# Read from Wikipedia, the National Register records and forms, the Historical Marker Database, the City of Albany's copy
# of the paper mill's nomination, Capitalize Albany, the Albany Institute, the Altamont Fair and St. Andrew's own pages.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'cap_alb_ewfn','label':'Albany and Albany County, New York','added':'2026-12-13 23:45'}

PLACES=[
N('nut-grove-albany','Nut Grove (William Walsh House)','Albany','alb','landmark','standing',42.63354,-73.76844,'exact','view','drive','','1845',
  'William Walsh and his wife, of Albany\'s wealthy families, had Alexander Jackson Davis design this house in 1845, then outside the city in Bethlehem: a "Grecian country house" above the Hudson, Davis\'s only Greek Revival house in the Hudson Valley and the only one of his Grecian country houses known to survive. In the 1870s it went to Thomas McCarty, an Irish-born brickmaker and assemblyman, whose drive to South Pearl Street became McCarty Avenue. Eleanor Spensley bought it in 1902 for her Hospital for Incurables, which raised the roof and stayed until 1973; since then the Addictions Care Center of Albany has used it as a sober-living house, the Reilly House.',
  look='A two-story yellow brick house five bays long, now with a flat modern roof and sliding windows. The east side, once the front, keeps a full-length verandah on columns, window lintels carved with shells or rosettes and the old main door with its Greek Revival trim; the hipped roof, the two rear wings and the diamond-paned windows are gone. Wikipedia says some of the interior decoration survives; it is not open to visitors.',
  hook='The last of A. J. Davis\'s Grecian country houses, hidden behind a treatment center in the South End.',
  accn='A residential house of the Addictions Care Center of Albany, at the back of its 8-acre lot on the south side of McCarty Avenue just east of Bowne Street; it is a home for people in recovery, so look from McCarty Avenue and do not walk onto the grounds. Cherry Hill is a quarter-mile east.',
  links=[W('Nut Grove'), NR('74001215','Nut Grove')],
  conf=None, th=None, thn=None, brick='no', bcol='buff', hours='',
  arch='Alexander Jackson Davis', archw='National Register record (architect Davis, Alexander J.) and Wikipedia'),

N('hook-and-ladder-4-albany','Hook and Ladder No. 4 (Truck No. 4)','Albany','alb','civic','standing',42.64153,-73.77975,'exact','view','drive','','1909–1912',
  'In 1909 Albany voted $38,000 for a firehouse at Delaware Avenue and Marshall Street, where the city was spreading up the hill along the new trolley line, and asked the Albany architect Marcus T. Reynolds to design it; it was finished in 1912. Reynolds chose the stepped gables of the Dutch colonial town, of which nothing was left in Albany, with terra cotta that tells the city\'s history. It was built for horses, with harnesses that dropped from the ceiling when the alarm rang; the horses were retired in 1919, and it is still a working firehouse.',
  look='Brick laid in Flemish bond with deep-struck joints, trimmed with olive-green terra cotta: two six-step gables, each topped by a three-foot beaver holding a shield, a crest with two gargoyles holding the city\'s arms, corbel heads over the truck doors that local lore says are Reynolds and three city officials, and a half-octagon tower on Marshall Street. A plaque over the door reads "A.F.D., 1910". The inside was renovated in 1991 and is a working station.',
  hook='A Dutch step-gabled firehouse guarded by terra cotta beavers.',
  accn='City of Albany Fire Department station at the corner of Delaware Avenue and Marshall Street. Look from the sidewalk and keep the apron and driveway clear. St. James\' Church stands across the avenue.',
  links=[W('Hook and Ladder No. 4'), NR('01000247','Hook and Ladder No. 4')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Marcus T. Reynolds', archw='National Register record (architect Reynolds, Marcus T.) and Wikipedia',
  stone='A.F.D., 1910', stonew='Wikipedia, from the Register nomination: a plaque above the main door in raised lettering reads "A.F.D., 1910"'),

N('whipple-bowstring-truss-bridge-normanskill','Whipple bowstring truss bridge (Normanskill Farm Bridge)','Albany','alb','landmark','standing',42.63583,-73.80056,'exact','public','walk','','1867',
  'An iron bowstring truss of the kind Squire Whipple of Albany introduced on the Erie Canal in 1841: a cast-iron arch that takes the load in compression, tied by wrought-iron links in tension. This one was built in 1867 by Simon De Graff of Syracuse, after Whipple had stopped enforcing his patent, and is one of the oldest iron bridges left in the county and one of three of the type known to survive. Charles Stevens bought it from "Schoharie" and set it on new abutments in 1899 or 1900 to carry his farm road across a ravine; the Register form for the farm also says, in one place, that it first carried the Delaware Turnpike over the Normans Kill.',
  look='A 110-foot span over a dry ravine, with nine cast-iron sections forming each arch, wrought-iron bottom chords of open links, a plank deck and later steel guardrails, on concrete and random-ashlar stone abutments. Wikipedia says all foot and bicycle traffic was stopped in 2025; both ends can still be reached, but not the bridge itself.',
  hook='One of the last of Squire Whipple\'s canal bridges, in the woods at the city\'s edge.',
  accn='Owned by the City of Albany, on Mill Road about 100 feet west of Normanskill Drive, at the Normanskill Farm. The bridge is closed to everyone (Wikipedia, 2025): look from either end and do not cross. Park at the farm\'s lot on Mill Road. Hours not checked.',
  links=[W('Whipple Cast and Wrought Iron Bowstring Truss Bridge'), NR('71000523','Whipple Cast and Wrought Iron Bowstring Truss Bridge'), ['National Register form: Normanskill Farm','https://npgallery.nps.gov/GetAsset/dec92e2a-bb0f-40f5-81e5-25cabed645a3']],
  conf='mixed', th=[42.63493,-73.80010], thn='Normanskill Farm parking area, Mill Road', brick='no', bcol='none', hours='',
  was='lm-whipple-bowstring-truss-bridge',
  builder='Simon De Graff', archw='National Register record (DeGraft, Simon), the Normanskill Farm form (built in 1867 in Syracuse by Simon deGraff) and Wikipedia (Simon De Graff of Syracuse)'),

N('normanskill-farm-albany','Normanskill Farm (Stevens Farm)','Albany','alb','landmark','standing',42.6358,-73.8019,'site','public','walk','','about 1806–1954',
  'Mills stood in this hollow of the Normans Kill from the time of the Van Rensselaer manor; about 1806 the manor agent Abraham Hun took the lease and built a summer house above the turnpike bridge, the start of the Main House. Later owners were a doctor, judges, lawyers and industrialists, and from 1894 to 1954 Charles P. and Jennie Stevens ran it as the Normanskill Farm Dairy, one of the Capital District\'s large milk dealers. The marker says the last cows were sold in 1970 and the city bought the farm in 1980 for open space; the mounted police keep their horses here.',
  look='Eight old buildings on a bluff above the creek: the brick Main House (about 1806, remodelled about 1852 in the Greek Revival style and again about 1900), a tenant house of about 1830, a hay barn of about 1875 (its sign says 1892), the gambrel-roofed dairy barn of about 1912 (sign 1920) built for forty cows and now the police stable, and a sheep barn, turkey coop, pig house and farm shop, where local blacksmiths work a forge. The marker says ruins of a sawmill and an ice house of the 1800s lie along the trail. The buildings are in police and caretaker use, not open.',
  hook='A gentleman\'s farm turned city dairy, now home to Albany\'s police horses.',
  accn='Owned by the City of Albany. The city\'s marker stands in the parking area on Mill Road just west of Normanskill Drive, below Delaware Avenue; the dog park and community garden west of the farm are city ground too. The barns and houses are in use by the police and a caretaker: stay off them. Hours not checked.',
  links=[NR('100003625','Normanskill Farm'), ['National Register form: Normanskill Farm','https://npgallery.nps.gov/GetAsset/dec92e2a-bb0f-40f5-81e5-25cabed645a3'], ['Historical Marker Database: The Normanskill Farm','https://www.hmdb.org/m.asp?m=306951']],
  conf=None, th=[42.63493,-73.80010], thn='Normanskill Farm parking area, Mill Road', brick='?', hours='',
  apart='whipple-bowstring-truss-bridge-normanskill: the bridge is listed on its own and stands at the east end of the farm'),

N('albany-perforated-wrapping-paper-mill','Albany Perforated Wrapping Paper Company mill (Slip 12)','Albany','alb','industry','standing',42.66373,-73.73854,'site','view','drive','','1918–1936',
  'Seth Wheeler of Albany patented an improved wrapping paper in 1871 and founded the Albany Perforated Wrapping Paper Company in 1877; its chief product was toilet paper, and the Register nomination calls it the largest maker of toilet paper and paper towels in the world early in the 1900s. Work on this mill began in March 1918, the first mill was running in December 1918, and sections went on being added to 1936, to designs by the paper-mill engineer George F. Hardy of New York. About 1,000 people worked here in the late 1920s; the mill closed on December 5, 1964, was Huck Finn\'s Warehouse from 1985, and was turned into Slip 12, with 273 apartments and shops, from 2022.',
  look='A long, mostly one-story brick and steel mill on about ten acres, with big steel multi-pane windows; the nomination calls it largely unaltered, its south wall painted brick. Now apartments, with shops, a brewery and a coffee bar in the ground floor (Capitalize Albany, 2022).',
  hook='Where Albany made the world\'s toilet paper.',
  accn='Privately owned apartments and shops at 19 to 25 Erie Boulevard. The shops are open to customers; their hours were not checked. The rest of the building is private homes: look from the street.',
  links=[['City of Albany: Register nomination draft, Albany Perforated Wrapping Paper','https://selfservice.albanyny.gov/sites/default/files/NY_Albany%20Co_Albany%20Perforated%20Wrapping%20Paper_19%20Erie%20Boulevard_DRAFT.pdf'], ['Albany Institute: Perforated toilet paper','https://www.albanyinstitute.org/online-exhibition/50-objects/section/perforated-toilet-paper'], ['Capitalize Albany: Slip 12 (2022)','https://capitalizealbany.com/news-events/2022/05/iconic-warehouse-at-huck-finn-has-a-new-name-commercial-tenants-announced-as-part-of-65-million-transformational-warehouse-district-redburn-development-project/']],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='George F. Hardy', archw='Register nomination draft (City of Albany copy): architect George F. Hardy, a New York engineer and architect of paper mills'),

N('mendelson-and-son-building-albany','A. Mendelson and Son Company Building','Albany','alb','industry','standing',42.63767,-73.75386,'exact','view','drive','','about 1905–1909',
  'The block at 40 Broadway held John A. Goewey\'s hollowware works and then the Capital City Malleable Iron Company before A. Mendelson and Son, makers of lye and potash, took it in 1895. A fire in 1904 gutted the old five-story building, putting 150 people out of work, and this smaller one went up some time between about 1905 and 1909. B. T. Babbitt, another lye maker, used it from 1919 to 1965, and Greenbush Tape and Label has worked here since 1969.',
  look='A plain three-story brick factory, 10 by 13 bays, on a cut bluestone foundation, with 12-over-12 wooden windows under segmental arches, a parapet capped with terra cotta barrel tiles, and "Port Business Center" painted in black on yellow under the east roofline. Inside, the original traction elevator and iron fire doors survive (Wikipedia). One of the few early industrial buildings left on Albany\'s waterfront.',
  hook='A lye works rebuilt after the 1904 fire, still in industrial use.',
  accn='Privately owned and in business use, on the west side of Broadway between Fourth Avenue and Vine Street. Look from Broadway.',
  links=[W('A. Mendelson and Son Company Building'), NR('03000021','A. Mendelson and Son Company Building')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('st-andrews-episcopal-albany','St. Andrew\'s Episcopal Church','Albany','alb','worship','standing',42.66467,-73.78819,'exact','open','drive','','1930–1931',
  'St. Andrew\'s began in 1892 as a mission chapel of St. Paul\'s at the end of the Madison Avenue trolley line and became its own parish in 1899. Its cornerstone was laid on St. Andrew\'s Day, November 30, 1930, and the church, which cost $250,000, was ready for its dedication the next Easter. The architect Norman Sturgis, who had drafted for Ralph Adams Cram, modelled it in part on St Albans Abbey in England.',
  look='A stone Late Gothic Revival church with a high, narrow nave and arcade, 32 stained-glass windows, white oak furnishings and a Douglas fir ceiling of bolted trusses. A Roman brick from St Albans Abbey is set in the link to the 1956 parish house, which is light brown brick.',
  hook='An Albany church with a Roman brick from St Albans Abbey in its wall.',
  accn='An active Episcopal parish at 10 North Main Avenue at Madison Avenue, Pine Hills. Visitors are welcome at services; service times from the parish\'s own website.',
  links=[W('St. Andrew\'s Episcopal Church (Albany, New York)'), ['St. Andrew\'s Episcopal Church','https://www.standrewsalbany.org/']],
  conf=None, th=None, thn=None, brick='no', hours='Sunday 9:30 a.m. Holy Eucharist; Tuesday 6:30 p.m. Evening Prayer in the chapel',
  arch='Norman Sturgis', archw='Wikipedia and the Register list: architect Norman Sturgis'),

N('first-congregational-church-albany','First Congregational Church of Albany (Ray Palmer Memorial)','Albany','alb','worship','standing',42.65406,-73.78594,'exact','view','drive','','1917–1919',
  'The congregation began in 1850 downtown, and in 1852 its church hosted the Albany Convention, at which American Congregationalists broke with the Presbyterians. Having sold its 1866 church on Eagle Street to the city, it built here in the new Woodlawn neighbourhood to designs by Fuller and Robinson: the cornerstone was laid on November 25, 1917, wartime shortages slowed the work, and it was dedicated in the last week of April 1919 as the Ray Palmer Memorial, after its first pastor. It was the first Colonial Revival church in Albany; the Sunday school wing was added in 1960–61.',
  look='A red brick church in the Wren and Gibbs manner, with an Ionic portico of four fluted columns, "First Congregational Church" cut across the entablature, brick quoins and a four-stage steeple ending in a copper bell-shaped cupola. Inside, fluted pilasters carry a modillioned entablature with triglyphs round the flat ceiling; the font and the bell came from the 1866 church. The north wing of 1960–61 is a plain modern brick addition.',
  hook='Albany\'s first Colonial Revival church, with triglyphs round its ceiling.',
  accn='An active congregation at 405 Quail Street at Maple Avenue, Woodlawn. Wikipedia says services are held on Sunday mornings except in July and August; no current church website was found, so look from the street unless you attend a service.',
  links=[W('First Congregational Church of Albany'), NR('14000259','First Congregational Church of Albany'), ['National Register form: First Congregational Church of Albany','https://npgallery.nps.gov/GetAsset/8f9761d5-f7be-466b-a0bd-fa1fc842bf6a']],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Fuller and Robinson', builder='William Sayles and Son', archw='Register form (2014): designed by Fuller & Robinson; William Sayles & Son served as the contractor',
  trig='yes', legow='Register nomination form (2014): the raised centre of the sanctuary ceiling is framed by "the heavy modillioned entablature with triglyphs" (inside the church)',
  stone='Ray Palmer Memorial', stonew='Wikipedia, from the Register nomination: the stone panel above the middle entrance is engraved with the words "Ray Palmer Memorial"'),

N('lincoln-park-albany','Lincoln Park','Albany','alb','inst','standing',42.64531,-73.76399,'area','public','walk','','1890–1933',
  'The Beaver Kill\'s ravine held mills and a brewery before 1737, brickyards along Morton Avenue in the 1800s, and the Irish shantytown of Martinville; the city was allowed to buy the land for a park in 1890, opened Albany\'s first public playground here, and cleared Martinville in 1910. Charles Downing Lay drew a plan in 1913, and the horseshoe-shaped concrete pool of 1931, the city\'s first large public pool, and its Colonial Revival bathhouse of 1930–33, partly paid for with WPA money, were built close to where he put them.',
  look='About 68 acres of hills, ravine and fields. The pool is more than 300 feet across at its widest; the long brick bathhouse by Thomas L. Gleason Jr. has a clock tower and arcades on terra cotta-clad spiral columns, and a plaque on it reads "Thomas L. Gleason Architect". A small red-brick 1930s comfort station, the 1852 James Hall Office, the Beaver Kill ravine and the 1993 Martin Luther King Jr. statue at Morton Avenue are all in the park.',
  hook='Albany\'s great horseshoe pool, in a ravine that held brickyards and a shantytown.',
  accn='A City of Albany park in the South End, crossed by Dr. Martin Luther King Jr. Boulevard (South Swan Street). Open ground; the pool opens in summer, hours not checked.',
  links=[W('Lincoln Park (Albany, New York)'), NR('100000890','Lincoln Park'), ['National Register form: Lincoln Park','https://npgallery.nps.gov/GetAsset/13b7f8c4-e097-4231-9ce8-ee103ea39358']],
  conf=None, th=None, thn=None, brick='some', bcol='red', hours='',
  arch='Charles Downing Lay; Thomas L. Gleason Jr.', archw='Register form: park plan by Charles Downing Lay (1913); bathhouse by Thomas L. Gleason Jr.',
  apart=['beaver-kill: that entry is the buried creek and its ravine; this is the whole park with its 1930s pool and bathhouse','james-hall-office-albany: the James Hall Office is one building inside the park, listed on its own']),

N('tobias-ten-eyck-house-coeymans','Tobias Ten Eyck House and its two burying grounds','Coeymans','albco','landmark','standing',42.5127,-73.80845,'area','view','drive','','about 1758',
  'A one-and-a-half-story brick house of about 1758 on a coursed stone foundation, with a gambrel roof and chimneys in the end walls. The property holds two burial grounds, one for the Ten Eyck family and one for the people the family enslaved. It was listed on the National Register in 1994.',
  look='The house and the burying grounds are on private land. No source read describes what can be seen of the graves or whether the house shows from the road; interior not checked.',
  hook='A 1750s Dutch brick farmhouse with a burial ground of the enslaved beside the family\'s own.',
  accn='Private property on Old Ravena Road (Pictuay Road) north of its junction with US 9W (Register record). Which house on the road it is was not settled: the pin is on the road, not the house. Look from the road only.',
  links=[W('Tobias Ten Eyck House and Cemeteries'), NR('94001375','Tobias Ten Eyck House and Cemeteries')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('coeymans-bronck-stone-house','Coeymans-Bronck Stone House','Coeymans','albco','landmark','standing',42.46639,-73.79167,'site','view','drive','','1769',
  'A one-and-a-half-story rubblestone house built in 1769, with a gambrel roof; the Register gives 1769 and 1823 as its years. It was listed on the National Register in 2003.',
  look='Stone walls under a gambrel roof, and a broad, finely panelled Georgian split (Dutch) door; a modern one-and-a-half-story wing is joined to the south end. Interior not checked.',
  hook='',
  accn='A private house on NY 144, Coeymans (Register record). Look from the road.',
  links=[W('Coeymans-Bronck Stone House'), NR('03001148','Coeymans-Bronck Stone House')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('mull-house-coeymans','Mull House and Cemetery','Coeymans','albco','landmark','standing',42.50605,-73.78143,'site','view','drive','','about 1825',
  'A two-and-a-half-story timber-framed farmhouse of about 1825 in the Federal style, on a stone foundation under a gambrel roof; the picture on its Wikipedia page credits it to Barent Mull. The family cemetery beside it keeps about a dozen stones, and a barn of about 1890 stands on the property.',
  look='The gambrel-roofed frame house, the small family cemetery and the barn. Interior not checked.',
  hook='',
  accn='Private property at 65 Fox Street (Register record). Look from the road.',
  links=[W('Mull House and Cemetery'), NR('99000871','Mull House and Cemetery')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('fine-arts-flower-building-altamont','Fine Arts and Flower Building (Exhibition Hall), Altamont Fairgrounds','Altamont','albco','amuse','standing',42.69841,-74.02884,'exact','open','drive','','1896',
  'Built in 1896 for the Altamont fairgrounds, to designs by Hiram Schoonmaker, and used at the fair every year since. It is the only building on the grounds that keeps much of its first form, and was listed on the National Register in 2004.',
  look='A large one-story cross-shaped hall with an open interior, the kind built at country fairs in the late 1800s. Inside during the fair.',
  hook='',
  accn='On the Altamont Fairgrounds, Route 146 at Arlington Street, Altamont. The hall is open during the Altamont Fair in mid-August (August 18 to 23 in 2026, Cornell Cooperative Extension); at other times look from outside the grounds. Hours from the fair\'s own page.',
  links=[W('Fine Arts and Flower Building, Altamont Fairground'), NR('03001518','Fine Arts and Flower Building Altamont Fairground'), ['Altamont Fair: hours','https://altamontfair.com/pageserver.asp?page=hours']],
  conf=None, th=None, thn=None, brick='?', hours='During the Altamont Fair in mid-August only: gates from 10 a.m. (noon the first day); exhibit halls to 10 p.m., 8 p.m. on Sunday',
  arch='Hiram Schoonmaker', archw='National Register record: architect Schoonmaker, Hiram'),
]

PIN_NOTES={
 'nut-grove-albany':'Moved to the OpenStreetMap heritage point for Nut Grove (23 m from the Wikipedia point); on the leaf-off aerial it sits on a small flat-roofed building at the south edge of the treatment center lot, with the parking lot to its north and the other center buildings to the west, as Wikipedia describes.',
 'hook-and-ladder-4-albany':'Moved from the street intersection to the OpenStreetMap fire-station building at Delaware Avenue and Marshall Street (mapped as Albany FD Engine 9, 360 Delaware Avenue, tagged historic); the aerial shows a large building with a complex roof there, across from the green-roofed St. James church.',
 'whipple-bowstring-truss-bridge-normanskill':"The Wikipedia coordinate falls on the bridge: the leaf-off aerial shows the span crossing the wooded ravine east of the farm buildings. The parking point is the city marker's position on Historical Marker Database, which the aerial shows as a gravel lot on Mill Road above the creek.",
 'normanskill-farm-albany':"Register list coordinate; the leaf-off aerial shows it on the farm's group of houses and barns on the bluff, with the gravel lot on Mill Road to the south-east.",
 'albany-perforated-wrapping-paper-mill':'Address lookup of 19 Erie Boulevard; the aerial shows it on the roof of the big low mill building between the railroad and Erie Boulevard.',
 'mendelson-and-son-building-albany':'Address lookup of 40 Broadway; the aerial shows it on a square flat-roofed building between Interstate 787 and the river.',
 'st-andrews-episcopal-albany':"Moved from the address point to OpenStreetMap's church point, 39 m south; the aerial shows a gabled cross-shaped building on the west half of the block at North Main and Madison avenues.",
 'first-congregational-church-albany':'Address lookup of 405 Quail Street; the aerial shows it on the church building at the corner of Quail Street and Maple Avenue with its parking lot to the south-west.',
 'lincoln-park-albany':'Wikipedia coordinate for the park; the aerial shows it on the athletic field in the middle of the park (the pool was not picked out), so it stands for the park as a whole.',
 'tobias-ten-eyck-house-coeymans':'The Wikipedia point is in woods about 280 m east of Old Ravena Road with no building near it; the pin was moved to Old Ravena Road where OpenStreetMap maps its bridge at that latitude, since the house on the road could not be picked out.',
 'coeymans-bronck-stone-house':'Wikipedia coordinate; the aerial shows it beside a house in a cleared lot on the east side of NY 144 just north of a creek. Which building is the stone house was not settled.',
 'mull-house-coeymans':'Address lookup of 65 Fox Street; the aerial shows it on a house in woods above the Hudson.',
 'fine-arts-flower-building-altamont':'Moved to the OpenStreetMap building mapped as the Flower and Fine Arts Building (129 Grand Street), 50 m east of the Wikipedia point; the aerial shows a white cross-shaped hall on the fairgrounds.',
}
