#!/usr/bin/env python3
# Lincoln County, North Carolina (Lincolnton, Iron Station, Denver, Vale), batch nc_wspj, December 27, 2026, with two places from
# older leads: Lost Cove (Yancey County, North Carolina) and Sligo (Dent County, Missouri). Sources: National Register forms on the
# state's site, Lincoln County landmark reports, the Historical Marker Database, the state highway marker essays, Lincolnton's own
# walking tours, Preservation North Carolina, the owners' pages, the Forest Service and the Southern Appalachian Highlands
# Conservancy. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def FORM(n): return L('National Register form (PDF)','https://files.nc.gov/ncdcr/nr/%s.pdf'%n)
def HM(n,t): return L(t+' (Historical Marker Database)','https://www.hmdb.org/m.asp?m=%d'%n)
TOUR=L('City of Lincolnton downtown walking tour','https://lincolntonnc.org/642/Historic-Downtown-Walking-Tour')
CEM=L('City of Lincolnton cemetery tour','https://lincolntonnc.org/641/Historic-Cemetery-Tour')

BATCH={'key':'nc_wspj','label':'North Carolina: Lincoln County','added':'2026-12-27 09:37'}

PLACES=[
N('rock-springs-camp-meeting-ground-denver-nc','Rock Springs Camp Meeting Ground','Denver','nc','worship','standing',35.53956,-81.02561,'exact','open','drive','','1830–',
'A village of bare wooden cabins that comes to life for two weeks a year. Daniel Asbury began Methodist camp meetings at nearby Terrell in 1794, '
'and the meeting moved here about 1830, when Joseph Mundy deeded the land. Families still move into their cabins, which are called tents, '
'every August. Fire took 89 tents in 1973 and more in 1981; they were built again, and the arbor was not touched.',
look='In the middle stands the arbor, a great hipped roof on hand-hewn, pegged timbers, open on all sides, with seats for about 1,000 and a bell. '
'Round it in square rings stand the unpainted plank tents, shoulder to shoulder. Counts run from 225 to 288. Tent No. 1 is said to be the oldest.',
hook='About 250 unpainted cabins in rings round an open-air church from the 1830s, still full every August.',
accn='On Campground Road, about half a mile east of NC 16. The ground belongs to the camp meeting and the tents to families. The rings can be '
'seen from the road all year; the time to walk in is camp meeting. No rule for visits at other times was found.',
hours='Camp meeting begins the first Sunday in August and runs two weeks, with three services a day',
links=[L('Rock Springs Camp Meeting: campground information','https://www.rockspringscampmeeting.com/campground-info'),
L('Rock Springs Camp Meeting: history','https://rockspringscampmeeting.com/history-lingo'),REC('72000970'),FORM('LN0008'),
L('SAH Archipedia','https://sah-archipedia.org/node/80920'),L('Our State','https://www.ourstate.com/weve-come-this-far-by-faith/')],
brick='no',bcol='none',stars='4'),

N('tuckers-grove-camp-meeting-ground-nc','Tucker’s Grove Camp Meeting Ground','Iron Station','nc','worship','standing',35.46676,-81.08400,'exact','view','drive','','mid-1800s–',
'A Black camp meeting ground still in use. The grove was a Methodist camp in the first half of the 1800s, and the land came from Mary Tucker. '
'African Americans have held the meeting here since the 1870s; the stone at the ground says 1874, the National Register form 1876, and the Rock Springs meeting’s own '
'history 1868. It belongs to the A.M.E. Zion tradition. The ground was repaired in 2017 with help from the Duke Endowment.',
look='A square of small frame cabins, called tents, round a grassy yard; the form counted about 98. In the center is the arbor, a steep '
'pyramid of a roof in three tiers, on posts that are tree trunks, with pegged rafters and a mourners’ bench inside. Some tents on the east side had burned before 1972.',
hook='A steep-roofed arbor on tree-trunk posts, and a square of cabins that has filled every August since the 1870s.',
accn='Near Machpelah, a short way off NC 73, and seen from the road beside it. The meeting runs from the third Saturday of August to the fourth Sunday. '
'The cabins are private; the public is there for camp meeting, and no rule for other times was found.',
links=[REC('72000972'),FORM('LN0011'),W('Tucker\'s Grove Camp Meeting Ground')],
brick='no',bcol='none',stars='3'),

N('reinhardt-craig-kiln-vale-nc','Reinhardt-Craig pottery and groundhog kiln','Vale','nc','industry','standing',35.56315,-81.42920,'site','view','drive','','1933–1936',
'The working place of Burlon Craig, who carried on the Catawba Valley way of making pots; the National Register form says that from 1957 Craig was the only traditional potter left there. Harvey Reinhardt built the house, shop and kiln '
'between 1933 and 1936, and Craig bought them in 1945. Craig made storage jars, churns, milk crocks and, for collectors, face jugs, fired with wood under '
'an alkaline glaze. The form calls the kiln the oldest fully intact working one of its kind in the state.',
look='The kiln is a groundhog kiln: a long, low brick vault about 25 feet by 11 and a half, its floor three feet below the ground, with a red brick chimney at '
'the north end and a woodshed at the other. It took more than 125,000 bricks and holds 450 to 500 gallons of pots. The shop, sheds and small house stand up the slope.',
hook='A brick kiln half sunk in the ground, where Burlon Craig fired face jugs with wood.',
accn='At 3171 Cat Square Road, by the corner of Palm Tree Church Road. Private property. The buildings stand in an open field and can be seen from Cat Square Road.',
links=[REC('07001376'),L('National Register form (Lincoln County copy, PDF)','https://www.lincolncountync.gov/DocumentCenter/View/18657/Reinhardt_Craig_NRN_Final_On_SHPO_Site')],
builder='Harvey Reinhardt',archw='The National Register form says Harvey Reinhardt built it',brick='some',bcol='mixed',stars='3'),

N('graham-round-barn-iron-station-nc','Graham round barn','Iron Station','nc','barn','standing',35.47966,-81.06732,'exact','view','drive','','about 1892',
'A sixteen-sided barn from about 1892 on the farm of William A. Graham Jr., who was North Carolina’s Commissioner of Agriculture from 1908 to 1923. '
'The farmhouse beside it is from 1894, after an earlier one burned. The county’s landmark report found the barn in excellent condition.',
look='Sixteen walls of boards and battens on a low stone foundation, under one great cone of a roof with an eight-sided cupola that has no windows. '
'From above the roof is bright rust red.',
hook='A barn with sixteen sides under one huge red roof.',
accn='At 830 Beth Haven Church Road. A private farm: look from the road only. The barn stands about 150 yards back behind trees, so it may be hard to see when the leaves are on.',
links=[REC('77001004'),FORM('LN0001'),L('Lincoln County landmark application (PDF)','https://www.lincolncountync.gov/DocumentCenter/View/18646/Graham_Round_Barn_Local_Landmark_Designation_Application')],
brick='no',bcol='none',stars='3'),

N('laboratory-mill-lincolnton','Laboratory Mill','Lincolnton','nc','mill','standing',35.43935,-81.25660,'exact','view','drive','','1887',
'A brick cotton mill with a stranger past than most. A cotton factory worked at this spot on the South Fork from about 1819 and burned in 1861. In 1863 the Confederate '
'government put up a laboratory here that made medicines for its army, and the place has been called Laboratory ever since. Daniel E. Rhyne and James A. Abernethy built the '
'present mill in 1887. It shut in the 1990s, was later restored, and is now a wedding and event hall.',
look='A long L of brick, the walls given a red wash, with a raised roof of windows along the ridge, a belfry, and a square tower with a hipped roof. '
'The old dam, about 300 feet long, crosses the river beside it, and a round rubble-stone reservoir survives. Two houses of the mill’s owners, from about 1844 and 1894, stand on Laboratory Road.',
hook='A cotton mill on the spot where the Confederacy made its medicines.',
accn='At 848 Southfork Road, two miles south of the courthouse. The mill is a private event hall and is open for events and by arrangement; it is easily seen from the road. The two old houses are private homes.',
links=[REC('03001273'),FORM('LN0268'),HM(156692,'Laboratory marker'),L('Preservation North Carolina: Laboratory Mill','https://www.presnc.org/news/laboratory-mill-life-restoration/'),
L('Clio','https://theclio.com/entry/56591')],
conf='mixed',brick='?',builder='Daniel E. Rhyne; James A. Abernethy',archw='The National Register form names them as the men who built the mill for their company',stars='3'),

N('machpelah-church-cemetery-nc','Machpelah Presbyterian Church and cemetery','Iron Station','nc','worship','standing',35.46530,-81.09014,'exact','view','drive','','1801–1848',
'The burying ground and chapel of Lincoln County’s iron families, the Davidsons, Grahams and Brevards. The cemetery began in 1801 with Polly Graham’s grave. '
'The church followed in 1848, paid for in part by Alexander Brevard’s will, and cost $1,050. The National Register form calls it the oldest church building in the '
'county to survive intact. A foundation has owned it since 2018 and put on a new cedar shake roof in 2024.',
look='A small, plain brick church on a cut stone foundation, painted white, with its first doors and pews and a gallery where enslaved worshippers sat. '
'The graveyard lies about 220 feet to the northeast, inside a wall of stone laid without mortar, with about 105 markers.',
hook='The ironmasters’ white church, and their graves inside a dry stone wall.',
accn='At 226 Brevard Place Road, about 60 feet from the road. Owned by the Machpelah Church Foundation, which holds a few services, one of them at sunrise on Easter. No hours were found.',
links=[L('National Register form (PDF)','https://www.hpo.nc.gov/nr-nominations//LN0516/open'),L('State highway marker essay','https://www.dncr.nc.gov/blog/2024/01/19/machpelah-cemetery-o-58'),HM(156520,'Machpelah marker')],
brick='no',bcol='painted',stars='3'),

N('pleasant-retreat-academy-lincolnton','Pleasant Retreat Academy','Lincolnton','nc','school','standing',35.47325,-81.25634,'exact','view','drive','','1817–1820',
'The schoolhouse of an academy chartered in 1813. The building went up between 1817 and 1820 and opened in February 1820. It later passed to the '
'United Daughters of the Confederacy, who used it as a memorial hall, and it was the town’s library from about 1925 to 1965.',
look='A plain brick box of two stories in Flemish bond, the ends of the bricks glazed dark so the walls look checkered.',
hook='A frontier school of 1820 with glazed checkerboard brickwork.',
accn='At 129 East Pine Street, on the corner of North Academy Street, a block behind Main Street. Seen from the sidewalk; no opening hours were found.',
links=[REC('75001277'),FORM('LN0007'),HM(261581,'Pleasant Retreat Academy marker'),TOUR],
name2='Memorial Hall',brick='?',stars='2'),

N('emmanuel-lutheran-church-lincolnton','Emmanuel Lutheran Church','Lincolnton','nc','worship','standing',35.47003,-81.25673,'exact','open','drive','','1919–1920',
'The church of a congregation that goes back to the old log union church across the street. Work began in April 1919 with Henry A. Kistler as contractor, '
'and the church was dedicated on October 10, 1920. The architect is not known. A chapel by Marsh and Hawkins was added in 1954.',
look='A four-stage tower in the center of the front, ending in a cone-shaped spire. The walls are tapestry brick in red, brown and olive, trimmed with pale beige terra cotta and granite, '
'with pointed windows and stepped buttresses.',
hook='Red, brown and olive bricks, pale terra cotta and a cone for a spire.',
accn='At 216 South Aspen Street, just south of the courthouse square. An active congregation.',hours='?',
links=[REC('94001454'),FORM('LN0309'),W('Emmanuel Lutheran Church (Lincolnton, North Carolina)')],
builder='Henry A. Kistler',archw='The National Register form names Henry A. Kistler as the contractor',brick='some',bcol='mixed',stars='2'),

N('old-white-church-cemetery-lincolnton','Old White Church Cemetery','Lincolnton','nc','burial','standing',35.47000,-81.25550,'exact','public','drive','','1788–',
'The first burying ground of Lincolnton’s German settlers, Lutheran and Reformed together, on land given in 1788. The log church they shared, the Old White Church, '
'burned on December 23, 1893. The minister J. G. Arends, who died in 1807, is buried here. In 1951, 201 graves were moved.',
look='About 265 stones on an open lawn, the oldest cut in German, and a burial vault of the Hoke family. The National Register form reads the earliest dated stone as '
'February 16, 1801; the city’s tour names one of 1792.',
hook='Gravestones in German, two blocks from a Southern courthouse.',
accn='At East Church and South Aspen Streets, across from Emmanuel Lutheran Church. An open lawn beside the sidewalk, and a stop on the city’s own cemetery tour.',
links=[REC('94001459'),FORM('LN0310'),CEM],conf='mixed',brick='no',bcol='none',stars='2'),

N('old-methodist-church-cemetery-lincolnton','Old Methodist Church Cemetery','Lincolnton','nc','burial','standing',35.46825,-81.25610,'exact','public','drive','','1828–',
'The graveyard of Lincolnton’s first Methodist church. The first burial was a minister, James Hill, in 1828. The church that stood here was pulled down in 1963. Black members of the congregation were buried at the west end.',
look='Old marble stones, some signed by their carvers, a cast-iron fence round the Bridges family plot, and plain fieldstones at the west end that mark the Black graves. A paved cross is set in the lawn by the gate.',
accn='At South Aspen and West Congress Streets, below the courthouse square, by the rail trail. Fenced, with a gate on West Congress Street, and a stop on the city’s own cemetery tour.',
links=[REC('94001458'),FORM('LN0562'),HM(44439,'Old Methodist Cemetery marker'),CEM],brick='no',bcol='none',stars='2'),

N('st-lukes-episcopal-church-lincolnton','St. Luke’s Episcopal Church and cemetery','Lincolnton','nc','worship','standing',35.47433,-81.25335,'exact','open','drive','','1885–1886',
'A country Gothic church whose designer also carved it. Silas McBee, who went to school in Lincolnton and later edited the Episcopal Church’s chief magazine, drew the plans and cut some of the finest work round the chancel '
'with his own hands. It replaced the congregation’s first church, of 1843. It was consecrated on August 12, 1886. The frame walls were faced with red brick in 1922 and 1923. The Confederate general Stephen Dodson Ramseur '
'is buried in the churchyard; Hurricane Hugo destroyed his obelisk in 1989, and a copy went up in 1991.',
look='Outside, a red brick Gothic church under big trees. Inside, by the National Register form, a carved altar and screen with the words HOLY HOLY HOLY, and 14 stained-glass windows. In the graveyard, '
'the tall Guion obelisk is signed by J. Baird of Philadelphia.',
hook='The man who drew the plans carved the chancel himself.',
accn='At 303 North Cedar Street, four blocks northeast of the courthouse. An active congregation; the churchyard is beside the street.',hours='?',
links=[REC('91001914'),FORM('LN0554'),CEM],
arch='Silas McBee',archw='The National Register form names Silas McBee as the designer',brick='yes',bcol='red',stars='3'),

N('emanuel-reformed-church-lincolnton','Emanuel United Church of Christ','Lincolnton','nc','worship','standing',35.47296,-81.25321,'exact','open','drive','','1913',
'Built in 1913 for the town’s German Reformed congregation, which dates itself to 1787, and first used on Christmas Day of that year. Henry E. Bonitz was the architect. '
'Lightning set it on fire on April 20, 1991, and the first service after the repairs was on April 19, 1992, a year less a day later.',
look='A Gothic church in red-orange brick on Main Street. Its cornerstone gives both the old name and the two dates.',
hook='Struck by lightning in 1991, and back in use a year later.',
accn='At 329 East Main Street, across from the post office. An active congregation.',hours='?',
links=[REC('94001453'),FORM('LN0312'),W('Emanuel United Church of Christ (Lincolnton, North Carolina)')],
arch='Henry E. Bonitz',archw='The National Register form names Henry E. Bonitz as the architect',stone='Emanuel Reformed Church, 1787, 1913',stonew='The National Register form quotes the cornerstone',
name2='Emanuel Reformed Church',brick='yes',bcol='red',stars='2'),

N('lincoln-cultural-center-lincolnton','Lincoln Cultural Center (First Baptist Church)','Lincolnton','nc','worship','standing',35.47323,-81.25225,'exact','open','drive','','1920–1922',
'A domed church that became the county’s museum and arts building. James M. McMichael of Charlotte designed it for the First Baptist congregation; the plans were approved in 1919 and the '
'church was finished in 1922. It has been the cultural center since September 1991 and holds the Lincoln County Museum of History.',
look='A brick church in the shape of a cross, with a round dome in the middle and a tall portico of four columns facing Main Street.',
hook='A round dome and four big columns on a small-town Main Street, and you can go in.',
accn='At 403 East Main Street, at the end of the shopping blocks.',hours='Monday to Friday 10 a.m. to 5 p.m., Saturday 11 a.m. to 4 p.m., by the chamber of commerce’s page',
links=[REC('94001456'),L('Lincolnton-Lincoln County Chamber of Commerce','https://lincolnchambernc.org/things-to-do/'),TOUR,W('First Baptist Church (Lincolnton, North Carolina)')],
arch='James M. McMichael',archw='Wikipedia, from the National Register form, names James M. McMichael as the architect',name2='First Baptist Church',brick='?',stars='3'),

N('first-united-methodist-church-lincolnton','First United Methodist Church','Lincolnton','nc','worship','standing',35.47211,-81.25544,'exact','open','drive','','1919–1920',
'A Methodist church with a domed entrance set across its corner on Main Street. Work began on September 15, 1919. The National Register form believes the plans were drawn by '
'C. W. Carlton for a church in Lenoir and used again here. It was dedicated in 1924, once it was free of debt.',
look='Ocher-colored brick laid in rose mortar. The corner is a vestibule under a dome, with a portico and stairs in front.',
hook='Ocher brick, rose mortar, and a dome on the corner.',
accn='At 201 East Main Street, on the corner of North Academy Street. An active congregation.',hours='?',
links=[REC('94001457'),FORM('LN0311'),W('First United Methodist Church (Lincolnton, North Carolina)')],
brick='no',bcol='buff',stars='2'),

N('first-presbyterian-church-lincolnton','First Presbyterian Church','Lincolnton','nc','worship','standing',35.47128,-81.25836,'exact','view','drive','','1917–1918',
'A twin-towered church by Charles Christian Hook of Charlotte, built by the Lincolnton brick mason Henry A. Kistler for $25,000. The cornerstone was laid on September 16, 1917, '
'and the first service held on the last Sunday of March 1918. It has been a private event hall since 2022.',
look='Dark red brick with cast stone trim, two square towers and pointed windows. The county’s report says several of the stained-glass windows seem to come from the church of 1891 that stood before it. '
'Inside, three tiers of curved pews face the pulpit like a theater.',
accn='At 114 West Main Street, just west of the courthouse square. Private event hall; seen from the sidewalk.',
links=[REC('94001455'),L('Lincoln County landmark report, 2023 (PDF)','https://lincolncountync.gov/DocumentCenter/View/21862'),W('First Presbyterian Church (Lincolnton, North Carolina)')],
arch='Charles Christian Hook',builder='Henry A. Kistler',archw='Lincoln County’s landmark report of 2023 names both',brick='yes',bcol='red',stars='2'),

N('reinhardt-building-lincolnton','Reinhardt Building','Lincolnton','nc','shop','standing',35.47220,-81.25727,'exact','view','drive','','1909',
'A tan brick block that turns its corner in a curve, facing the courthouse. Henry A. Kistler was the contractor, and the building was finished in 1909. The town’s post office was here for a time.',
look='Two stories faced with tan brick, a rounded corner, and the name and year in raised letters at the top.',
accn='At 101 West Court Square, on the north side of the courthouse square. Private business; seen from the sidewalk.',
links=[L('Lincoln County landmark report, 2015 (PDF)','https://www.lincolncountync.gov/DocumentCenter/View/18656/Reinhardt_Building_Landmark_Report_November_2015'),TOUR],
builder='Henry A. Kistler',archw='The county’s landmark report names Henry A. Kistler as the contractor',stone='REINHARDT - 1909',stonew='The county’s landmark report quotes the raised letters',
brick='no',bcol='buff',stars='2'),

N('downtown-lincolnton-commercial-district','Downtown Lincolnton','Lincolnton','nc','town','standing',35.47205,-81.25600,'site','public','walk','','about 1900–1955',
'The brick heart of Lincolnton, wrapped round its big stone courthouse. The National Register district counts 62 buildings from about 1900 to 1955 that add to it.',
look='Walk East Main Street from the square. At 119 is the old Rivoli movie theater, at 132 the Wampum general store of 1905, now stuccoed, and at 333 the Reeves Gamble Hospital of 1930. '
'The Frank Beal House of 1910 is a street over, at 204 South Academy. The rail trail runs behind the shops.',
accn='Public streets, with parking along Main Street. The city has a walking tour on its site.',
links=[REC('05001419'),TOUR,W('Lincolnton, North Carolina')],brick='?',stars='2'),

N('shadow-lawn-lincolnton','Shadow Lawn','Lincolnton','nc','house','standing',35.47019,-81.26003,'exact','view','drive','','1826',
'One of the oldest houses in Lincolnton, built in 1826 for Paul Kistler.',
look='Two stories of brick in Flemish bond, close to the street, with a cornice made of molded brick and big chimneys at the ends. The year 1826 is on the metal boxes at the top of the drainpipes.',
accn='At 301 West Main Street. A private home, seen from the sidewalk.',
links=[REC('72000971'),FORM('LN0010'),W('Shadow Lawn (Lincolnton, North Carolina)'),TOUR],brick='?',stars='2'),

N('west-main-street-historic-district-lincolnton','West Main Street houses','Lincolnton','nc','town','standing',35.47045,-81.25950,'site','public','walk','','about 1819–1941',
'Three blocks of old houses west of the courthouse, with 18 that count toward the National Register district. Several are older than the Civil War.',
look='The one to look for is the doctors’ office at 206, a tiny building of about 1850 with the front of a Greek temple. Next door, at 202, is the Michal-Butt-Brown-Pressly House, '
'from about 1819 by the National Register form and 1849 by the city’s tour. The Michal House at 222 is from about 1854, and the Rouser-Hildebrand House at 329 from about 1842.',
hook='A doctor’s office the size of a shed, dressed as a Greek temple.',
accn='Along West Main Street from the 200 block. Private homes and offices, all seen from the sidewalk.',
links=[REC('02001716'),FORM('LN0570'),W('West Main Street Historic District (Lincolnton, North Carolina)')],conf='mixed',brick='?',stars='2'),

N('ramsours-mill-battleground-lincolnton','Ramsour’s Mill battleground','Lincolnton','nc','fort','traces',35.47722,-81.26415,'exact','public','walk','','1780',
'Neighbors fought neighbors here at dawn on June 20, 1780. About 400 Patriot militia came out of the fog at a camp of more than 1,000 Loyalists on Christian Reinhardt’s farm, '
'across the creek from Jacob Ramsour’s mill. In under two hours an estimated 70 men were dead and 200 hurt, divided about evenly '
'between the two sides.',
look='The pin is on a brick enclosure, there since before 1877, where by tradition the Patriot captains Dobson and Bowman lie. Near it are a monument to Nicholas Warlick, a mass grave inside a brick wall, a millstone and '
'a rebuilt log cabin. Across the creek a crumbling stone wall may be from the mill.',
hook='A battlefield behind a school, with a walled mass grave and a millstone from the mill.',
accn='Off Jeb Seagle Drive, on and beside the grounds of Battleground Elementary School. A Revolutionary War guide says to park behind the school and to keep off the school grounds while school is in.',
th=[35.47696,-81.26595],thn='small lot on Jeb Seagle Drive',
links=[L('American Revolution tour of North Carolina','https://amrevnc.com/battle-ramsours-mill/'),L('American Battlefield Trust','https://www.battlefields.org/visit/battlefields/ramsours-mill'),
HM(231956,'The Battle of Ramsour’s Mill marker'),W('Battle of Ramsour\'s Mill')],brick='?',stars='3'),

N('eureka-manufacturing-mill-lincolnton','Eureka Manufacturing Company cotton mill','Lincolnton','nc','mill','standing',35.47217,-81.25143,'exact','view','drive','','1902–1910',
'A small mill that spun coarse yarn out of floor sweepings. W. W. Motz, a local builder, put it up between 1907 and 1910, beside an office of 1902 to 1906. Spinning had stopped by 1937. Novelty yarns were made here in the 1950s, '
'and a brewery ran in it from 2020 to 2025. It was sold in August 2025.',
look='A two-story brick center with lower wings and a three-story stair tower on the east side. The office carries painted signs, LINEBERGER BROS., COTTON and EUREKA MFG. CO; they look old but were painted in 2005.',
hook='It made yarn from what other mills swept off the floor.',
accn='At 414 East Water Street, a block south of Main Street. Private; seen from the street. Whether a business is open in it now was not confirmed.',
links=[REC('13000934'),FORM('LN0413'),W('Eureka Manufacturing Company Cotton Mill'),L('Ground News on the 2025 sale','https://ground.news/article/former-bricktree-brewery-building-sells-for-2-million')],
builder='W. W. Motz',archw='The National Register form names W. W. Motz as the builder',brick='?',stars='2'),

N('duplan-black-ox-mill-ruin-lincolnton','Black Ox mill ruin (Williams Cotton and Duplan)','Lincolnton','nc','mill','ruins',35.47355,-81.26020,'exact','view','drive','','1920–1955',
'A textile mill falling in on itself a few blocks from the courthouse. The Williams Cotton Company built it in 1920, and it grew in 1929, 1947 and 1955. Duplan, one of its many later owners, made rayon thread here from 1944 to 1957, and stocking makers '
'worked in it until about 1981. It has been empty for more than 20 years. The National Register form says the roof of the 1920 mill came down through the floors.',
look='The brick shell of the 1920 mill stands open to the sky, with bare roof timbers at its north end and trees below. Beside it is a round 100,000-gallon water tank, and to the south the wide flat roofs of the additions, the last faced in red brick in 1955.',
hook='A mill with its roof and floors in a heap inside the walls.',
accn='At 215 Bonview Avenue. Private, fenced and dangerous: look only from the street. The east wall of the 1920 mill shows from North Government Street.',
links=[L('National Register form (PDF)','https://dncr.nc.gov/nr/ln0416/open')],brick='some',bcol='red',stars='3'),

N('lincolnton-post-office-mural','Lincolnton Post Office','Lincolnton','nc','post','standing',35.47243,-81.25287,'exact','open','drive','','1937',
'A New Deal post office with its painting still on the wall. The building is from 1937. The painting, “Threshing Grain,” was made by Richard Jansen in 1938 and restored in the early 2000s; the Living New Deal gives 2004, the city 2005.',
look='The painting is in the lobby. Newer wings have been added at the back and side.',
accn='At 326 East Main Street. A working post office; lobby hours were not checked.',hours='?',
links=[L('Living New Deal: post office','https://livingnewdeal.org/projects/post-office-lincolnton-nc/'),L('Living New Deal: mural','https://livingnewdeal.org/projects/post-office-mural-lincolnton-nc/'),TOUR],
conf='mixed',brick='?',stars='2'),

N('ingleside-iron-station-nc','Ingleside','Iron Station','nc','mansion','standing',35.45335,-81.03932,'exact','view','drive','','1817',
'The mansion of Daniel M. Forney, a congressman from an iron-making family, built about 1817. The story is that he built it to win Harriet Brevard. Family legend gives the design to Benjamin Latrobe and other writers to '
'Ithiel Town, and no paper proves either. When its farm was sold for houses, the owners gave the mansion and 5.75 acres to Preservation North Carolina in 2018, and it was sold in 2021 under covenants that protect it.',
look='Two stories of brick in Flemish bond, with a porch of four Ionic columns more than 30 feet tall. The columns are brick covered with stucco. New streets now run round it.',
hook='Thirty-foot columns from 1817, standing in the middle of a new subdivision.',
accn='At 214 South Ingleside Farm Road, just south of NC 73. A private home, close to the road and seen from it.',
links=[REC('72000967'),FORM('LN0003'),L('Preservation North Carolina','https://www.presnc.org/?p=20763'),HM(156505,'Ingleside marker'),W('Ingleside (Iron Station, North Carolina)')],
conf='mixed',brick='?',stars='3'),

N('salem-union-church-lincolnton','Salem Union Church and cemetery','Lincolnton','nc','worship','standing',35.54775,-81.26495,'exact','open','drive','','1849–1915',
'One church for two faiths. Lutherans and German Reformed settlers shared this building from the start, and the National Register form calls it the only one of its kind in North Carolina still shared. '
'The brick church was built in 1849 and dedicated in 1850. A tower and pointed windows were added in 1914 and 1915.',
look='A plain brick church remade as a Gothic one, with a square corner tower and stained glass. A marble tablet on the front reads “SALEM E. L. & R. CHURCH 1815-1850-1915.” The graveyard behind has a German stone of 1792 for Antoine Hes.',
hook='Two congregations, one brick church, since 1849.',
accn='At 3410 Startown Road, about five miles north of Lincolnton. Active congregations; the graveyard is beside the church.',hours='?',
links=[REC('95001118'),FORM('LN0212'),HM(261724,'Salem church marker')],brick='?',stars='2'),

N('daniels-churches-lincolnton','Daniels Church, Lutheran and Reformed','Lincolnton','nc','worship','standing',35.51660,-81.31527,'exact','open','drive','','1774–1889',
'German settlers set this ground aside in 1774, beside their school, and Lutherans and Reformed shared the churches on it for more than a century. The Lutherans built the present brick church in 1888 and dedicated it in 1889. '
'The Reformed congregation has its own church by the graveyard, which replaced one destroyed after a lightning strike in 1936. The two still share the cemetery. The minister Andrew Loretz, whose brick house of 1793 stands on private land to the south, is buried there.',
look='The Lutheran church is the gabled brick one at the larger group of buildings, with later halls built on to it. The smaller Gothic Reformed church stands about 80 yards east, against rows of old gravestones.',
accn='At 3170 Reepsville Road, northwest of town, where Daniels Road meets it. Active congregations; both churches and the graveyard are beside the road.',hours='?',
links=[L('State highway marker essay: Daniels Church','https://dncr.nc.gov/blog/2024/01/19/daniels-church-o-67'),HM(231739,'Daniels Church marker'),
L('NC State University Libraries: Daniels Evangelical and Reformed Church','https://d.lib.ncsu.edu/collections/catalog/buchss0082'),L('State highway marker essay: Andrew Loretz','https://dncr.nc.gov/blog/2024/01/19/andrew-loretz-o-60')],
brick='?',stars='2'),

N('magnolia-grove-iron-station-nc','Magnolia Grove','Iron Station','nc','mansion','standing',35.41890,-81.17425,'site','view','drive','','about 1824',
'A tall brick plantation house built about 1824 by David Smith. It is said to have been an inn at one time.',
look='Two and a half stories of brick in Flemish bond with a molded cornice, set back in a grove of big trees with its sheds behind.',
accn='In the country southeast of Lincolnton, at a bend where two back roads meet. A private home about 100 yards from the road; look from the road, best when the leaves are down.',
links=[REC('72000968'),FORM('LN0006'),W('Magnolia Grove (Iron Station, North Carolina)')],brick='?',stars='2'),

N('mundy-house-denver-nc','Mundy House','Denver','nc','house','standing',35.54082,-81.04598,'exact','view','drive','','1850s',
'A plain frame farmhouse of the 1850s, left standing among the shops of a growing town. The Lincoln County Historical Association has owned it since 2013.',
look='A two-story wooden house one room deep, under old trees, with a log outbuilding of the 1860s in the yard.',
accn='At 4353 North NC 16 Business. Owned by the historical association; no regular hours were found, so look from the road unless there is an event.',
links=[L('Lincoln County landmark application (PDF)','https://www.lincolncountync.gov/DocumentCenter/View/18654'),HM(256065,'Mundy House marker')],
brick='no',stars='2'),

N('mount-vernon-rosenwald-school-iron-station','Mount Vernon Rosenwald School','Iron Station','nc','school','standing',35.46247,-81.17350,'site','view','drive','','1925',
'A two-room school for Black children, opened in 1925 with help from the Rosenwald Fund at a cost of about $2,500. It closed in 1960, and the Mount Vernon church next to it bought it in 1961. '
'A nonprofit formed in 2015 is restoring it as a community center, and archaeologists from UNC Charlotte have dug round it.',
look='A low schoolhouse on the church’s ground, with a gabled wing at the front. How far the repairs have got was not confirmed.',
accn='At 454 Mount Vernon Church Road, beside the church. Owned by Mount Vernon Missionary Baptist Church; seen from the road.',
links=[L('UNC Charlotte','https://features.charlotte.edu/?p=9140'),L('Preservation North Carolina','https://www.presnc.org/news/digging-for-history-graduate-students-conduct-archeological-dig-at-mount-vernon-rosenwald-school/')],brick='?',stars='2'),

N('lost-cove-ghost-town-nc','Lost Cove','Burnsville','nc','town','ruins',36.06940,-82.39980,'area','public','hike','','about 1860–1957',
'A railroad and logging settlement that no road ever reached, high above a bend of the Nolichucky River gorge. About 100 people lived here at its height, in 13 to 15 houses, with two sawmills and a church that was also the school. '
'After passenger trains stopped calling, the families left. Our State says the last went on New Year’s Day 1958; Wikipedia says 1957. Fires in 2007 burned most of the empty houses.',
look='In the woods: one house still fairly whole, chimneys, stone walls, the steps of the church, a cemetery and a rusting 1938 pickup.',
hook='A village with no road in, left to the woods since the 1950s.',
accn='Reached on foot only, on the Devil’s Creek and Lost Cove trails in the Flat Top Mountain area of Pisgah National Forest. The Forest Service says some of the buildings and the cemetery can be reached. The ground is a patchwork: the Southern Appalachian Highlands Conservancy passed 95 acres of the cove to the '
'Forest Service in 2017 and bought 56 more in 2025, public-land maps still show the heart of it as the conservancy’s, and a few tracts are private. Stay on the trail and take nothing. The railroad along the river is active and is not a way in.',
links=[L('Forest Service: Flat Top Mountain area','https://fs.usda.gov/r08/northcarolina/recreation/flat-top-mountain-area'),L('Southern Appalachian Highlands Conservancy','https://appalachian.org/?p=29483'),
L('Our State','https://www.ourstate.com/lost-cove'),W('Lost Cove, North Carolina')],conf='mixed',brick='?',stars='3'),

N('sligo-furnace-ruins-mo','Sligo furnace and company store','Sligo','mo','furnace','ruins',37.77450,-91.37510,'site','view','drive','','1881–1921',
'What is left of an iron town in the Missouri woods. The Sligo furnace ran from about 1881 to 1921, and most of the town was pulled down afterward. The Salem chamber of commerce’s driving tour says pieces of the company store and the furnace '
'can still be seen in the field.',
look='From the road, a lone small building with a dark red roof stands in a cow pasture, with bare gray humps of ground near it that look like slag. Which of the two it belonged to was not confirmed.',
accn='At Sligo, on Route TT in Dent County. The field is private pasture with cattle in it: look from the public road only.',
links=[L('Salem Area Chamber auto tour (PDF)','https://cms5.revize.com/revize/salemmo/Chamber/visitors/auto%20tours/forests10.pdf'),W('Sligo, Missouri')],brick='?',stars='2'),
]

