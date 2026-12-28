# December 28, 2026: Lafayette County, Arkansas (Lewisville, Stamps, Bradley), claimed by name with tools/choose.py.
# Sources read in this session: the National Register forms (NPGallery), the Arkansas Register pages for the Brown House
# and Lake June, the Encyclopedia of Arkansas (the county, Stamps, Lewisville, Conway Cemetery), the Arkansas State Parks
# page for Conway Cemetery, Preserve Arkansas, argenweb and HMdb for the log jail, the 1919 Sanborn map for the Stamps store shell, and the state survey layer for positions.
# Checked on dated aerial pictures; nothing was checked on the ground.
from data_b import N
from data_ma import W
BATCH={'key':'ar_lkzs','label':'Arkansas: Lewisville, Stamps and Lafayette County','added':'2026-12-28 07:08'}

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def AR(s): return ['Arkansas Register of Historic Places', 'https://www.arkansasheritage.com/arkansas-register/' + s]
def EA(s): return ['Encyclopedia of Arkansas', 'https://encyclopediaofarkansas.net/entries/' + s + '/']
TOWN='Street parking in town; parking was not checked on the ground.'

PLACES=[
N('pd-burton-house-lewisville','P. D. Burton House','Lewisville','ar','house','standing',33.35777,-93.57912,'exact','view','drive','','1916–1917',
  'Percy Duffield Burton and family began this house in 1916 and finished it in 1917; the National Register record gives Burton as its designer. It is a Craftsman house with a porte cochere, and the Burton children used the attic for roller skating.',
  look='Two stories of weatherboard with rows of shingles laid in courses in the gables, a roof with clipped gable ends, shed dormers, big elbow brackets and very heavy brick porch columns. A small outbuilding of 1917 goes with it. Interior not checked; the form says it is finished in yellow pine.',
  hook='A Craftsman house with a roller-skating attic.',
  accn='Private house at 305 Chestnut Street: look from the street. '+TOWN,
  links=[W('P.D. Burton House'), NF('af01ce98-3156-4f04-a3c7-698c6f9e682a'), NR('98000612')],
  brick='no', bcol='dark', arch='Percy Duffield Burton', archw='National Register record', stars=3),

N('first-methodist-church-lewisville','First Methodist Church','Lewisville','ar','worship','standing',33.35845,-93.57896,'exact','view','drive','','1913',
  'Witt, Siebert and Company, architects of Texarkana, designed this Classical Revival church of 1913. Inside it follows the Akron plan, which lets Sunday school rooms open onto the sanctuary, with a sloping floor and stained oak trim. A two-story addition with anterooms stands at the back.',
  look='Brick, with three stone arches in a recessed entrance at the corner, a raised brick parapet and square-headed stained glass windows. Interior not checked.',
  hook='Three stone arches set into the corner.',
  accn='At the northwest corner of Chestnut and Fourth streets. Look from the street; service times were not checked. '+TOWN,
  links=[W('First Methodist Church (Lewisville, Arkansas)'), NF('a1626fe1-299c-4af3-81f9-500e0523d23b'), NR('96000639')],
  brick='some', bcol='mixed', arch='Witt, Siebert & Co.', archw='National Register form', stars=3),

N('king-whatley-building-lewisville','King–Whatley Building','Lewisville','ar','bank','standing',33.35637,-93.57663,'exact','view','drive','','c.1902',
  'A small bank building of about 1902. The Merchants and Farmers Bank used it until that bank was dissolved in 1908, and the First National Bank from 1909. David Latimore King bought it in 1919 for a law office, and the King and Whatley abstract company worked here until about 1960.',
  look='Red brick about 25 by 75 feet with brick pilasters capped in concrete, an ornate parapet and a curved metal canopy along two fronts. Star-patterned brick paving marks the corner entrance. The form describes a terrazzo floor, a pressed metal ceiling and a walk-in vault inside; interior not checked.',
  hook='Stars pressed into the paving at the corner door.',
  accn='At the northwest corner of Second and Maple streets. Look from the sidewalk. '+TOWN,
  links=[W('King–Whatley Building'), NF('3b3efed8-7da9-4645-a656-22596c340228'), NR('78000603')],
  brick='yes', bcol='red', stars=3),

N('peoples-bank-and-loan-building-lewisville','Peoples Bank and Loan Building','Lewisville','ar','bank','standing',33.35654,-93.57791,'exact','view','drive','','1915',
  'Built in 1915 for the Peoples Bank and Loan Company to designs by Witt, Siebert and Company of Texarkana. It is a small Classical Revival bank front with more carving than its size would lead you to expect.',
  look='Dark brick trimmed with white terra cotta: two Ionic columns set between the side walls, a pediment with 1915 in it and the bank\'s name across the band below. Interior not checked.',
  hook='A tiny temple front with its date in the gable.',
  accn='At Spruce Street, on the southwest corner of an unnamed alley. Look from the street. '+TOWN,
  links=[W('Peoples Bank and Loan Building (Lewisville, Arkansas)'), NF('ff604429-fc1e-4e38-9dbf-529f1f2894a5'), NR('96000637')],
  brick='no', bcol='dark', arch='Witt, Siebert & Co.', archw='National Register form', stone='PEOPLES BANK AND LOAN COMPANY 1915', stonew='a 2016 photograph shows the name on the band and 1915 in the pediment above it', stars=3),

N('triplett-company-building-lewisville','Triplett Company Building','Lewisville','ar','shop','standing',33.35643,-93.57833,'exact','view','drive','','c.1915',
  'The office of a lumber company, built about 1915. A metal storage shed behind it is counted with it on the National Register.',
  look='Two stories of brick laid in panels, now painted, with windows of six panes over one and an outside stair on the west side. Interior not checked.',
  hook='A lumber company\'s office with its stair on the outside.',
  accn='On Second Street just west of Spruce. Look from the street. '+TOWN,
  links=[W('Triplett Company Building'), NF('894d2522-3ae7-4a4b-b126-5bba938ce73c'), NR('96000638')],
  brick='no', bcol='painted', stars=2),

N('first-presbyterian-church-stamps','First Presbyterian Church','Stamps','ar','worship','standing',33.36171,-93.49461,'exact','view','drive','','1905',
  'A wooden Gothic Revival church whose architect is not known. The National Register form dates it to 1905; the Encyclopedia of Arkansas says in one place that the Presbyterians put up their own building in 1902, after sharing a church with the Baptists and Methodists, and in another that it was built in 1905.',
  look='A white frame church with a tall tower at the northeast corner under a hipped roof of wood shingles, stained glass, and "Presbyterian Church" lettered in the window over the door. The form says the old pews and an oak beaded-board ceiling remain inside; interior not checked.',
  hook='A tall wooden tower on the corner.',
  accn='At the southwest corner of Market and Church streets. Look from the street; service times were not checked. '+TOWN,
  links=[W('First Presbyterian Church (Stamps, Arkansas)'), NF('58687610-f11c-4ecf-80df-ab27925043fb'), EA('stamps-lafayette-county-915'), NR('96000640')],
  brick='no', bcol='none', stars=3),

N('gulf-filling-station-stamps','Gulf Filling Station','Stamps','ar','shop','standing',33.36256,-93.50026,'exact','view','drive','','c.1925',
  'A one-story brick filling station of the Gulf Oil Company. The National Register record dates it to about 1925 and the nomination to about 1930, with the service bays added around 1930.',
  look='A canopy on brick columns patterned with bricks stood on end, a row of small brick teeth under a stuccoed parapet, windows of nine panes over one, and paint in Gulf blue, white and orange. Interior not checked.',
  hook='Still wearing the Gulf colors.',
  accn='At 131 Main Street. Look from the street. '+TOWN,
  links=[W('Gulf Oil Company Filling Station (Stamps, Arkansas)'), NF('33cb0954-57e3-4279-ae7f-55d43b449f61'), NR('100003331')],
  brick='no', bcol='painted', stars=3),

N('lafayette-county-training-school-stamps','Lafayette County Training School (Rosenwald school ruin)','Stamps','ar','school','ruins',33.35116,-93.48788,'exact','view','drive','','1929',
  'A school for Black children, built in 1929 with help from the Rosenwald Fund in place of a two-story wooden one. Samuel L. Smith drew the plan and S. F. Johnson built it, with six classrooms, for $16,600. It was later the G. A. Ellis school until 1975, then a daycare. The form calls it the only Rosenwald school left in Lafayette County.',
  look='A one-story building shaped like an H, brick over a wooden frame. The roof still looked mostly whole on aerial pictures of 2019 and 2021, showed holes in 2023 and had largely fallen in by July 2025, with trees growing inside and the walls standing. The cornerstone in the east wing names the school, its principal and its directors, and says "ERECTED 1929 A.D."',
  hook='A 1929 school whose roof has only lately fallen.',
  accn='At 1046 Berry Street. Look from the street and do not go in; the walls and what is left of the roof are not safe. Public ownership in 2004, not checked since. '+TOWN,
  links=[W('Lafayette County Training School'), NF('dc997422-52eb-4271-a91c-d0664005b654'), EA('stamps-lafayette-county-915'), NR('04001500')],
  brick='yes', bcol='red', arch='Samuel L. Smith', builder='S. F. Johnson', archw='National Register form', stone='ERECTED 1929 A.D.', stonew='quoted from the cornerstone in the National Register form', stars=3),

N('conway-cemetery-bradley','Conway Cemetery State Park','Bradley','ar','burial','standing',33.10198,-93.68306,'exact','public','drive','','1845–',
  'The graveyard of Walnut Hill, the plantation of James Sevier Conway, who took office in 1836 as the first governor of Arkansas and was buried here in 1855. The plantation house was destroyed late in the 1800s and none of the buildings are left. About forty tombstones of the 1800s and early 1900s stand in the half-acre burial ground; the earliest graves date from 1845.',
  look='Rows of old stones under a few big trees, the governor\'s five-foot marble marker in the north central part, and a wrought iron fence round the Bradley family graves.',
  hook='The grave of Arkansas\'s first governor, out in the fields.',
  accn='An Arkansas State Park with no staff on site, open all year from 8 a.m. to 8 p.m. (state parks page). There is a paved lot just west of the graves.',
  links=[W('Conway Cemetery State Park'), ['Arkansas State Parks: Conway Cemetery','https://www.arkansasstateparks.com/parks/conway-cemetery-state-park'], EA('conway-cemetery-state-park-1216'), NF('4118b817-3bae-4bb7-bdf0-f44304f26554'), NR('77000259')],
  brick='no', bcol='none', th=[33.10190,-93.68354], thn='The paved lot just west of the graves, seen on the aerial picture.', stars=2),

N('brown-house-stamps','J. R. Brown House','Stamps','ar','house','standing',33.36042,-93.49495,'exact','view','drive','','1889–1890',
  'Craftsmen of the Bodcaw Lumber Company built this house in 1889 and 1890 for J. R. Brown and Sally Brown, and the parlor served as the company\'s board room. It was sold in 1902 and rented out as a boarding house, with a sleeping porch and more rooms added.',
  look='A board-and-batten house, mostly hidden under large trees from the air; how much of it can be seen from the street was not checked. Interior not checked.',
  hook='A lumber company held its board meetings in the parlor.',
  accn='Private house at 306 Market Street: look from the street. '+TOWN,
  links=[AR('brown-house')],
  brick='?', stars=2),

N('old-lafayette-county-jail-lewisville','Old Lafayette County Jail (log)','Lewisville','ar','jail','standing',33.356385,-93.566522,'exact','view','drive','','c.1830',
  'A small log jail from the county\'s first seat, on Chickaninny Prairie, said to be the county\'s first. The Payne brothers moved it to Lewisville, where the county historical society restored it in memory of Ralph M. Burton. It was on the courthouse square from 1968 until 2009, when it was moved again. Preserve Arkansas listed it as endangered in 2020, with its roof failing under a tarp.',
  look='Hand-hewn oak logs notched at the corners, with square nails. A 2023 photograph shows it raised on concrete blocks under a new metal roof. The National Register form for the courthouse says the chimney of sticks and mud is a reproduction. Interior not checked.',
  hook='A hewn-log jail that has been moved at least twice.',
  accn='On the grounds of the county extension service at 1 Agriplex Drive, north of East First Street (HMdb, 2023). Look from outside; public access to the grounds was not checked.',
  links=[['Preserve Arkansas: Old Jail Log Cabin','https://preservearkansas.org/old-jail-log-cabin/'], ['ARGenWeb: Lafayette County old jail','https://www.argenweb.net/lafayette/oldjail.htm'], ['HMdb: Lafayette County Jail','https://www.hmdb.org/m.asp?m=286191']],
  brick='no', bcol='none', stars=3),

N('lake-june-stamps','Lake June (Bodcaw Lumber mill pond)','Stamps','ar','mill','traces',33.35140,-93.49295,'area','public','drive','','c.1890s',
  'This lake was the log pond of the Bodcaw Lumber Company, whose Stamps mill was once the largest southern yellow pine mill in the world. The pond held logs for the saws until 1917. The town of Stamps got it in 1943 and the Game and Fish Commission took it on in 1956; when it was first dug is not certain. Maya Angelou, who grew up in Stamps, wrote of it as "The Pond".',
  look='A long, narrow lake with its levee along the west side and a small park with a paved lot on the south shore. The mill itself is gone. The levee and shoreline were renovated in 2016.',
  hook='The last big trace of a great sawmill.',
  accn='South of the meeting of Mill Pond Road and Magnolia Street. The town of Stamps got the lake in 1943 and the state Game and Fish Commission took it on in 1956, and there is a fishing pier (Arkansas Register). Who looks after the shore park today, its hours and its rules were not checked.',
  links=[AR('lake-june'), EA('stamps-lafayette-county-915')],
  brick='no', bcol='none', stars=1),
N('roofless-store-main-street-stamps','Roofless store shell on Main Street','Stamps','ar','shop','ruins',33.36254,-93.49981,'exact','view','drive','','',
  'The walls of an old downtown building stand open to the sky across the street from the Gulf station. Nothing read for this entry says what it was or when it went up; it is taken to be a store from its place in the business block. A fire insurance map of 1919 shows wooden buildings on this corner, so it is later than that.',
  look='Seen only from the air so far: walls standing with no roof and debris inside on pictures of 2021, 2023 and July 2025. The front, the material of the walls and any trim have not been seen from the ground.',
  hook='A shell of a building on the old main street.',
  accn='On the north side of Main Street just east of Conlan Avenue. Look from the street and do not go in; loose walls can fall. Ownership was not checked. '+TOWN,
  links=[['Sanborn fire insurance map of Stamps, 1919 (Library of Congress)','https://www.loc.gov/item/sanborn00346_003/']],
  brick='?', stars=2),

]

