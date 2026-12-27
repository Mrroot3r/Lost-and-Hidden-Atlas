#!/usr/bin/env python3
# Jones County, Mississippi (Laurel, Ellisville and Moselle), batch ms_vjow, December 27, 2026. Sources: the Mississippi
# Department of Archives and History's historic resources inventory (record pages and survey photographs), its National
# Register forms for single places and for the Laurel Central Historic District, the Lauren Rogers Museum of Art, Laurel
# Little Theatre, Great American Stations, the Picayune Item, the Historical Marker Database, and USDA aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
DIST=L('National Register form, Laurel Central Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/1295.pdf')

BATCH={'key':'ms_vjow','label':'Mississippi: Jones County','added':'2026-12-27 05:24'}

PLACES=[
N('charity-hospital-ruins-laurel','South Mississippi Charity Hospital ruins','Laurel','ms','inst','ruins',31.72249,-89.12775,'exact','ask','walk','','c.1917–1980s',
'A state charity hospital that opened in 1921 and ran into the 1980s. The state’s inventory dates the building to about 1917, calls '
'it Craftsman in style and three stories high, and says it was unused and in ruins by 2018. Aerial pictures from July 2025 show '
'walls still standing, much of the building without a roof, and trees growing up through it.',
look='Roofless walls in a patch of woods by Buchanan Street. No ground picture was seen.',
accn='Buchanan Street, next to newer apartments. Who owns it was not checked: treat it as private, do not go in without permission, '
'and expect unsafe floors and walls.',
links=[MD(16262)],
brick='?',stars='3'),

N('laurel-brick-kilns','Laurel Brick Company kiln ruins','Laurel','ms','industry','ruins',31.71444,-89.12273,'exact','ask','walk','','c.1925',
'What is left of a brick works. The state’s inventory lists a kiln and a boiler building of the Laurel Brick Company, both of about '
'1925. Aerial pictures from 2021 to 2025 show a cleared works yard with old concrete floors, two round ring walls side by side and '
'other round bases, which look like the footings of round kilns.',
look='The round walls, seen from above; a narrow belt of woods screens the yard. No ground picture was seen.',
accn='1 Brick Lane, northwest of where US 11 meets East 18th Street. Industrial land, so ask before going in.',
links=[MD(16339),MD(16340,'State inventory record: the boiler building')],
brick='?',stars='3'),

N('lamar-school-ruin-laurel','Lamar School (burned shell)','Laurel','ms','school','ruins',31.70742,-89.12978,'exact','view','walk','','1912–1948',
'A neighborhood grade school designed by the Meridian architect P. J. Krouse and built in 1912 (the state inventory says 1913), with '
'brick wings added in 1935 and an auditorium in 1948. It had stood empty since at least 1993 and was listed on the National Register '
'in 2023. It burned on March 26, 2024. An aerial picture of July 2025 shows the walls of the burned part standing without a roof, and '
'the eastern part still roofed. Whether it has changed since was not checked.',
look='The Prairie-style front of buff brick on a stone base; the 1948 auditorium with zigzag Art Deco carving.',
accn='On 15th Street. Look from the sidewalk only; do not go onto the burned building.',
links=[MD(15830),NR(15830)],
arch='P. J. Krouse',archw='The National Register form says the 1912 school was designed by Penn Jeffries Krouse of Meridian.',
brick='some',bcol='mixed',stars='3'),

N('lauren-rogers-museum-laurel','Lauren Rogers Museum of Art','Laurel','ms','library','standing',31.69652,-89.13087,'exact','open','walk','','1922–1925',
'A library and art museum given by the lumberman Lauren Eastman in memory of his grandson, Lauren Eastman Rogers, and designed by '
'Rathbone DeBuys of New Orleans. The state’s inventory says the library in front was built in 1922 and the museum behind in 1925; '
'the National Register district form dates it 1923–24 and says it was dedicated on January 26, 1924. It was enlarged in 1983 and 2013.',
look='A one-story brick front with a slate roof, paired columns and round-arched brick patterns over the windows, set behind big oaks.',
accn='565 North 5th Avenue. Admission is free. The museum says it is closed Mondays, major holidays and the first weekend in December.',
links=[L('Lauren Rogers Museum of Art: hours','https://lrma.org/visit/hours-admission.html'),MD(15557),DIST],
arch='Rathbone DeBuys',archw='The state inventory and the National Register district form name him.',
brick='yes',bcol='red',hours='Tuesday to Saturday 10 a.m. to 4:45 p.m., Sunday 1 to 4 p.m.',stars='4'),

N('amos-deason-house-ellisville','Amos Deason House','Ellisville','ms','house','standing',31.60960,-89.19699,'exact','view','walk','','c.1845–1860',
'Said to be the oldest house in Ellisville. On October 5, 1863, Confederate Major Amos McLemore, sent to round up deserters, was shot '
'dead here; local tradition and the state’s marker say Newton Knight did it, the leader of the Jones County men who fought the '
'Confederacy. Sources differ on the building date: 1845 (the Daughters of the American Revolution), about 1847 (the marker), and '
'1855–1860 by its style (the state). The Tallahala Chapter of the DAR was given the house in 1991.',
look='A front porch that pushes out in half an octagon around an entrance bay of the same shape, which the state knows nowhere else in '
'Mississippi. The boards are grooved to look like blocks of stone.',
accn='410 North Deason Street, at Anderson Street. It opens for some events; no regular hours were found. Otherwise look from the street.',
links=[MD(15417),NR(15417),L('Historical Marker Database: Amos Deason Home','https://www.hmdb.org/m.asp?m=73449'),
L('Picayune Item (2010): Preserving oldest house in Jones County','https://www.picayuneitem.com/?p=60444')],
brick='some',bcol='red',stars='4'),

N('arabian-theatre-laurel','Arabian Theatre (Laurel Little Theatre)','Laurel','ms','theatre','standing',31.69361,-89.13161,'exact','open','walk','','1927',
'A movie palace that opened on April 1, 1927, designed by Emile Weil’s New Orleans firm with Arabic, Egyptian, Persian and Moroccan '
'touches. It was entered through an arcade under the Pinehurst Hotel, which was pulled down in 1988. The Arabian closed in 1976 and '
'the Laurel Little Theatre bought it in 1977; plays are still put on there.',
look='The old ARABIAN neon signs, the cast concrete columns over the door, and the courtyard floor, where tiles of the lost hotel '
'arcade remain. Inside, the theatre says a winged sun was moved forward onto the new stage arch.',
accn='408 North 5th Avenue. Inside is for shows; see the theatre’s own page for dates.',
links=[L('Laurel Little Theatre: the building','https://laurellittletheatre.com/history/stories/arabian-theatre-survives-and-thrives'),MD(15486),DIST],
arch='Emile Weil; Louis W. Duffee',builder='McArthur & McLemore',archw='The National Register district form names Emile Weil, Louis W. Duffee as supervising architect, and the builder.',
brick='yes',bcol='red',hours='?',stars='3'),

N('st-johns-episcopal-laurel','St. John’s Episcopal Church','Laurel','ms','worship','standing',31.69615,-89.13088,'exact','view','walk','','1914',
'An Italian Renaissance brick church of 1914 by the architect Frank A. Colby, built by Isaac Calvin Garber.',
look='A big round stained glass window ringed by terra cotta panels of the four Evangelists, a terra cotta panel over the door, '
'banded arches in the brick and a red tile roof.',
accn='541 North 5th Avenue. See it from the sidewalk; it is an active church.',
links=[MD(15556),DIST],
arch='Frank A. Colby',builder='Isaac Calvin Garber',archw='The state inventory names Colby; the National Register district form names both.',
brick='no',bcol='buff',stars='3'),

N('first-trinity-presbyterian-laurel','First Trinity Presbyterian Church','Laurel','ms','worship','standing',31.69490,-89.13153,'exact','view','walk','','1924–1925',
'The congregation’s third sanctuary, Gothic Revival, designed by Rathbone DeBuys. The state’s inventory calls its interior perhaps the '
'finest early twentieth-century Neo-Gothic one in Mississippi, with one of the state’s finest pipe organs. The ironwork is by Samuel '
'Yellin’s shop and the stained glass by Heinigke & Smith.',
look='Brick brought from Camden, South Carolina, three tall pointed windows over the door, a battlemented tower at the southwest '
'corner and an iron gate in a small arched doorway.',
accn='500 North 5th Avenue. See the outside from the sidewalk; it is an active church.',
links=[MD(15499),DIST],
arch='Rathbone DeBuys',builder='Underwood Contracting Corporation',archw='The National Register district form names both.',
brick='yes',bcol='red',stars='3'),

N('immaculate-conception-laurel','Church of the Immaculate Conception','Laurel','ms','worship','standing',31.69612,-89.13667,'exact','view','walk','','1929',
'A Romanesque Revival Catholic church of 1929, designed by Robert Coleman Springer and built by Oden & Glenn.',
look='A tall square bell tower, a large rose window, a row of small arches with terra cotta lions’ heads, and over the door a blue '
'tiled arch with a relief of Christ, up a wide flight of steps.',
accn='833 West 6th Street. See it from the sidewalk; it is an active church with a school beside it, so keep off the grounds in school hours.',
links=[MD(15548),DIST],
arch='Robert Coleman Springer',builder='Oden & Glenn',archw='The National Register district form names both.',
brick='some',bcol='mixed',stars='3'),

N('laurel-city-hall','Laurel City Hall','Laurel','ms','gov','standing',31.69356,-89.13074,'exact','view','walk','','1914–1915',
'Laurel’s City Hall, designed by P. J. Krouse of Meridian, built by Hancock & McArthur for $36,000 and fitted to an odd corner lot. It '
'is a Mississippi Landmark.',
look='A rounded corner with the doorway set back behind two columns under a half-round roof, deep bracketed eaves, and dark red brick '
'on a banded base.',
accn='401 North 5th Avenue. A working city building; the outside can be seen any time.',
links=[MD(15483),DIST],
arch='P. J. Krouse',builder='Hancock & McArthur',archw='The National Register district form names both.',
brick='yes',bcol='red',stars='3'),

N('jones-county-courthouse-laurel','Jones County Courthouse','Laurel','ms','gov','standing',31.69424,-89.13070,'exact','view','walk','','1907–1908',
'The county’s second courthouse, for its second county seat, designed by P. J. Krouse and built by Norris & Gardener. Until it was '
'enlarged in 1936 it had the same design as the courthouse at Ellisville, which the state calls an identical twin. N. W. Overstreet '
'and A. H. Town added a jail wing in 1936, and a south wing followed in 1961.',
look='Four tall columns under a pediment, terra cotta relief panels below the upper windows, and on the West 5th Street side the 1936 '
'Art Deco doorway with two large eagles.',
accn='415 North 5th Avenue. A working courthouse; the outside can be seen any time.',
links=[MD(15487),DIST],
arch='P. J. Krouse',builder='Norris & Gardener',archw='The state inventory names Krouse; the National Register district form names the builder.',
apart='jones-county-courthouse-ellisville: the Laurel courthouse and the Ellisville courthouse are two buildings in two towns',
brick='no',bcol='buff',stars='3'),

N('gardiner-high-school-laurel','George S. Gardiner High School (former)','Laurel','ms','school','standing',31.69994,-89.12870,'exact','view','walk','','1922',
'Laurel’s high school of 1922 in the Mediterranean style, later offices of the city’s schools and a Mississippi Landmark. The state’s '
'photographs of January 2020 are labelled as taken after a tornado and show limbs on the roof; aerial pictures since show the red roof whole.',
look='A long, symmetrical brick front with round-arched windows and, over the door, a four-lobed window in a carved cast stone frame '
'with urns. It stands back in a grove of pines.',
accn='303 West 8th Street. See it from the sidewalk; it has been in use by the school district.',
links=[MD(15651),DIST],
brick='some',bcol='mixed',stars='3'),

N('laurel-depot-no-ne','New Orleans & Northeastern Depot','Laurel','ms','rail','standing',31.69231,-89.12806,'exact','open','walk','','1913',
'Laurel’s passenger station, built in 1913 by the railroad whose line opened the pine woods here. The city took it over in 1994 and '
'restored it, and Amtrak’s Crescent still stops here.',
look='A long one-story brick depot with wide eaves on big wooden brackets; the long platform roof beside the tracks, seen on an old postcard, is gone. Inside, the restored terrazzo floor, the old wooden benches '
'and the ticket window.',
accn='230 North Maple Street. The City of Laurel owns the building and its parking lot. Keep off the tracks, which belong to Norfolk Southern.',
links=[L('Great American Stations: Laurel','https://www.greatamericanstations.com/stations/LAU'),MD(15917),NR(15917)],
brick='yes',bcol='red',hours='?',stars='2'),

N('eastman-gardiner-office-laurel','Eastman-Gardiner Lumber Company office','Laurel','ms','industry','standing',31.68954,-89.13175,'exact','view','walk','','c.1912–1913',
'The headquarters of the Eastman-Gardiner Lumber Company, whose sawmill made Laurel, and later offices of the Green Lumber Company. It '
'was designed to look like an Italian villa. The state’s inventory dates it 1913; a railroad history says it was finished in 1912.',
look='A two-story brick building with a hipped red tile roof and an arcade of three arches in the middle, set in its own grounds.',
accn='102 Ellisville Boulevard. What it is used for now was not checked; look from the street.',
links=[MD(15807),L('Mississippi Rails: Eastman, Gardiner & Co.','https://www.msrailroads.com/EG&Co.htm')],
brick='?',stars='3'),

N('first-national-bank-laurel','First National Bank building','Laurel','ms','bank','standing',31.69234,-89.13044,'exact','view','walk','','1903',
'A small temple of a bank, built in 1903 for the First National Bank of Laurel.',
look='A smooth stone front with two columns and a carved pediment around the door, and three tall round arches along the side. The '
'bank’s name is still across the top.',
accn='401 Central Avenue, downtown. Its present use was not checked; look from the sidewalk.',
links=[MD(15472),DIST],
stone='FIRST NATIONAL BANK',stonew='A state survey photograph of January 2021 shows the words over the door.',
brick='no',bcol='none',stars='2'),

N('old-post-office-laurel','Old Laurel Post Office','Laurel','ms','post','standing',31.69312,-89.13088,'exact','view','walk','','1915–1916',
'Laurel’s post office, designed under Oscar Wenderoth, the U.S. Treasury’s supervising architect, finished under his successor James A. '
'Wetmore, built by John G. Uniker & Company of Minerva, Ohio, for $68,065 and occupied in 1916. It was remodeled in 1961 and has since '
'served as a bank.',
look='An Italian Renaissance front of yellow brick with an open porch of three round arches on columns, shaped to fit its corner lot.',
accn='311 North 5th Avenue. Its present use was not checked; look from the sidewalk.',
links=[MD(15482),DIST],
arch='Oscar Wenderoth; James A. Wetmore',builder='John G. Uniker & Company',archw='The state inventory names the two Treasury architects and the builder.',
brick='no',bcol='buff',stars='2'),

N('ellisville-presbyterian-church','Ellisville Presbyterian Church','Ellisville','ms','worship','standing',31.60336,-89.19499,'exact','view','walk','','1891',
'A white wooden church that the state’s inventory dates to 1891.',
look='A tall pointed spire on a square tower, a round window in the front gable and a small columned porch, with a long wing behind.',
accn='At Ivy and Calhoun streets. See it from the street; it is a church.',
links=[MD(15423)],
brick='no',bcol='none',stars='2'),

N('bynum-anderson-house-ellisville','Bynum-Anderson House','Ellisville','ms','house','standing',31.60155,-89.18839,'exact','view','walk','','c.1875',
'An Italianate house built by John H. Bynum, about 1875 by the National Register form and about 1870 by the state’s inventory. Lightning '
'destroyed its cupola about 1920, and it stood empty for some ten years after Hurricane Katrina; a later owner repaired it and built '
'the cupola again. It was listed on the National Register in 2022.',
look='Two-story porches with posts and scroll-sawn brackets on the front and one side, tall brick chimneys and the little cupola on top.',
accn='701 Holly Street. A private home: look from the street.',
links=[MD(15421),NR(15421)],
brick='?',stars='2'),

N('moselle-methodist-church','Moselle United Methodist Church','Moselle','ms','worship','standing',31.49527,-89.27979,'exact','view','drive','','',
'A white wooden Gothic church in the railroad town of Moselle, listed in the state’s inventory. No source that was read dates it.',
look='A square corner tower with a dark pointed steeple, pointed windows and a front gable.',
accn='1159 Old Highway 11. See it from the road; it is a church.',
links=[MD(16362)],
brick='no',bcol='none',stars='2'),

N('evans-barn-laurel','Evans House and log barn','Laurel','ms','barn','standing',31.70828,-89.09798,'exact','ask','drive','','mid 1800s',
'An old homestead east of Laurel on the National Register. Hidden inside the big barn is the original log barn and crib of the middle '
'1800s, which were built around in the early 1900s. The house is also of the later 1800s and was remodeled in the 1920s or early 1930s.',
look='A long barn with a rusty metal roof and plank walls. The hewn logs are inside and cannot be seen from outside.',
accn='159 and 161 Wisteria Trail. Private property: go only with the owners’ permission.',
links=[MD(2145912336),NR(2145912336)],
brick='no',bcol='none',stars='2'),
]

