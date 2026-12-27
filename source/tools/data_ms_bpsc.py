# December 26, 2026: Winston County, Mississippi (batch ms_bpsc), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, the National
# Register forms for Downtown Louisville, Legion State Park and the Foster-Fair House, historical marker pages (HMdb),
# Wikipedia, WCBI-TV, Cinema Treasures and the 2025 USDA aerials. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(t,n): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
DT=L('Register form: Downtown Louisville (MDAH)','https://www.apps.mdah.ms.gov/nom/dist/218.pdf')
BATCH={'key':'ms_bpsc','label':'Winston County, Mississippi','added':'2026-12-26 22:50'}

PLACES=[
N('downtown-louisville-ms','Downtown Louisville','Louisville','ms','town','standing',33.12340,-89.05470,'area','public','walk','','1845 to 1961',
'The county seat of Winston County, settled from 1836. A few wooden stores and a courthouse grew into a business district that burned more than once, in 1897 and again in 1913, '
'and was rebuilt in brick. The historic district counts 83 buildings and other items, most of them put up between 1900 and 1950. The courthouse on the square is a later '
'building, of 1964.',
look='One and two-story brick storefronts along Main Street, many with cast iron pilasters beside the doors and patterned brickwork along the top. Harris Brothers Hardware '
'at 120 West Main (about 1890) has its old posts and tall transom lights. The Strand Theater, the Masonic Temple, the post office and the First Presbyterian and '
'First Methodist churches each have a place of their own here.',
accn='Public streets with parking along them. The buildings are private or public property; which shops are open, and when, was not checked.',
links=[DT,HRI('2117043235')],
brick='yes',bcol='red',stars=3),

N('strand-theater-louisville-ms','Strand Theater','Louisville','ms','theatre','standing',33.12296,-89.05568,'exact','view','walk','','about 1927',
'A three-story brick theater in a small town. The dates disagree: the state inventory gives 1927 and also says it was put up about 1930, while a film theater site says the '
'Strand has run since April 12, 1918. It was designated a Mississippi Landmark in 2006. It had long fallen into disrepair when the city began restoring it as a town arts '
'theater; in October 2024 the mayor hoped to finish in 2026.',
look='Five tall recessed arches between brick pilasters, a curved parapet with a swastika set in the arch at the top (the state inventory records it), and a big marquee '
'with STRAND above it. The ticket booth sits in the middle of the ground floor.',
hook='Five brick arches, three floors high.',
accn='118 South Church Avenue. See it from the sidewalk. Whether the restoration is finished and the theater open was not checked.',
links=[HRI('30570'),DT,L('WCBI-TV: Louisville turning old building into a new theater (October 2024)','https://wcbi.com/?p=2536011'),
L('Cinema Treasures: Strand Theatre','https://cinematreasures.org/theaters/28111')],
brick='yes',bcol='red',stars=3),

N('masonic-temple-main-street-louisville-ms','Masonic Temple on Main Street','Louisville','ms','lodge','standing',33.12325,-89.05356,'exact','view','walk','','1922',
'The second Masonic hall of Louisville Lodge No. 75, built in 1922, the year the city bought the lodge\'s wooden hall of 1851 on Park Street. Shops fill the ground floor.',
look='Two stories of red brick with a peaked parapet, five pairs of windows upstairs and MASONIC TEMPLE across the front. The state inventory quotes the cornerstone.',
accn='101 West Main Street. See it from the sidewalk; the lodge rooms are not known to be open.',
links=[HRI('30565'),DT],
brick='yes',bcol='red',stars=2,
stone='P.H. Murphy G.M. A. L. 5922 Louisville Lodge No. 75, F & AM 1922',stonew='The state historic resources inventory record quotes the cornerstone'),

N('louisville-post-office-ms','Louisville Post Office and its mural','Louisville','ms','post','standing',33.12383,-89.05290,'exact','view','walk','','1935',
'A New Deal post office in red brick, designed and built under Louis A. Simon, Supervising Architect of the Treasury. Karl Wolfe, a painter from Jackson, finished a mural '
'for it in 1938. An addition went on the east side in 1989 and 1990.',
look='Brick quoins at the corners, a stone band with UNITED STATES POST OFFICE cut into it, and tall eight-over-eight windows either side of the door. The mural is inside; '
'whether it is still on show was not checked.',
accn='101 East Main Street. A working post office; lobby hours not checked.',
links=[HRI('30557'),DT],
brick='yes',bcol='red',stars=2,arch='Louis A. Simon',
archw='The state inventory: designed and built under the direction of Louis A. Simon, Supervising Architect of the Treasury'),

N('first-presbyterian-church-louisville-ms','First Presbyterian Church, Louisville','Louisville','ms','worship','standing',33.12260,-89.05283,'exact','view','walk','','1845, remodeled 1920',
'The oldest building downtown. It was built in 1845 as a plain square clapboard church with a square steeple, and remodeled heavily in 1920 to plans by the architect N. W. '
'Overstreet, who added a columned front. By local tradition its bell, cast in 1851 at West Troy, New York, rang to warn the town of Colonel Grierson\'s Union cavalry raid '
'on April 22, 1863.',
look='A white front with tall fluted Ionic columns, a pedimented doorway and a square steeple with a pointed metal roof. The record calls it a brick church; the front '
'reads white in the photograph.',
hook='A bell said to have warned of a cavalry raid in 1863.',
accn='121 South Columbus Avenue. See it from the street. Services and hours were not checked.',
links=[HRI('30551'),HM('First Presbyterian Church','50327'),DT],
brick='no',bcol='maybe',stars=2,arch='N. W. Overstreet',archw='The Register form: Overstreet designed the plans for the 1920 remodeling'),

N('louisville-presbyterian-church-ms','Louisville Presbyterian Church','Louisville','ms','worship','standing',33.12537,-89.05568,'exact','view','walk','','1917',
'A Neoclassical brick church of 1917 on North Church Avenue.',
look='Two stories of brick under a hip roof, with a two-story porch on paired fluted Ionic columns, a second porch on one side and a large arched window of art glass.',
accn='215 North Church Avenue. See it from the street. Services and interior not checked.',
links=[HRI('30560')],
brick='?',stars=2),

N('t-j-lee-house-louisville-ms','T. J. Lee House','Louisville','ms','house','standing',33.12443,-89.05566,'exact','view','walk','','about 1910',
'A large brick house of about 1910 near the middle of town.',
look='Two stories of brick under a hip roof with wide eaves on brackets, a dormer, a one-story porch wrapping round both sides on paired square columns and brick piers, '
'and a two-story bay at each end.',
accn='123 North Church Avenue. Look from the sidewalk; do not go up to the door. Its owner and present use were not checked.',
links=[HRI('33067')],
brick='?',stars=2),

N('old-winston-county-library-louisville-ms','Old Winston County Library','Louisville','ms','library','standing',33.12183,-89.05625,'exact','view','walk','','1936',
'The first public library in Winston County, built in 1936 with federal WPA money and help from the county, the city and residents. The state inventory says it has been '
'used as a Girl Scout hut. It is a Mississippi Landmark.',
look='A small one-story building in the Colonial Revival style, set back beside the old cemetery.',
accn='510-A Church Avenue South. See it from the street. Interior not checked.',
links=[HRI('36321')],
brick='?',stars=2),

N('foster-fair-house-louisville-ms','Foster-Fair House','Louisville','ms','house','standing',33.11834,-89.05244,'exact','view','walk','','about 1852',
'A two-story "Carolina I-house" from before the Civil War, unusual because houses of this shape were mostly built on farms and this one stands in town. The bricks of its '
'chimneys and foundations were made from clay dug out for the basement.',
look='A wooden front five bays wide with a full-width porch on six box columns, a double front door with sidelights and a long transom, nine-over-nine windows with shutters, '
'and a shouldered brick chimney at each gable end.',
accn='507 South Columbus Avenue. A private house: look from the sidewalk only.',
links=[NR('00001470'),HRI('30550'),L('Register form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/30550.pdf')],
brick='?',stars=2),

N('legion-lodge-state-park-louisville-ms','Legion Lodge at Legion State Park','Louisville','ms','park','standing',33.15662,-89.04482,'exact','public','drive','','1934–1937',
'The lodge of a park the Civilian Conservation Corps built from October 1934 to July 1937, the fourth of ten state parks it made in Mississippi. A marker calls the lodge the '
'oldest building in any Mississippi state park. The Boy Scouts used the park as Camp Palila from 1954 to 1979.',
look='A one-story lodge of rough stone with two stone chimneys, a porch held up by stone and hand-hewn timbers and a stone terrace. Inside, the record describes hewn beams and '
'a stone fireplace. The park also keeps CCC cabins, a bunkhouse, a barn and an entrance gate.',
hook='Rough stone and hand-hewn timber, built by the CCC.',
accn='Legion State Park, 635 Legion State Park Road, on the north edge of Louisville. A state park run by Mississippi Wildlife, Fisheries and Parks; the entry fee, gate hours '
'and whether the lodge is open inside were not checked.',
links=[NR('98001323'),HM('Legion Lodge','140793'),L('Wikipedia: Legion State Park','https://en.wikipedia.org/wiki/Legion_State_Park'),
L('Register form: Legion State Park (MDAH)','https://www.apps.mdah.ms.gov/nom/dist/155.pdf'),L('Preservation in Mississippi: Legion State Park','https://misspreservation.com/2013/08/14/23021/')],
brick='?',stars=3,builder='Civilian Conservation Corps',archw='The marker and the Register form: built by the Civilian Conservation Corps'),

N('moon-lodge-betheden-ms','Moon Lodge, Betheden','Betheden, Winston County','ms','lodge','standing',33.22017,-88.94433,'exact','view','drive','','about 1900',
'A tall white wooden lodge hall in the woods at Betheden, the home of Betheden Lodge No. 205. A sign on the wall says the lodge was chartered on January 21, 1856; the '
'building the state dates to about 1900.',
look='Two stories of white clapboard with a gable front, shuttered doors and a chimney, raised off the ground on piers of rough stacked stone.',
hook='A two-story lodge hall standing on stone piers in the trees.',
accn='In the Betheden community, about 9 to 12 miles northeast of Louisville. Look from the road or the lodge drive; do not go on the porch or inside. Whether the lodge still '
'meets and who owns the ground were not checked.',
links=[HRI('30593')],
brick='no',bcol='none',stars=3),

N('betheden-school-winston-ms','Betheden School','Betheden, Winston County','ms','school','standing',33.21909,-88.94452,'exact','view','drive','','about 1930',
'A country school of about 1930 that was used as the community center. Betheden took its name from an early Lutheran church at the middle of the settlement in 1848.',
look='A long low red-brick building with gabled wings, brick chimneys and banks of windows. Photographs of 2009 show a big room inside with board walls and ceiling and '
'blue painted door frames.',
accn='In the Betheden community, across the road from the Lutheran church and cemetery. View from the road; the present use and owner were not checked.',
links=[HRI('30594'),L('Winston County towns and schools (msgw.org)','https://msgw.org/winston/townsschools.htm')],
brick='yes',bcol='red',stars=2),

N('first-methodist-church-louisville-ms','First United Methodist Church, Louisville','Louisville','ms','worship','standing',33.12378,-89.05576,'exact','view','walk','','1917',
'A large brick church of 1917 on West Main Street. A square tower was added in 1961, and more was built on to the property in 1996.',
look='Two-story Ionic columns under a gable over the center porch, and big two-story arched windows filled with stained glass. The tower is the later part.',
accn='300 West Main Street. See it from the sidewalk. Services and interior not checked.',
links=[HRI('30559'),DT],
brick='?',stars=2),
]

