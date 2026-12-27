#!/usr/bin/env python3
# St. Francis County, Arkansas (Forrest City, Madison, Caldwell, Colt, Hughes, Pinetree), batch ar_pspj, December 27, 2026.
# Sources: National Register records and forms, the Arkansas Historic Preservation Program's walking tour of downtown Forrest
# City (2014) and its statewide survey of historic places, the Encyclopedia of Arkansas and the Forrest City Public Library.
# Pins were looked at on 2025 aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(ref,t='National Register record'): return L(t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref)
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
def EOA(slug,t): return L('Encyclopedia of Arkansas: '+t,'https://encyclopediaofarkansas.net/entries/'+slug+'/')
TOUR=L('Arkansas Historic Preservation Program walking tour of downtown Forrest City, 2014 (PDF)','https://www.arkansasheritage.com/docs/default-source/ahpp-documents/sandwiching-tour-scripts/forrest-city-tour-script-20149e28d825-39cc-4674-bd81-883f665d5ab8.pdf?sfvrsn=f4ded9d0_5')
SURVEY=L('Arkansas Historic Preservation Program, map of listed and surveyed places','https://services2.arcgis.com/grRZsSQcS53444of/arcgis/rest/services/AHPP_National_Register_and_Survey_Database/FeatureServer/0')

BATCH={'key':'ar_pspj','label':'Arkansas: St. Francis County','added':'2026-12-27 21:10'}