PIN_NOTES={
'charity-hospital-ruins-laurel':'On the roofless building in the woods, seen on USDA aerial pictures of July 2025.',
'laurel-brick-kilns':'On the round ring walls, seen on USDA aerial pictures of July 2025.',
'lamar-school-ruin-laurel':'On the roofless part of the school, seen on a USDA aerial picture of July 2025.',
'lauren-rogers-museum-laurel':'On the front building, from the aerial.',
'amos-deason-house-ellisville':'The state inventory point, on the house.',
'arabian-theatre-laurel':'The state inventory point, on the theatre.',
'st-johns-episcopal-laurel':'On the red-roofed church, moved a little from the state inventory point.',
'first-trinity-presbyterian-laurel':'The state inventory point, on the church.',
'immaculate-conception-laurel':'The state inventory point, on the church.',
'laurel-city-hall':'The state inventory point, on the building.',
'jones-county-courthouse-laurel':'The state inventory point, on the courthouse.',
'gardiner-high-school-laurel':'The state inventory point, on the red-roofed school.',
'laurel-depot-no-ne':'The state inventory point, on the depot beside the tracks.',
'eastman-gardiner-office-laurel':'The state inventory point, on the red-roofed building.',
'first-national-bank-laurel':'On the corner building on Central Avenue, moved a few yards from the state inventory point.',
'old-post-office-laurel':'On the building, moved onto it from the state inventory point.',
'ellisville-presbyterian-church':'The state inventory point, on the church.',
'bynum-anderson-house-ellisville':'The state inventory point, on the house.',
'moselle-methodist-church':'The state inventory point, on the old church east of the newer buildings.',
'evans-barn-laurel':'The state inventory point, on the barn roof.',
}
