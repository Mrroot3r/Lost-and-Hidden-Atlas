#!/usr/bin/env python3
# Blair County, Pennsylvania (Hollidaysburg, Altoona, Sinking Valley, Canoe Creek, Williamsburg, Roaring Spring and the
# Allegheny Front), batch pa_htmc, December 27, 2026. Sources: SAH Archipedia (Buildings of Pennsylvania), National Park
# Service records and pages, the Altoona Mirror, Spotlight PA, The Allegheny Front, the pages of Fort Roberdeau, the
# cathedral, the Mishler Theatre, the Railroaders Memorial Museum, Hollidaysburg borough, the National Speleological
# Society, DCNR and Rails to Trails of Central Pennsylvania, Wikipedia, Waymarking and local history blogs. The state holds
# the Register forms of this county only as "not yet digitized". Every pin was looked at on Pennsylvania's leaf-off aerial of 2021 to 2023.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def SAH(n): return L('SAH Archipedia','https://sah-archipedia.org/node/%d'%n)

BATCH={'key':'pa_htmc','label':'Pennsylvania: Blair County','added':'2026-12-27 15:34'}

PLACES=[
N('glen-white-coke-ovens','Glen White coke ovens','Altoona','pac','industry','ruins',40.50118,-78.51237,'exact','view','drive','','c.1880–1930s',
'A row of 98 beehive ovens that baked coal into coke, about a mile and a half up the road from the Horseshoe Curve. The first record found of them is '
'a state report of 1880 and 1881, which counts 80 ovens and 32,402 tons of coke for the year; other accounts put the start in the 1890s or about 1901. The Glen White Coal and Lumber Company of '
'Baltimore ran the works and built a town of nearly 200 people here. In 1919 it employed 138 men and 25 boys under 16. The ovens were cold by '
'the 1930s, the mines closed in the 1940s, and the Altoona Water Authority bought the town and gave everyone a year to leave.',
look='A long bank of stone and brick at the foot of the ridge, just across Glenwhite Run, with arched mouths three or four feet wide and a smoke '
'hole in the top of each oven. On the bare-ground elevation survey they show as a string of beads more than 1,000 feet long. Trees grow through the masonry and are pushing the fronts apart. In 2026 volunteers were organizing to '
'cut the trees and steady the walls.',
accn='The land belongs to the Altoona Water Authority. Look from Glen White Road in winter, when the ovens show on the right as you climb from Horseshoe Curve. Visitors have reported a No Trespassing '
'gate nearby. A trail to the ovens was planned in 2026: ask the water authority or the Blair County Historical Society whether it is open.',
links=[L('Altoona Mirror, February 2026','https://www.altoonamirror.com/news/local-news/2026/02/glenwhite-coke-ovens-volunteers-sought-help-stabilize/'),
L('The Allegheny Front','https://www.alleghenyfront.org/blair-county-horseshoe-curve-glen-white-coke-ovens/'),
L('Coal and Coke blog, 2014','https://coalandcoke.blogspot.com/2014/07/glen-white-coke-works.html'),
L('Waymarking','https://www.waymarking.com/waymarks/WM14YRX_Glen_White_Coke_Ovens_Gallitzin_Pennsylvania')],
conf='mixed',brick='?',stars='3'),

N('blair-limestone-kilns-canoe-creek','Blair Limestone Company kilns','Canoe Creek','pac','industry','ruins',40.48998,-78.28082,'exact','public','walk','','early 1900s–c.1916',
'Six great lime kilns in the woods of Canoe Creek State Park. The Blair Limestone Company, a subsidiary of the Jones and Laughlin steel company, burned '
'limestone here in the first years of the 1900s and stopped about 1916.',
look='A wall of six kilns in one row, nearly 200 feet long and 30 feet high, with the round shafts open on top. It has been '
'restored. Elsewhere in the park are the Hartman kilns, where a concrete engine house and the footings of a trestle are crumbling in the trees.',
accn='State park land, free to visit. From the lot at the end of Marsh Road it is about a third of a mile on the Limestone Trail. The old mine entrance is '
'barricaded.',
links=[L('Pennsylvania DCNR, park history','https://www.pa.gov/agencies/dcnr/recreation/where-to-go/state-parks/find-a-park/canoe-creek-state-park/history'),
L('Uncovering PA','https://uncoveringpa.com/limestone-loop-canoe-creek-state-park'),L('Coal and Coke blog, 2019','https://coalandcoke.blogspot.com/2019/08'),W('Canoe Creek State Park')],
th=[40.48642,-78.28358],thn='State park lot at the end of Marsh Road',brick='?',stars='4'),

N('canoe-creek-bat-church','The bat church (Frank Felbaum Bat Sanctuary)','Canoe Creek','pac','worship','standing',40.4771,-78.2914,'area','view','drive','','by 1873',
'A country church of the United Brethren, built before 1873, that closed and gained a colony of little brown bats. '
'A state conservation fund bought it for them in 1993. More than 20,000 roosted here in summer, once the largest colony in '
'Pennsylvania, and in 2000 it became the first building known to hold a nursery of the endangered Indiana bat. White-nose '
'disease then killed most of them: about 200 were left in 2019.',
look='A former church by the road that now serves as a bat house. On summer evenings the bats come out at dusk.',
accn='On Turkey Valley Road about a mile from US 22, near the entrance of Canoe Creek State Park. The building is a wildlife sanctuary and is not entered. '
'The park holds free bat watches and bat counts on the lawn on some summer evenings; call the park office to join one.',
links=[W('Canoe Creek State Park'),L('WPSU, bat count of July 2026','https://radio.wpsu.org/community-calendar/event/bat-count-help-needed-21-06-2026-21-59-04'),
L('Lycoming College, closed churches of Blair County','https://umarch.lycoming.edu/closed_churches/blair.htm'),
L('Trilobite Dynamite blog, 2019','https://trilobitedynamite.blogspot.com/2019/07/canoe-creek-bats.html')],
brick='?',stars='3'),

N('eight-square-chapel-williamsburg','Eight Square Chapel','Williamsburg','pac','worship','standing',40.44460,-78.25579,'exact','view','drive','','not known',
'An eight-sided brick building on Lower Piney Creek Road, listed by a survey of round and octagon buildings as the Eight Square Chapel and used for storage when it was checked in '
'2006. A local paper has written of an eight-sided schoolhouse in the same township, Woodbury, which may be this one; the date it was built was not found.',
look='Brick walls in an octagon under a roof that rises from eight sides to a louvered cupola. The aerial shows the faceted roof close beside the road.',
accn='Private property beside the road. Look from Lower Piney Creek Road only.',
links=[L('Round barn and octagon list, Pennsylvania','https://www.dalejtravis.com/rblist/rbpa.htm'),
L('Morrisons Cove Herald, 2023 (subscription)','https://mcheraldonline.com/story/2023/06/01/life/eight-sided-school-the-many-sides-to-a-historical-schoolhouse/14522.html')],
conf='mixed',brick='?',stars='3'),

N('blair-county-prison-hollidaysburg','Blair County Prison','Hollidaysburg','pac','jail','standing',40.42804,-78.39174,'exact','view','walk','','1868–1869',
'A stone castle of a jail by Edward Haviland, whose father John Haviland designed Eastern State Penitentiary in Philadelphia. The plan is a small '
'version of that famous prison. It is still the county jail: built for about 100 beds, it held some 340 people in 2026, when the county was buying land for a replacement.',
look='A three-story central watchtower and many-sided bays in stone, in the Gothic castle style. Plainer '
'wings were added at the back and side in 1983 and later.',
accn='At Mulberry and Union Streets. A working jail: look from the sidewalk.',
links=[SAH(17194),L('Spotlight PA, July 2026','https://www.spotlightpa.org/statecollege/2026/07/blair-county-prison-lawsuits-pennsylvania-justice-system/'),
L('Altoona Mirror, August 2026','https://www.altoonamirror.com/news/local-news/2026/08/blair-prison-land-purchase-10k-deposit-placed/')],
arch='Edward Haviland',archw='SAH Archipedia names Edward Haviland as architect.',brick='no',bcol='none',stars='3'),

N('blair-county-courthouse','Blair County Courthouse','Hollidaysburg','pac','gov','standing',40.43034,-78.39250,'exact','view','walk','','1875–1876',
'The county courthouse of 1875 and 1876, by David S. Gendell of Philadelphia, enlarged in 1906 by William Lewis Plack. A plain west wing followed in 1981.',
look='A Gothic front in smooth stone, with a clock tower and stone spire between two square towers under mansard roofs. '
'Inside, one courtroom has open wood rafters and the main one has arched stained glass, murals and painted marble pilasters.',
accn='423 Allegheny Street. A working courthouse: look from the street, or go in on county business. Visiting hours were not found.',
links=[SAH(17172),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/76001606'),W('Blair County Courthouse')],
arch='David S. Gendell; William Lewis Plack',archw='The National Register record and SAH Archipedia name David S. Gendell; SAH gives the 1906 addition to William Lewis Plack.',
brick='no',bcol='none',stars='3'),

N('jack-house-hollidaysburg','Jack House (Sill House)','Hollidaysburg','pac','mansion','standing',40.43268,-78.40191,'exact','view','drive','','1856–1860',
'An Italian villa of 22 rooms finished on the eve of the Civil War and tied by tradition to the Underground Railroad. '
'A brick room under the carriage house is reached by a tunnel from the riverbank, and an arrow inlaid in the house floor points toward Canada. '
'It was a school of theology for about thirty years and was restored after 1996.',
look='Walls of slate block two feet thick, a glazed lookout on the roof, and four round bull\'s-eye windows fitted with rests for guns.',
accn='1111 North Juniata Street. Private property: look from the street. The tunnel and the rooms are not open.',
links=[SAH(17197)],brick='no',bcol='none',stars='3'),

N('hollidaysburg-national-bank','Hollidaysburg National Bank','Hollidaysburg','pac','bank','standing',40.42915,-78.39384,'exact','view','walk','','1903',
'An early work of Price and McLanahan of Philadelphia and only their second job together. It came from close to home: McLanahan\'s father opened the bank.',
look='Warm red and orange brick set with Mercer\'s Moravian tiles, under a tiled gable. The entrance is recessed behind columns and metal grilles, and the capitals inside are carved with owls and other animals.',
accn='312 Allegheny Street, in the old downtown. Look from the sidewalk.',
links=[SAH(17196)],arch='Price and McLanahan',archw='SAH Archipedia names Price and McLanahan of Philadelphia.',brick='yes',bcol='red',stars='3'),

N('chimney-rocks-hollidaysburg','Chimney Rocks and the lime kiln','Hollidaysburg','pac','rock','standing',40.42063,-78.38590,'site','public','walk','','quarried from 1910',
'Limestone pillars on the ridge above Hollidaysburg, with a wide view over the town. Howard Manning\'s Chimney Rocks Limestone Company quarried the hill from 1910. The '
'borough bought the land in 1994 and made it a park, and the rocks are on the National Register.',
look='Gray stone chimneys on the cliff edge, one of them about 20 feet tall, with two overlooks. The quarry company\'s lime kiln stands by the entrance road.',
accn='143 Clapper Lane. A borough park, free, open dawn to dusk, with parking and trails.',
links=[L('Hollidaysburg borough','https://www.hollidaysburgpa.org/parks-gardens/chimney-rocks-park/'),L('Uncovering PA','https://uncoveringpa.com/chimney-rocks-hollidaysburg'),
L('Waymarking, the lime kiln','https://www.waymarking.com/waymarks/WM15BP4')],
th=[40.418589,-78.387364],thn='Chimney Rocks Park main lot',brick='?',stars='3'),

N('hollidaysburg-state-hospital','Hollidaysburg State Hospital, old administration building','Hollidaysburg','pac','inst','standing',40.4437,-78.4153,'area','view','drive','','1904–1906',
'The county\'s hospital for the insane, begun in 1904 and designed by a Mr. Plack of Philadelphia. The contract was for $129,000. The state took it over '
'in 1938 and renamed it Hollidaysburg State Hospital in 1941. It held 730 patients in 1957 and closed in 1976. The grounds became a state veterans\' home.',
look='One history of the hospital says the original red brick building survives as the Old Administration Building and is used by the band of the 28th Infantry Division. '
'Which of the buildings on the hill it is was not settled.',
accn='The grounds of the Hollidaysburg Veterans\' Home, a state nursing home for veterans. Look from the public road; ask at the home before going in.',
links=[L('Asylum Projects','https://asylumprojects.org/index.php/Blair_County_Almshouse'),
L('Twentieth Century History of Altoona and Blair County, part 29','https://ldsgenealogy.com/PA/books/Twentieth-century-history-of-Altoona-and-Blair-County-Pennsylvania-and-representative-citizens-part-29.htm')],
conf='mixed',arch='William Lewis Plack',builder='P. W. Finn',
archw='The county history names Mr. Plack of Philadelphia as architect and P. W. Finn as contractor; SAH Archipedia gives the Philadelphia architect William Lewis Plack the county\'s courthouse addition of 1906.',
brick='yes',bcol='red',stars='2'),

N('muleshoe-curve-arch','Muleshoe Curve arch, New Portage Railroad','Duncansville','pac','rail','standing',40.43504,-78.51992,'exact','public','walk','','1850s; arch 1902',
'The little known cousin of the Horseshoe Curve, 4 miles north. It belongs to the New Portage Railroad, built by the state in the 1850s and closed almost at once. '
'The Pennsylvania Railroad reopened it in 1904, and it was abandoned in 1981. The grade is now a trail.',
look='A stone arch of 1902, with a span of about 51 feet, that carries the old railroad over the old road up the mountain. Culverts and traces of the '
'first Portage Railroad\'s inclines lie near the trail.',
accn='On State Game Land 198, on the 6 to 10 Trail of the Allegheny Portage Railroad National Historic Site. Free, open sunrise to sunset; wear orange in hunting season. The lower trailhead is on '
'Dry Run Road near Duncansville. Bicycles are allowed on the lower part only; the way up to the visitor center is a steep walk.',
links=[W('Muleshoe Curve'),W('New Portage Branch'),L('Waymarking','https://www.waymarking.com/waymarks/WM14P5V')],
brick='?',stars='3'),

N('bennington-ghost-town','Bennington, the ghost town and its cemetery','Gallitzin','pac','town','traces',40.48134,-78.52259,'exact','ask','drive','cemeteries','1846–mid-1900s',
'A mountain town that began in 1846 as shanties for the men who dug the Gallitzin tunnels, and went on to make iron and coke. The Cambria Iron Company ran 100 coke ovens '
'here in the 1870s and 1880s and built 95 houses. In winter the only way in was by train. On February 18, 1947, the express Red Arrow left the rails on the Bennington Curve below the town. One account counts 24 dead and 131 hurt.',
look='A clearing in the woods with old gravestones around a tall white cross, above the four-track main line. Two bloggers in 2014 found one block of ruined coke ovens and scraps of the mines nearby.',
accn='By a rough forest road along the tracks, best with high clearance, and then a short walk uphill. Stay off the railroad, which is busy. The cemetery is not on mapped public land and its owner was not found, so ask locally in Gallitzin before you go.',
links=[L('Discover PA blog','https://discoverypa.blogspot.com/2014/07/ghost-town-of-bennington.html'),L('Coal and Coke blog, 2014','https://coalandcoke.blogspot.com/2014/07/bennington-shaft-and-coke-works.html'),
L('Waymarking, Bennington Cemetery','https://www.waymarking.com/waymarks/WM8EWT_Bennington_Cemetery_Blair_County_PA'),L('Coal Camp USA','https://coalcampusa.com/westpa/mountain/bennington-pa/bennington-pa.htm')],
conf='mixed',brick='?',stars='3'),

N('mishler-theatre-altoona','Mishler Theatre','Altoona','pac','theatre','standing',40.51635,-78.40205,'exact','open','walk','','1905–1907',
'Isaac C. Mishler\'s playhouse opened on February 15, 1906. Nine months later a fire next door gutted it, and it was rebuilt to open again in 1907. It '
'was saved from the wreckers in 1965 and opened again in 1969.',
look='A rich front by Albert E. Westover on a limestone ground floor, with figures of the muses and statues of Terpsichore, for dance, and Melpomene, for tragedy. The hall seats about 910.',
accn='1208 12th Avenue. Go in for a show or at the box office.',
hours='Box office Mon to Fri 10–4; open for shows',
links=[L('Mishler Theatre','https://mishlertheatre.org/mishler-theatre/'),SAH(17174),W('Mishler Theatre')],
arch='Albert E. Westover',archw='SAH Archipedia and Wikipedia name Albert E. Westover as architect.',brick='?',stars='3'),

N('jaffa-shrine-altoona','Jaffa Shrine','Altoona','pac','lodge','standing',40.50699,-78.40943,'exact','view','drive','','1928–1930',
'The Shriners\' hall of Altoona, a make-believe desert fortress opened on September 25, 1930, with a hall for 3,400 people. The '
'architects were Frank A. Hersh and Frederic James Shollar. It went on the National Register in 2025.',
look='Golden brick in diamond patterns, round corner towers with tall domes, and a giant curved sword, a scimitar, over the entrance.',
accn='Broad Avenue at 22nd Street. The Shriners\' own building, open for shows and events. Look from the street at other times.',
links=[SAH(17179),W('Jaffa Shrine Center')],arch='Hersh and Shollar',archw='SAH Archipedia names Frank A. Hersh and Frederic James Shollar.',
brick='no',bcol='buff',stars='3'),

N('cathedral-blessed-sacrament-altoona','Cathedral of the Blessed Sacrament','Altoona','pac','worship','standing',40.51576,-78.40408,'exact','open','walk','','1924–1931; finished 1960',
'The great domed church over downtown Altoona. Ground was broken on September 17, 1924, and the cornerstone laid on May 30, 1926. Work stopped in 1929, and the '
'building opened unfinished on September 7, 1931. The inside was completed only in 1959 and 1960.',
look='Indiana limestone in the form of a cross, with an Ionic portico and a dome over the center.',
accn='One Cathedral Square. Open for Mass.',
hours='Mass Mon to Sat noon; Sat 5 PM; Sun 8, 10 AM and 5 PM',
links=[L('Cathedral, history','https://altoonacathedral.org/history/'),SAH(17178),W('Cathedral of the Blessed Sacrament (Altoona, Pennsylvania)')],
arch='George I. Lovatt Sr.; Alfred Reid',archw='SAH Archipedia names George I. Lovatt Sr. as architect and Alfred Reid of Pittsburgh for the interior of 1959 and 1960.',
brick='no',bcol='none',stars='3'),

N('altoona-first-united-presbyterian','Altoona Alliance Church (First United Presbyterian)','Altoona','pac','worship','standing',40.51767,-78.40236,'exact','view','walk','','1897–1898',
'Built for the First United Presbyterian congregation in 1897 and 1898 by the architect William J. East, with an addition of 1926 by George Espie Savage. It is now the Altoona Alliance Church.',
look='Heavy Romanesque stonework in Scalp Level sandstone, gathered under a big square tower that rises about 90 feet to a pyramid roof. The glass is by the Rudy Brothers.',
accn='1314 12th Street. Look from the street, or go in for a service.',
links=[SAH(17175)],arch='William J. East; George Espie Savage',archw='SAH Archipedia: William J. East, 1897 to 1898; addition by George Espie Savage, 1926.',
brick='no',bcol='none',stars='2'),

N('st-lukes-episcopal-altoona','St. Luke\'s Episcopal Church','Altoona','pac','worship','standing',40.51297,-78.39878,'exact','view','walk','','1881–1882',
'A small stone church designed by Frederick Clarke Withers, who drew the ash pews and the screen behind the altar too. The parish house of 1915 to 1917 is by Julian Millard.',
look='Rough Ohio sandstone, close to the street among the parking lots east of the tracks.',
accn='806 13th Street. Look from the street, or go in for a service.',
links=[SAH(17201)],arch='Frederick Clarke Withers; Julian Millard',archw='SAH Archipedia: Frederick Clarke Withers for the church, Julian Millard for the parish house.',
brick='no',bcol='none',stars='2'),

N('our-lady-of-mount-carmel-altoona','Our Lady of Mount Carmel Church','Altoona','pac','worship','standing',40.51457,-78.39725,'exact','view','walk','','1912–1923',
'The parish had this church designed in 1912 by David George Puderbaugh, his first work in the city. The bishop, worried about '
'debt, stopped the job when only the basement was built. The rest went up in 1922 and 1923.',
look='Rough brownstone made into a Florentine basilica. The ornate inside dates from 1953 and was restored in 2006.',
accn='806 11th Street. Look from the street, or go in for Mass.',
links=[SAH(17200)],arch='David George Puderbaugh',archw='SAH Archipedia names David George Puderbaugh.',brick='no',bcol='none',stars='2'),

N('prr-master-mechanics-building-altoona','Master Mechanics Building, Railroaders Memorial Museum','Altoona','pac','rail','standing',40.51386,-78.39914,'exact','open','walk','','1882',
'One of three buildings left of the Pennsylvania Railroad\'s works of 1882. It has housed the Railroaders Memorial Museum since 1998.',
look='A long red brick building with stepped brick cornices and low arches over the windows. A modern roundhouse with a turntable and old rolling stock stands beside it, along the main line.',
accn='1200 9th Avenue, with its own parking lot. Entry fee.',
hours='Daily 9–4 (check the season with the museum)',
links=[L('Railroaders Memorial Museum','https://railroadcity.org/planyourvisit'),SAH(17199)],brick='yes',bcol='red',stars='3'),

N('fort-roberdeau-sinking-valley','Fort Roberdeau, the Lead Mine Fort','Sinking Valley','pac','fort','standing',40.58276,-78.27373,'exact','open','drive','forts','1778; rebuilt 1975–1976',
'In 1778 General Daniel Roberdeau built a stockade here to guard the mining of lead. The garrison left in '
'1780 by one account and 1782 by another. The site was dug in the 1930s, and the fort you see is a reconstruction of 1975 and 1976.',
look='A square stockade with pointed corner bastions, its logs laid flat between posts instead of standing on end, and six '
'cabins inside. A bank barn of 1858 or 1859 and a farmhouse share the 47 acres, which have trails.',
accn='383 Fort Roberdeau Road. A Blair County park: the outside of the fort can be seen at any time, and the inside is by paid entry in season.',
hours='May 1 to Oct 31: Mon to Sat 10–4, Sun 1–4; last tour 3:30',
links=[L('Fort Roberdeau','https://fortroberdeau.org/tours/'),SAH(17189),W('Fort Roberdeau')],
conf='mixed',th=[40.58205,-78.27433],thn='Visitor lot below the barn',arch='N. Grant Nicklas',archw='SAH Archipedia names N. Grant Nicklas for the reconstruction of 1975 to 1976.',
brick='no',bcol='none',stars='3'),

N('tytoona-cave','Tytoona Cave','Sinking Valley','pac','rock','standing',40.60173,-78.21784,'site','permit','walk','','described 1788',
'A cave in a sinkhole where a buried stream crosses an underground hall. The Columbian Magazine described it in 1788. It was tried twice as a show cave, in 1947 and as Indian '
'River Caverns in 1972, until the floods of Hurricane Agnes wrecked the works. Beams from that venture are still jammed inside. The National Speleological Society has owned it since 1997.',
look='A wide limestone mouth at the bottom of a wooded sink, with about 1,000 feet of walking passage along the stream to a pool that closes the way. The water comes out again at Arch Spring, on private land.',
accn='A cave preserve of the National Speleological Society. A free permit from the society\'s website is needed, and the hours are 6 AM to 9 PM. Room for six to eight cars beside Morrow Road. The '
'cave floods, and a diver died in the pool in 1988: go no farther than the walking passage.',
links=[L('National Speleological Society preserve','https://caves.org/preserve/tytoona-cave-nature-preserve/'),W('Tytoona Cave')],
th=[40.602186,-78.217215],thn='Roadside parking on Morrow Road',brick='no',bcol='none',stars='3'),

N('isett-farm-arch-spring','Isett house and store, Arch Spring Farm','Arch Spring','pac','house','standing',40.60739,-78.20268,'site','view','drive','','1799–1805',
'What is left of the milling village of Jacob Isett in Sinking Valley: a limestone store of 1799 and a big stone house of 1805. The mills and the workers\' houses are gone.',
look='The house is seven windows wide, and its datestone names Jacob\'s wife Elenor. The store is across the road. Farm buildings of about 1870 still have their weigh scales.',
accn='On Kettle Road (PA 1013) at Arch Spring. A private farm: look from the road.',
links=[SAH(17190),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/97000290'),W('Jacob Isett House and Store')],
brick='no',bcol='none',stars='2'),

N('sinking-valley-presbyterian','Sinking Valley (Arch Spring) Presbyterian Church','Arch Spring','pac','worship','standing',40.61029,-78.19752,'exact','view','drive','','1885',
'A country church of 1885 with its worship room upstairs, meant to call to mind the Upper Room of the Last Supper. It seats about 300, and an old burying ground lies on three sides.',
look='A first floor of uneven stone, red brick above, diamond shingles, clipped gables on the dormers and a squat corner tower.',
accn='At Kettle Road (PA 1013) and Church Hill Road, with a gravel lot across the road. Look from the road, or go in for a service.',
links=[SAH(17191)],th=[40.61080,-78.19740],thn='Church lot across the road',brick='some',bcol='red',stars='2'),

N('st-johns-lutheran-culp','St. John\'s Lutheran, the Brick Church','Culp','pac','worship','standing',40.59440,-78.25032,'exact','view','drive','','1892',
'The Brick Church of Sinking Valley, built in 1892 for a Lutheran congregation and on the National Register since 1978.',
look='Red brick under crossed gables, with a tall steeple and stained glass in many small panes, alone among the fields with its cemetery.',
accn='On the valley road at Culp. Look from the road, or go in for a service.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/78002350'),W('St. John\'s Evangelical Lutheran Church (Culp, Pennsylvania)')],
brick='yes',bcol='red',stars='2'),

N('birmingham-bridge-tyrone','Birmingham Bridge','Birmingham','pac','bridge','standing',40.64911,-78.19894,'exact','public','drive','','1898',
'A metal truss bridge of 1898 by the Pennsylvania Bridge Company over the Little Juniata River, on the line between Blair and Huntingdon Counties. It was rebuilt in 2004 and is the only road to two houses.',
look='A single through truss of 137 feet, of the Pratt type, with a wood plank deck.',
accn='On Irish Flats Road, just off PA 350. A public road with a low weight limit; the road beyond serves only those houses.',
links=[W('Birmingham Bridge (Birmingham, Pennsylvania)'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/90000400')],
builder='Pennsylvania Bridge Company',archw='Wikipedia names the Pennsylvania Bridge Company as builder.',brick='no',bcol='none',stars='2'),

N('carlim-ghost-town-lower-trail','Carlim, a lost limestone town, and the canal beside it','Williamsburg','pac','town','ruins',40.48702,-78.16973,'area','public','walk','canal','c.1912; canal 1830s',
'A company town of the limestone quarries on the Frankstown Branch of the Juniata, now in the woods beside the Lower Trail. The Park Service says its '
'remains are clearly visible from the trail. The trail follows the railroad that served the quarries, and before it the Pennsylvania Canal of the 1830s.',
look='House foundations, a small concrete house said to have been a quarry office, and concrete works that a visitor dated to 1912 and 1913, on both sides of the trail. Quarry cuts are in the hill above. '
'Between here and Mount Etna there are canal locks in the trees, one with its iron hardware still in the walls.',
accn='See it from the Lower Trail, which Rails to Trails of Central Pennsylvania keeps free and open all year. Who owns the woods beside it is not known, so stay on the trail and leave the camp beside it alone. Park at the Cove Dale Station trailhead, 419 Overlook Drive. Part of the trail farther along was closed for bridge repair in 2026.',
links=[L('National Park Service, Mt. Etna Furnace','https://www.nps.gov/alpo/learn/historyculture/mtetna.htm'),L('Rails to Trails of Central Pennsylvania','https://www.rttcpa.org/lower.shtml'),
L('TrailLink, visitors\' reports','https://www.traillink.com/trail/lower-trail/'),L('Coal and Coke blog, 2014','https://coalandcoke.blogspot.com/2014/05/along-lower-trail-blair-and-huntington.html')],
conf='mixed',th=[40.48699,-78.17014],thn='Cove Dale Station trailhead',brick='?',stars='3'),

N('royer-mansion-williamsburg','Daniel Royer House (Royer Mansion)','Royer','pac','mansion','standing',40.42352,-78.26994,'exact','open','drive','','c.1815',
'The ironmaster\'s house of the Springfield iron plantation, begun in 1814. Histories date it to about 1815; a newspaper of 2025 says 1790. The state meant '
'to pull it down for a fish hatchery in 1967. It was saved, and the Blair County Historical Society owns it. Springfield Furnace stood across the road.',
look='A stone house with a log wing covered in boards and a porch of two stories, close beside the highway.',
accn='59 Piney Creek Crossing Road (PA 866), at Royer. Open for a week of Christmas tours; at other times look from the road, since people live there.',
hours='One week in December, 11–5 (2025)',
links=[SAH(17193),L('Altoona Mirror, December 2025','https://www.altoonamirror.com/news/local-news/2025/12/history-aglow-royer-mansion-in-morrisons-cove-open-for-annual-christmas-tours'),W('Daniel Royer House')],
conf='mixed',brick='no',bcol='none',stars='2'),

N('roaring-spring-blank-book-company','Roaring Spring Blank Book Company and the Big Spring','Roaring Spring','pac','industry','standing',40.33432,-78.40240,'site','view','walk','','1886–1914',
'A paper town built round a spring. Paper was made here from the 1860s, and the Blank Book Company, begun in 1886, still makes notebooks in the mill it put up in 1888. The spring gives '
'about eight million gallons a day, and a gristmill used it from at least the 1760s.',
look='Three stories of blue limestone with round corner towers cut like a castle\'s, and brick additions up to 1914 behind. Across the street the spring fills a pond with a fountain, in a small park.',
accn='740 Spang Street. A working factory: look from the street. The pond and park across from it are open ground.',
links=[SAH(17195),L('Interesting Pennsylvania','https://www.interestingpennsylvania.com/2018/02/historic-borough-of-roaring-spring.html'),W('Roaring Spring Historic District')],
brick='?',stars='3'),

N('roaring-spring-station','Roaring Spring railroad station','Roaring Spring','pac','rail','standing',40.33354,-78.40295,'exact','view','walk','stations','c.1905–1906',
'The Pennsylvania Railroad station of 1905 or 1906, said to be the last old station left in Blair County. The Roaring Spring Historical Society keeps it.',
look='A small depot beside the track, with a Pennsylvania Railroad locomotive of 1942 parked nearby.',
accn='500 Main Street, next to the spring and the paper mill. Look from outside; opening times were not found.',
links=[L('Pennsylvania railroad stations, Blair County','https://www.west2k.com/pastations/blair.shtml'),L('Interesting Pennsylvania','https://www.interestingpennsylvania.com/2018/02/historic-borough-of-roaring-spring.html')],
brick='?',stars='2'),

N('dick-schoolhouse-roaring-spring','Dick Schoolhouse','Taylor Township','pac','school','standing',40.31926,-78.40752,'exact','view','drive','','1830s',
'A one-room stone school of the 1830s. Classes ended in the 1860s. The Blair County Historical Society has owned it since 1920 and in 2024 was looking for someone to take it on.',
look='A tiny gabled building of limestone fieldstone in the fork of two roads. The mortar inside was crumbling in 2021.',
accn='On Dick Schoolhouse Road at PA 867, south of Roaring Spring. Look from the road. The ground is wet and there is hardly anywhere to park.',
links=[L('Altoona Mirror, November 2021','https://www.altoonamirror.com/news/local-news/2021/11/class-in-session/'),L('Taylor Township, history','https://taylortownshipblaircounty.gov/history')],
brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
'glen-white-coke-ovens':'On the middle of the row of ovens, which shows on bare-ground elevation data as a line of small pits about 1,100 feet long north of the road.',
'blair-limestone-kilns-canoe-creek':'On the six open kiln shafts, plain on the leaf-off aerial.',
'canoe-creek-bat-church':'By description only: near the park entrance on Turkey Valley Road, a mile from US 22. Several small buildings stand here and the aerial does not say which one is the church.',
'eight-square-chapel-williamsburg':'On a roof with ridges meeting at a point, seen on the leaf-off aerial at the coordinate given by the octagon list.',
'blair-county-prison-hollidaysburg':'On the old front range along the street, seen on the leaf-off aerial.',
'blair-county-courthouse':'On the old stone building, moved from the street address to the roof seen on the leaf-off aerial.',
'jack-house-hollidaysburg':'On the house roof seen on the leaf-off aerial, about 100 feet from the address point.',
'hollidaysburg-national-bank':'The address point, on a narrow roof that meets the street on the leaf-off aerial.',
'chimney-rocks-hollidaysburg':'Between the mapped peak and the upper overlook, on the wooded cliff edge.',
'hollidaysburg-state-hospital':'The middle of the hospital grounds; which building is the old administration building was not settled.',
'muleshoe-curve-arch':'On the gap where the railroad grade crosses the old road, seen on the leaf-off aerial.',
'bennington-ghost-town':'On the white cross in the cemetery clearing, plain on the leaf-off aerial.',
'mishler-theatre-altoona':'On the theater roof seen on the leaf-off aerial, moved from the address point.',
'jaffa-shrine-altoona':'On the roof, whose corner towers show on the leaf-off aerial.',
'cathedral-blessed-sacrament-altoona':'On the domed crossing seen on the leaf-off aerial.',
'altoona-first-united-presbyterian':'On the pyramid roof seen on the leaf-off aerial.',
'st-lukes-episcopal-altoona':'On the church roof seen on the leaf-off aerial, moved from the address point.',
'our-lady-of-mount-carmel-altoona':'On the large church roof south of the address point, seen on the leaf-off aerial.',
'prr-master-mechanics-building-altoona':'On the long building along 9th Avenue, east of the modern roundhouse.',
'fort-roberdeau-sinking-valley':'On the stockade, whose four bastions show on the leaf-off aerial.',
'tytoona-cave':'The entrance as published; the woods hide the sinkhole on the aerial.',
'isett-farm-arch-spring':'On the long house at the Arch Spring farmstead west of the road, seen on the leaf-off aerial; the match rests on its shape and place, not on a picture. The National Register point lies in a field a quarter mile away.',
'sinking-valley-presbyterian':'On the church roof beside the cemetery, seen on the leaf-off aerial.',
'st-johns-lutheran-culp':'On the church, whose steeple throws a long shadow on the leaf-off aerial.',
'birmingham-bridge-tyrone':'On the truss seen on the leaf-off aerial.',
'carlim-ghost-town-lower-trail':'The mapped place name, on the trail beside the Cove Dale trailhead. The foundations were not placed one by one; the green-roofed building a little way east is somebody\'s camp, not a ruin.',
'royer-mansion-williamsburg':'On the main roof seen on the leaf-off aerial beside PA 866.',
'roaring-spring-blank-book-company':'On the factory block north of Spang Street.',
'roaring-spring-station':'On the small depot roof beside the track, seen on the leaf-off aerial.',
'dick-schoolhouse-roaring-spring':'On the small dark roof in the fork of the two roads, seen on the leaf-off aerial.',
}