PLACES=[
N('first-united-methodist-church-forrest-city','First United Methodist Church','Forrest City','ar','worship','standing',35.009383,-90.783824,'exact','view','walk','','1917',
'Completed in 1917 as the congregation\'s second church, for what was then the Methodist Episcopal Church, South. The architect was John '
'Gaisford, an Englishman who settled in Memphis, wrote a book of church plans for that denomination and died in August 1916, so this was '
'probably one of Gaisford\'s last designs. An education building was added to the south in 1951.',
look='A buff brick church with a temple front: tall Ionic columns under a triangular pediment, a heavy cornice, round-arched windows and '
'limestone trim. The 2014 walking tour says the sanctuary keeps most of its original look, with stained glass and a proscenium arch.',
accn='101 South Izard Street. An active church: look from the street.',
links=[TOUR,FORM('94d8f186-dffc-4c2b-ae4b-dfa4251e7900','First United Methodist Church')],
arch='John Gaisford',archw='the 2014 walking tour and the National Register record',brick='no',bcol='buff',stars='3'),

N('rush-gates-house-forrest-city','Rush-Gates House (St. Francis County Museum)','Forrest City','ar','house','standing',35.009022,-90.783689,'exact','open','walk','','1906',
'Dr. J. O. Rush, a railroad doctor and amateur historian, built this Colonial Revival house in 1906 and 1907 beside the tracks, and used it '
'as both home and clinic. Rush made house calls on horseback, by buggy and sometimes by handcar on the rails. The house has been the St. '
'Francis County Museum since 1997.',
look='A blue wood house with gables and a deep porch on white columns, by the railroad, with a carriage block on Front Street, stamped with Rush\'s name and fitted with rings for tying up horses. '
'Inside, the museum shows county history, a 1920s parlor, a rebuilt version of the clinic office and Native American objects that Rush '
'collected.',
accn='603 Front Street. The county museum. Its opening times were not found when this was written; its telephone is listed as '
'870-261-1744.',
hours='?',name2='St. Francis County Museum',brick='no',bcol='none',
links=[TOUR,EOA('st-francis-county-museum-6376','St. Francis County Museum'),L('Arkansas Delta Byways: St. Francis County Museum','https://deltabyways.com/things-to-do/st-francis-county-museum/')],
stars='3'),

N('church-of-the-good-shepherd-forrest-city','Church of the Good Shepherd','Forrest City','ar','worship','standing',35.00963,-90.78642,'exact','view','walk','','1891',
'An Episcopal church built in 1891, with a parish house added in 1926 as a memorial to John Young. The state\'s walking tour calls it an '
'excellent example of the Gothic Revival.',
look='A tower with battlements like a castle\'s, pointed-arch windows and doors, a steep roof behind raised gable walls and corner blocks of '
'cast stone.',
accn='Corner of Rosser Street and Hill Avenue. An active church: look from the street.',
links=[TOUR],
brick='?',stars='3'),

N('graham-memorial-presbyterian-church-forrest-city','Graham Memorial Presbyterian Church','Forrest City','ar','worship','standing',35.011701,-90.785876,'exact','view','walk','','1922–1923',
'Built in 1922 and 1923 and renamed in 1923 for W. S. Graham, a founder of a large Forrest City store, after a gift from Graham\'s widow. The '
'walking tour says it was modeled on a church the Grahams had seen on a holiday in England.',
look='A Gothic Revival church with a green roof.',
accn='402 Dillard Street, at Washington Street. An active church: look from the street.',
name2='W. S. Graham Memorial Presbyterian Church',
links=[TOUR,SURVEY],
arch='Mann & Gatlin',archw='the state\'s survey of historic places',brick='?',stars='2'),

N('forrest-city-post-office-1931','Forrest City Post Office','Forrest City','ar','post','standing',35.010305,-90.785947,'exact','view','walk','','1931',
'A Colonial Revival post office of 1931, from the Treasury Department\'s building office. The walking tour credits it to the supervising '
'architect, James A. Wetmore; the state survey names Louis A. Simon.',
look='An even front with dormer windows, a balustrade, arched windows, limestone pilasters and a broken pediment over the door. The tour '
'calls it a textbook example of the style.',
accn='205 North Washington Street, at Hill Avenue. It was the post office when the walking tour was given in 2014; its use today was not '
'checked. Look from the street.',
links=[TOUR,SURVEY],
arch='Louis A. Simon',archw='the state\'s survey of historic places; the walking tour names James A. Wetmore',brick='?',stars='2'),

N('forrest-city-city-hall','Forrest City City Hall','Forrest City','ar','gov','standing',35.010593,-90.786765,'exact','view','walk','','1938',
'Built in 1938 by the New Deal\'s public works agency, which became the Public Works Administration in 1939. It is on the National Register '
'of Historic Places.',
look='Art Deco detail in cast stone across the front.',
accn='224 North Rosser Street. A city building: look from the street.',
links=[TOUR,NR('100007718'),SURVEY],
arch='Sanders & Ginocchio',archw='the state\'s survey of historic places',brick='?',stars='2'),

N('forrest-city-public-library','Forrest City Public Library','Forrest City','ar','library','standing',35.00634,-90.78360,'exact','open','walk','','1939',
'The library began in 1921 with five hundred donated books, gathered by a group of local women and kept in a storeroom lent by the Elks '
'Club. It moved into this building in April 1939; it cost $25,000, of which the Public Works Administration paid 45 percent. A new wing was '
'built across the back in 1976.',
look='A small Art Deco library of 1939, with the 1976 addition behind it.',
accn='421 South Washington Street. A public library, open Monday to Friday; closed Saturday and Sunday.',
hours='Mon 8:30–5:30, Tue–Thu 8:30–4:30, Fri 8:30–4',
links=[L('Forrest City Public Library: history','https://forrestcitylibrary.gov/?p=67'),L('Forrest City Public Library: visit','https://forrestcitylibrary.gov/?p=66'),
L('KUAF: library added to the National Register, 2022','https://www.kuaf.com/arkansas-news-from-kuar-kasu-and-ark-public-media/2022-01-20/forrest-city-public-library-added-to-national-register-of-historic-places')],
arch='Sanders & Ginocchio',archw='the state\'s survey of historic places',brick='?',stars='2'),

N('downtown-forrest-city','Downtown Forrest City','Forrest City','ar','town','standing',35.00840,-90.78590,'area','public','walk','','1870s–1930s',
'Forrest City grew up where the railroad from Memphis crossed Crowley\'s Ridge. It was laid out in 1869, named for Nathan Bedford Forrest, '
'the Confederate general who built that stretch of line, and became the county seat in 1874. A fire in May 2012 destroyed the western half '
'of the 500 block of Front Street.',
look='As the state\'s walking tour described it in 2014: on Rosser Street, a row of two-story storefronts of about 1905, one of which was '
'once the city hall and jail; Howe\'s Grocery of about 1915 at Front and Rosser, run by a Chinese family who lived upstairs, with a painted '
'sign on its west wall; the 1920s Fussell-Graham-Alderson store at Washington and Broadway, with shells, garlands and faces in cast stone; '
'and the Imperial Theater of about 1925 at Washington and Hill. An aerial picture of September 2025 shows broken roofing on buildings off '
'Rosser Street, so expect some to be in poor shape.',
accn='Around Front, Rosser and Washington Streets. The streets and sidewalks are public; treat the buildings as private and look from '
'outside.',
links=[TOUR,EOA('Forrest-City-St-Francis-County-996','Forrest City')],
brick='?',stars='2'),

N('mann-house-forrest-city','Mann House','Forrest City','ar','house','standing',35.00675,-90.78207,'exact','view','walk','','1913',
'A Colonial Revival house of 1913 by the Little Rock architect Charles L. Thompson. The National Register form calls it one of the most '
'decorative of the firm\'s large houses of this kind.',
look='A two-story house on a raised corner lot with a tall portico: four Ionic columns under a triangular pediment with tooth-like '
'molding, an oval-and-diamond pattern around the front door, a small balcony above it and arched windows in the dormers.',
accn='422 South Forrest Street. A private house: look from the street.',
links=[FORM('fa9f774d-2ca4-4dcc-a935-bec34945825c','Mann House'),W('Mann House (Forrest City, Arkansas)')],
arch='Charles L. Thompson',archw='the National Register form',brick='?',stars='3'),

N('campbell-house-forrest-city','Campbell House','Forrest City','ar','house','standing',35.011791,-90.784295,'exact','view','walk','','1917',
'A Prairie style house of 1917 designed by Estes Mann. A one-story wing was added to the north end in 1959 by the Memphis firm of Mann and '
'Harrover. When it was listed in 2006 it belonged to the Junior Auxiliary of Forrest City.',
look='A two-story red brick house under a low hipped roof with wide eaves, a porch on square brick columns and a big brick chimney.',
accn='305 North Forrest Street. Privately owned: look from the street.',
links=[FORM('6f492731-e2d8-4ea3-b611-b3e2d17474b7','Campbell House')],
arch='Estes Mann',archw='the National Register form',brick='yes',bcol='red',stars='2'),

N('st-francis-river-bridge-madison','St. Francis River swing bridge','Madison','ar','bridge','standing',35.036449,-90.711674,'exact','public','drive','','1933',
'A steel truss bridge that carries US 70 over the St. Francis River, built by the Wisconsin Bridge and Iron Company. The War Department '
'wanted the river kept open to boats, so one span turns on a center pier: two workers swung it by walking round a shaft with a hickory '
'handle six feet long. It opened on September 4, 1933. The National Register form counts it as one of three swinging road bridges in '
'the state.',
look='Three high-arched Parker trusses of 162 feet each and the 230-foot swing span, the third from the southwest, resting on a round '
'concrete pier. About 920 feet from end to end.',
accn='US 70 east of Madison. A public highway bridge: see it by driving across. It was still in place on an aerial picture of September '
'2025.',
links=[FORM('efb82d37-cea8-47c3-a093-e80a909cb0a7','St. Francis River Bridge'),EOA('Madison-St-Francis-County-6148','Madison'),W('St. Francis River Bridge (Madison, Arkansas)')],
brick='no',bcol='none',stars='4'),

N('little-telico-creek-bridge','Little Telico Creek Bridge','Caldwell','ar','bridge','standing',35.065859,-90.815949,'exact','public','drive','','c.1918',
'A concrete road bridge of about 1918, built when the county was pushing new roads out from Forrest City with the labor of county '
'convicts. The road it carried became Highway 1 and was later bypassed.',
look='Three short spans, about 80 feet in all and 19 wide, with solid concrete railings marked by sunken rectangles and topped with a cap. '
'The 2009 Register form found it unaltered.',
accn='On the old public road at the south edge of Caldwell, beside the newer highway. The 2009 Register form says it was still open to traffic; '
'that was not checked since.',
name2='Highway B-1 bridge',
links=[FORM('5e8593e2-6bfe-4350-8209-967544ac4ebd','Highway B-1 Little Telico Creek Bridge')],
brick='no',bcol='none',stars='2'),

N('scott-bond-family-plot','Scott Bond family plot','Madison','ar','burial','standing',35.013708,-90.730552,'site','public','drive','','1933',
'Scott Winfield Bond was born in slavery in Mississippi in 1852, moved to Madison at twenty and became one of the largest landowners in '
'Arkansas and a self-made millionaire, running farms, stores, cotton gins, sawmills, a gravel pit and brick works. Bond died in 1933 and '
'is buried here with Magnolia Bond and several of their children.',
look='A granite marker about 12 feet tall on a square base, shaped like an obelisk, with the family\'s names and dates on its four sides, '
'inside a low concrete curb among two magnolias. A plain concrete crypt added later holds Ulysses and Cliffie Bond.',
accn='Off Highway 70 on the west side of Madison, near the old town. The Register form gives it as public property. It is a graveyard: go '
'quietly and by daylight.',
links=[FORM('e01d61a6-fc7d-4b15-bce4-112450437379','Scott Bond Family Plot'),EOA('Madison-St-Francis-County-6148','Madison')],
brick='no',bcol='none',stars='3'),

N('hughes-water-tower','Hughes Water Tower','Hughes','ar','water','standing',34.949057,-90.472616,'exact','view','drive','','1936',
'A steel water tank on four latticed legs, put up in 1936 by the Chicago Bridge and Iron Works with a Public Works Administration loan and '
'grant. Work began on March 12 and was complete by December 2. The National Register form calls it the only PWA water tower left in the '
'county.',
look='The word HUGHES painted on the tank, a conical roof, a walkway with a pipe rail, and a maker\'s plate on one leg.',
accn='Church Street, Hughes. Look from the street; do not climb.',
links=[FORM('3221f0dc-c292-4445-b805-83064e637667','Hughes Water Tower'),EOA('hughes-water-tower-8710','Hughes Water Tower')],
brick='no',bcol='none',builder='Chicago Bridge and Iron Works',archw='the National Register form and the Encyclopedia of Arkansas',
stone='HORTON TANK / CONTRACT NUMBER 6563 / YEAR 1936 / BUILT BY CHICAGO BRIDGE AND IRON WORKS / CHICAGO, ILL. / GREENVILLE, PA, BIRMINGHAM, AL',
stonew='the National Register form, quoting the plate on one leg',stars='2'),

N('william-stone-house-colt','William Stone House','Colt','ar','house','standing',35.131392,-90.810589,'exact','view','drive','','c.1884',
'William Stone, a Colt businessman, built this house. The Encyclopedia of Arkansas gives the year as 1884. The National Register form says '
'family and local accounts give about 1884, and that it was a kit house from Sears, but found no paper for either and listed it as a house '
'of about 1900. Stone later sold it to Captain Henry S. Richardson, a Confederate veteran who became Colt\'s first mayor.',
look='A one-story L-shaped frame house with six round columns on the porch, sawn gingerbread in the front gable, a stained glass sash in '
'the front window and four brick chimneys. It had been covered in aluminum siding when it was listed in 1992.',
accn='On the Old Military Road (Highway 306) in Colt. A private house: look from the street.',
links=[FORM('0413d220-9be4-4f4d-9219-a5eeae2496b7','William Stone House'),EOA('Colt-St-Francis-County-4295','Colt')],
brick='?',stars='2'),

N('pine-tree-lookout-tower','Pine Tree fire lookout tower','Pinetree','ar','tower','standing',35.08693,-90.92921,'exact','view','drive','','',
'A fire lookout tower standing in the woods near Pinetree, on the National Historic Lookout Register. No source read gave the year it was '
'put up.',
look='A tall tower standing clear above the pine plantation around it.',
accn='Near Pinetree, west of Colt. The public lands map puts the spot inside the Pine Tree Wildlife Demonstration Area, the University of '
'Arkansas experiment station that the state Game and Fish Commission runs hunting on, so check hunting seasons. Look from the ground; do '
'not climb. Whether a road is open all the way to the tower was not checked.',
links=[EOA('forest-fire-lookouts-7905','Forest Fire Lookouts'),SURVEY,L('Arkansas Game and Fish Commission: Pine Tree demonstration area','https://www.agfc.com/wma/u-of-a-pine-tree-experimental-station-wda/')],
brick='?',stars='2'),

N('bankhead-highway-forrest-city-segment','Old Highway A-1 and its bridges (Bankhead Highway)','Forrest City','ar','bridge','standing',34.989274,-90.848976,'area','public','drive','','',
'A stretch of the old road west of Forrest City that is on the National Register of Historic Places as Highway A-1, Forrest City Segment. '
'The state\'s survey calls it the Bankhead Highway, a cross-country route from Washington to San Diego organized from 1916, and marks '
'eight bridges along it. The year this stretch and its bridges were built was not found.',
look='A narrow county road running beside the railroad through fields, with small old bridges strung along it.',
accn='St. Francis County Roads 200 and 212, west of US 70. Public county roads; watch for farm traffic.',
links=[NR('100012578'),SURVEY,L('Wikipedia: Bankhead Highway','https://en.wikipedia.org/wiki/Bankhead_Highway')],
brick='?',stars='3'),
]