PIN_NOTES={
 'pd-burton-house-lewisville':'On the house at the street address, checked on the aerial picture.',
 'first-methodist-church-lewisville':'On the church at Chestnut and Fourth, checked on the aerial picture.',
 'king-whatley-building-lewisville':'On the building at Second and Maple, checked on the aerial picture.',
 'peoples-bank-and-loan-building-lewisville':'On the north building of the row on Spruce Street, checked on the aerial picture.',
 'triplett-company-building-lewisville':'On the building on Second Street west of Spruce, checked on the aerial picture.',
 'first-presbyterian-church-stamps':'On the church at Market and Church streets, checked on the aerial picture.',
 'gulf-filling-station-stamps':'On the station at 131 Main Street, checked on the aerial picture.',
 'lafayette-county-training-school-stamps':'On the H-shaped building on Berry Street, checked on aerial pictures of several years.',
 'conway-cemetery-bradley':'On the rows of headstones, checked on the aerial picture.',
 'roofless-store-main-street-stamps':'On the roofless walls, seen on aerial pictures up to July 2025.',
 'brown-house-stamps':'On a roof found under trees on a leafless aerial picture of 2010 and one of 2023, near the state survey point.',
 'old-lafayette-county-jail-lewisville':'On a small white-roofed building at the extension service, seen on the aerial picture.',
 'lake-june-stamps':'On the park at the south shore of the lake; the pin marks the place to stand, not a building.',
}
