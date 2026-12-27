# December 27, 2026: Lamar County, Mississippi (batch ms_voei), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, two National
# Register files (Park Service), a historical marker page (HMdb), a Preservation in Mississippi article, and dated aerial
# pictures for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
BATCH={'key':'ms_voei','label':'Lamar County, Mississippi','added':'2026-12-27 17:11'}

PLACES=[
N('lamar-county-courthouse-purvis','Lamar County Courthouse','Purvis','ms','gov','standing',31.14448,-89.41262,'exact','view','walk','','1905–1934',
'Built in 1905 to a design by P. H. Weathers, a Jackson architect, when Lamar County was new. It first had a dome, which the tornado of April 24, 1908 took off. '
'After a fire in the mid-1930s it was enlarged and given Art Deco touches, and flat-roofed wings were added in the 1950s. The county emptied it in 2009 for a renovation and has a newer courthouse as well.',
look='A buff brick courthouse with a columned front, a pediment and two carved figures above it, between the plainer 1950s wings. A marble tablet names the county\'s first officers and says the building was erected in 1905. '
'The picture here is from 2009, under a red metal roof. The state\'s photographs of 2012 show it closed for a large repair job, with its roof opened up.',
accn='On Main Street in the middle of Purvis. Look from the sidewalk. What the building is used for today, and whether you can go in, was not checked.',
links=[HRI('16451'),L('Preservation in Mississippi: Lamar County Courthouse, Bless Its Heart (2011)','https://misspreservation.com/2011/07/27/lamar-county-courthouse-bless-its-heart/')],
brick='no',bcol='buff',arch='P. H. Weathers; Vinson B. Smith',builder='M. T. Lewman Company',archw='Preservation in Mississippi, 2011: Weathers designed it, the Lewman company built it, Smith led the 1930s work; the state inventory also names Weathers',
stone='FIRST OFFICERS OF LAMAR COUNTY DURING WHOSE ADMINISTRATION THIS BUILDING WAS ERECTED. 1905.',stonew='Read from a state photograph of the tablet, taken January 24, 2012',stars=3),

N('old-sumrall-jail','Old Sumrall Jail and Courtroom','Sumrall','ms','jail','standing',31.41573,-89.54489,'exact','view','walk','','1907',
'A two-story brick jail of 1907 with the town courtroom upstairs. On August 23, 1921 the courtroom seated an all-woman jury, in a quarrel between two women over a cow and a calf. '
'The National Register file calls it the first in Mississippi, and possibly in the country. The upstairs later served for some years as the town library.',
look='Painted brick with a hip roof, an outside stair up to the courtroom door and barred windows below. The 1999 nomination describes walls 13 inches thick, five cells, riveted steel doors and '
'a cage of flat steel straps for the most dangerous prisoners. The state photographed it painted white in 2008 and pink in 2015, and it is still pink in a 2022 picture.',
accn='405 Pine Street at Railroad Avenue, beside the police station. The town owned it when it was listed. The nomination says the town meant to make it a museum: whether you can go in was not checked.',
links=[NR('00000379'),L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/16472.pdf'),HRI('16472')],
brick='no',bcol='painted',stars=3),

N('sumrall-united-methodist-church','Sumrall United Methodist Church','Sumrall','ms','worship','standing',31.41733,-89.54494,'exact','view','walk','','about 1914',
'The Methodist church on Center Avenue. The state inventory dates its church here to about 1914.',
look='From the air it is a cross-shaped building under a hipped roof, with a long newer wing behind it. What it looks like from the street, and how much of it is the church of about 1914, was not checked.',
accn='145 Center Avenue, Sumrall. Look from the sidewalk. Service times were not checked.',
links=[HRI('16477')],
brick='?',conf='mixed',stars=2),

N('lumberton-post-office-ms','Old Lumberton Post Office','Lumberton','ms','post','standing',31.00062,-89.45301,'exact','view','walk','','1931–1932',
'A grand post office for a small sawmill town, built in 1931 and 1932 by Algernon Blair of Montgomery under the federal building program of those years. It went on the National Register in 1981.',
look='Colonial Revival, raised high on a brick basement: granite steps in three runs with cast iron rails, a limestone portico with four columns, brick corners, a balustrade along the parapet and dormers in a tiled mansard. '
'The 1980 nomination records a floor of coloured glazed tile and marble wainscoting in the lobby.',
accn='104 Heber Ladner Drive, beside US 11. Look from outside. Whether it is still used as the post office was not checked.',
links=[NR('81000328'),HRI('16427'),L('Historical marker: U.S. Post Office (HMdb)','https://www.hmdb.org/m.asp?m=243143')],
brick='?',builder='Algernon Blair',archw='National Register nomination: designed by the Office of the Supervising Architect, built by Algernon Blair',stars=3),

N('lumberton-old-city-hall-ms','Old Lumberton City Hall and Police Station','Lumberton','ms','gov','standing',31.00057,-89.45062,'exact','view','walk','','about 1905',
'A low brick building of about 1905 that was Lumberton\'s city hall and police station and later became the town museum. A plaque on it says the museum was set up in 1995.',
look='One story of white-painted brick with green shutters on Main Avenue. When the state photographed it in 2015 a mural on the side wall showed the pine woods being logged, with oxen and a train, and an old traffic light hung beside the front.',
accn='West Main Avenue, the south side of the first block. Look from the sidewalk. Whether the museum is open, and when, was not checked.',
links=[HRI('2145893638')],
brick='no',bcol='painted',hours='?',stars=2),

N('lumberton-masonic-temple-ms','Lumberton Masonic Temple','Lumberton','ms','lodge','standing',31.00099,-89.45027,'exact','view','walk','','1926',
'The hall of Lumberton Lodge No. 417, built in 1926.',
look='A two-story red brick hall with its gable to Main Avenue: two tall white columns stand in a shallow recess in the front, with the square and compass in the pediment above.',
accn='West Main Avenue. A lodge building: look from the sidewalk.',
links=[HRI('16431')],
brick='yes',bcol='red',stars=2),

N('ratcliff-grocery-oloh-ms','Ratcliff Grocery and Home Place','Sumrall','ms','shop','standing',31.26974,-89.50586,'exact','view','drive','','about 1940',
'A country grocery of about 1940 right at the edge of the road, with the family house, a root cellar and a smokehouse of the same years behind it. In June 2025 the state found the store shut and the house overgrown.',
look='A small store of white rock-faced concrete block under a rusty metal gable roof that reaches out over the front on posts and block piers. The house behind, with its brick chimney, is nearly swallowed by vines and brush.',
accn='1331 Old Highway 24, west of Hattiesburg. Private property, with a Keep Out sign on a door in the state\'s 2025 photographs: look from the road only. The road has little room to stop.',
links=[HRI('2145914401'),HRI('2145914402'),HRI('2145914403')],
brick='some',bcol='red',stars=3),

N('purvis-elementary-school-ms','Purvis Elementary School','Purvis','ms','school','standing',31.14164,-89.40811,'exact','view','walk','','about 1925',
'A one-story brick school of about 1925, still among the school buildings on Mitchell Avenue.',
look='Red brick with a diamond pattern worked in paler brick across a gable end, exposed rafter tails under the eaves and tall windows. The photographs are from 2007.',
accn='310 Mitchell Avenue, Purvis. A working school: look from the street and do not walk the grounds.',
links=[HRI('16461')],
brick='yes',bcol='red',stars=2),

N('j-m-jenkins-house-lumberton','J. M. Jenkins House','Lumberton','ms','house','standing',31.00028,-89.44998,'exact','view','walk','','1891',
'A house of 1891 on Main Avenue, older than the town charter of 1895.',
look='A story and a half in the Colonial Revival style, with several gables and what looks from the air like a rounded porch at one corner. It was not seen from the ground.',
accn='101 West Main Avenue, Lumberton. A private home: look from the sidewalk.',
links=[HRI('16436'),L('Mississippi Rails: Lumberton','https://www.msrailroads.com/Towns/Lumberton.htm')],
brick='?',stars=2),
]

PIN_NOTES={
'lamar-county-courthouse-purvis':'On the courthouse roof on the aerial.',
'old-sumrall-jail':'On the small two-story hip-roofed building beside the police station.',
'sumrall-united-methodist-church':'On the hip-roofed church seen on the aerial of August 2025.',
'lumberton-post-office-ms':'On the post office roof on the aerial.',
'lumberton-old-city-hall-ms':'On the metal-roofed building that matches the state photographs, standing in August 2025.',
'lumberton-masonic-temple-ms':'On the gabled roof on the aerial.',
'ratcliff-grocery-oloh-ms':'On the rusty store roof at the road, standing in August 2025.',
'purvis-elementary-school-ms':'Moved onto the old brick wings on the aerial.',
'j-m-jenkins-house-lumberton':'On the large house at the corner on the aerial.',
}