PIN_NOTES={
'rock-springs-camp-meeting-ground-denver-nc':'On the dark roof of the arbor in the middle of the rings of tents.',
'tuckers-grove-camp-meeting-ground-nc':'On the pyramid roof of the arbor in the middle of the square.',
'reinhardt-craig-kiln-vale-nc':'On the long shed roof at the south end of the group, where the form puts the kiln.',
'graham-round-barn-iron-station-nc':'On the round roof, plain on the satellite picture.',
'laboratory-mill-lincolnton':'On the mill roof, beside its tower.',
'machpelah-church-cemetery-nc':'On the church roof. The walled graveyard shows to the northeast.',
'pleasant-retreat-academy-lincolnton':'On the building on the northwest corner of East Pine and North Academy Streets.',
'emmanuel-lutheran-church-lincolnton':'On the church roof.',
'old-white-church-cemetery-lincolnton':'On the lawn of graves on East Church Street.',
'old-methodist-church-cemetery-lincolnton':'On the paved cross in the graveyard.',
'st-lukes-episcopal-church-lincolnton':'On the church roof, partly under trees.',
'emanuel-reformed-church-lincolnton':'On the church roof.',
'lincoln-cultural-center-lincolnton':'Just in front of the dome.',
'first-united-methodist-church-lincolnton':'On the church, behind the round corner porch.',
'first-presbyterian-church-lincolnton':'On the church roof.',
'reinhardt-building-lincolnton':'On the building at the corner north of the square.',
'downtown-lincolnton-commercial-district':'On East Main Street, a short walk from the square.',
'shadow-lawn-lincolnton':'On the house with end chimneys beside West Main Street.',
'west-main-street-historic-district-lincolnton':'In the 200 block of West Main Street.',
'ramsours-mill-battleground-lincolnton':'The position of the marker at the captains’ grave; the enclosure is under trees on the satellite picture.',
'eureka-manufacturing-mill-lincolnton':'On the mill roof.',
'duplan-black-ox-mill-ruin-lincolnton':'On the roofless 1920 mill.',
'lincolnton-post-office-mural':'On the post office roof.',
'ingleside-iron-station-nc':'On the house. The National Register position is about 1,200 yards north and is wrong.',
'salem-union-church-lincolnton':'On the church roof.',
'daniels-churches-lincolnton':'On the older gabled part of the Lutheran church.',
'magnolia-grove-iron-station-nc':'On the largest roof in the grove north of the road junction the form names. The house itself was not confirmed from a second source.',
'mundy-house-denver-nc':'On the house, half hidden by trees.',
'mount-vernon-rosenwald-school-iron-station':'On the northern of two buildings at the address, whose plan, with a gabled front wing, suits a two-room Rosenwald school. The other may be the church.',
'lost-cove-ghost-town-nc':'In the clearing up the hollow where the government map of 1939 draws the houses. Nothing shows through the trees today.',
'sligo-furnace-ruins-mo':'On the lone building in the pasture east of the road.',
}