PIN_NOTES={
'first-united-methodist-church-forrest-city':'Pin on the church at 101 South Izard Street, seen on a 2025 aerial picture.',
'rush-gates-house-forrest-city':'Pin on the house at 603 Front Street, seen on an aerial picture.',
'church-of-the-good-shepherd-forrest-city':'Pin on the church at Rosser Street and Hill Avenue, from OpenStreetMap and an aerial picture.',
'graham-memorial-presbyterian-church-forrest-city':'Pin on the church at 402 Dillard Street, seen on an aerial picture.',
'forrest-city-post-office-1931':'Pin on the building at 205 North Washington Street, from the state survey and an aerial picture.',
'forrest-city-city-hall':'Pin on the building at 224 North Rosser Street, from the state survey and an aerial picture.',
'forrest-city-public-library':'Pin on the library at 421 South Washington Street, seen on a 2025 aerial picture.',
'downtown-forrest-city':'Pin on Rosser Street between Front Street and Broadway, in the middle of the old business blocks.',
'mann-house-forrest-city':'Pin on the house at 422 South Forrest Street, a roof among trees on an aerial picture.',
'campbell-house-forrest-city':'Pin on the house at 305 North Forrest Street, seen on an aerial picture.',
'st-francis-river-bridge-madison':'Pin on the bridge over the river, seen on a 2025 aerial picture.',
'little-telico-creek-bridge':'Pin on the old road where the state survey marks the bridge; trees and the low railings make the bridge itself hard to see from the air.',
'scott-bond-family-plot':'Pin from the state survey\'s point for the plot. The marker could not be made out on the aerial pictures.',
'hughes-water-tower':'Pin on the water tank, seen on an aerial picture.',
'william-stone-house-colt':'Pin on the house, seen on an aerial picture.',
'pine-tree-lookout-tower':'Pin on the tower, seen on a July 2025 aerial picture.',
'bankhead-highway-forrest-city-segment':'Pin on the old road at one of the eight bridge points in the state survey.',
}
