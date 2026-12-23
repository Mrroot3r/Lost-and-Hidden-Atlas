from data_b import N
from data_ma import W
BATCH={'key':'barn_mi_rbmi','label':'Round barns, Michigan','added':'2026-12-23 03:47'}
NR='https://npgallery.nps.gov/AssetDetail/NRIS/'
FM='https://npgallery.nps.gov/NRHP/GetAsset/NRHP/'
TRV=['Dale Travis: round barns of Michigan','https://dalejtravis.com/rblist/rbmi.htm']
SAH='https://archipediavm.upress.virginia.edu/buildings/'
PLACES=[
N('thumb-octagon-barn-gagetown','Thumb Octagon Barn','Gagetown','mi','landmark','standing',43.67121,-83.2163,'exact','open','drive','',
 '1922–1924–',
 'Eight-sided barns that he saw in Iowa gave James Purdy, a banker, the idea. He hired the Munros, John and George, to build it. The bank took the farm back in 1990, the state bought it, and the barn was close to being pulled down when local people threw it a festival. They have looked after it since 1994.',
 'A cathedral of a barn: eight sides, about 100 feet across, with walls 48 feet high and a roof that steps up to a cupola. Purdy\'s house, a school, a grain elevator and a covered bridge stand around it.',
 'Saved by a festival.',
 '6948 Richie Road, east of Gagetown. Drive in and park by the barn. The Friends of the Thumb Octagon Barn run it as a farm museum on state land. In 2026 tours cost $5.',
 [W('Thumb Octagon Barn'),['Thumb Octagon Barn: visitor information','https://www.thumboctagonbarn.org/what-we-do/hours-of-operation/'],['SAH Archipedia: Thumb Octagon Barn',SAH+'MI-01-TU3']],
 brick='no',hours='2026: May 21 to September 27, Thursday to Saturday 11 am to 5 pm, Sunday noon to 5 pm',builder='John Munro; George Munro',archw='SAH Archipedia and Wikipedia: built by John and George Munro'),
N('liebhauser-twelve-sided-barn-nashville-mi','Liebhauser Twelve-Sided Barn','Nashville','mi','landmark','standing',42.60296,-85.13883,'exact','view','drive','',
 '1916–1917–',
 'A druggist had this one built. Ed Liebhauser owned the farm, and two smaller barns on it were taken down so that their heavy timbers could go into the new one. More than 200 ewes and their lambs lived in the basement, under all the hay of a 412-acre farm.',
 'A twelve-sided barn in metal siding, 85 feet across and 65 feet tall. It is no longer used for farming, but Nashville counts it as a landmark.',
 'Two old barns made into one with twelve sides.',
 '7804 Scott Road, on the south side of M-79, about 60 yards back. A private farm: look from the highway.',
 [['SAH Archipedia: Liebhauser Twelve-Sided Barn',SAH+'MI-01-BA3'],TRV],
 brick='no'),
N('gabel-round-barn-davison','Round Barn on Irish Road (Gabel Barn)','Davison','mi','landmark','standing',42.96814,-83.55361,'exact','view','drive','',
 'early 1900s–',
 'Erwin Gabel, a farmer, built his own round barn out of concrete block. The date is not agreed. The usual account says early 1900s, and a list of the state\'s round barns says 1950.',
 'A small round barn, about 45 feet across, with a two-slope round roof and one gabled dormer.',
 '',
 '4277 Irish Road, about 75 yards east of the road. A private farm: look from the road.',
 [W('Barn at 4277 Irish Road'),TRV,['National Register record',NR+'82000499']],
 conf='mixed',brick='no',builder='Erwin Gabel',archw='Wikipedia: built by farmer Erwin Gabel'),
N('round-barn-winery-baroda','Round Barn Winery Barn','Baroda','mi','landmark','standing',41.92138,-86.45383,'exact','open','drive','',
 '1911; moved 1997–',
 'This barn moved 90 miles to become a distillery. It was built in 1911 in Fulton County, Indiana, from trees cut on the farm. A windstorm in 1991 broke one of the beams that ring the roof. In 1997 an Amish crew took the barn down, and had it standing among the vines at Baroda before the fall harvest.',
 'A round barn 63 feet across on a new block base, beside a vineyard. It once held 5,000 bales of hay.',
 'From Indiana hay barn to Michigan winery.',
 'At Round Barn Estate, 10983 Hills Road. A winery with its own parking, open to customers. Check its hours before you go.',
 [['The Barn Journal: Heart of the Vineyard Round Barn','https://thebarnjournal.org/featured/016/'],['Visit South Bend: Round Barn Winery and Estate','https://www.visitsouthbend.com/directory/round-barn-winery-estate/'],TRV],
 brick='?',hours='?'),
]
PIN_NOTES={
'thumb-octagon-barn-gagetown':'The eight-sided roof is plain on the aerial picture.',
'liebhauser-twelve-sided-barn-nashville-mi':'Position from the Dale Travis list, moved a few yards onto the twelve-sided roof on the aerial picture.',
'gabel-round-barn-davison':'The small round roof shows on the aerial picture.',
'round-barn-winery-baroda':'The round roof is plain on the aerial picture at the winery.',
}