PIN_NOTES={
 'first-methodist-church-louisville-ms':'On the church roof on the 2025 aerial, a few steps west of the state inventory point.',
 'downtown-louisville-ms':'Marks the middle of downtown near the courthouse, not one building.',
 'strand-theater-louisville-ms':'On the theater roof on the 2025 aerial, a few steps west of the state inventory point.',
 'masonic-temple-main-street-louisville-ms':'On the building\'s roof on the 2025 aerial.',
 'louisville-post-office-ms':'On the post office roof on the 2025 aerial.',
 'first-presbyterian-church-louisville-ms':'On the church roof on the 2025 aerial.',
 'louisville-presbyterian-church-ms':'On the church roof on the 2025 aerial, a few steps southwest of the state inventory point.',
 't-j-lee-house-louisville-ms':'On the house roof on the 2025 aerial.',
 'old-winston-county-library-louisville-ms':'On the building\'s roof on the 2025 aerial.',
 'foster-fair-house-louisville-ms':'On the house roof on the 2025 aerial.',
 'legion-lodge-state-park-louisville-ms':'On the lodge roof on the 2025 aerial, just west of the lodge marker.',
 'moon-lodge-betheden-ms':'On the lodge roof on the 2025 aerial.',
 'betheden-school-winston-ms':'On the school roof on the 2025 aerial.',
}
