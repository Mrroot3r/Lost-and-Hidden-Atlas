# December 27, 2026: Greene County, Mississippi (batch ms_bazf), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, the two National
# Register nomination forms in the county (MDAH copies), Lighthouse Digest's article of August 2005 on the Avera store, the Greene
# County museum page on the county's site, Vernal Presbyterian Church's own page, a Wikipedia article on the Leaf River bridge,
# and dated USDA aerial pictures for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
BATCH={'key':'ms_bazf','label':'Greene County, Mississippi','added':'2026-12-27 18:50'}

PLACES=[
N('avera-store-lighthouse-ms','Avera Store, an inland lighthouse','Avera','ms','light','standing',31.36686,-88.55877,'exact','view','drive','','about 1840–1850',
'A general store beside the Chickasawhay River with a lighthouse built into it: a lantern hung in a cupola in the middle of the roof to guide river traffic and travellers. '
'It was built between about 1840 and 1850 as the store of the Avera family, for whom the community is named. Another family bought it in 1911, ran the store until the late 1930s '
'and made it their home in 1941.',
look='A long building under a tin roof with a small square cupola at its centre, just west of the Old Avera Road river bridge. It was still standing with its roof whole on aerial pictures of '
'September 2025. The family told Lighthouse Digest in 2005 that the cupola still had the pulleys that raised the lantern, and that a round wooden stair of 19 steps, put together '
'with wooden pegs, winds twice round up to it.',
hook='A lighthouse deep in the piney woods.',
accn='A private home on the south side of the road at the west end of the river bridge. Look from the road; do not go up the drive or onto the land. Where to pull off has not been checked. '
'The owners opened it to the public once, on April 17, 1994; no source read says it opens otherwise.',
links=[L('Lighthouse Digest, August 2005: Home Once Served as Rare Inland Lighthouse','https://foghornpublishing.com/Digest/StoryPage.cfm?StoryKey=2278'),HRI('102311')],
brick='?',stars=4,starsw='A river lighthouse built into an 1840s store'),

N('leaf-river-bridge-mclain-ms','Old Leaf River Bridge','McLain','ms','bridge','standing',31.12754,-88.81705,'exact','view','drive','','1907',
'A metal truss bridge of 1907 that carried the old route of Highway 24 over the Leaf River. When a new bridge was built beside it, it was closed and left standing. It was made a '
'Mississippi Landmark in 1987 and listed on the National Register in 1988 as one of the historic bridges of Mississippi.',
look='One tall through truss of the Pennsylvania type, 221 feet long, with pin-connected members and thin eyebars, on piers of I-beams over the river. Aerial pictures of July 2025 show '
'it still in place, with a sandbar under its south end.',
accn='North of McLain, about 200 yards east of the present Old Highway 24 bridge. It is closed: do not walk or climb onto it. Greene County owned it at the time of the 1988 survey. '
'How much of it shows from the new bridge, and where to stop, have not been checked; do not stop on the roadway.',
links=[NR('88002478'),NF('8185'),HRI('8185'),L('Wikipedia: Leaf River Bridge (Greene County, Mississippi)','https://en.wikipedia.org/wiki/Leaf_River_Bridge_(Greene_County,_Mississippi)')],
brick='no',stars=4,starsw='A closed 1907 truss bridge left standing over the river'),

N('greene-county-courthouse-leakesville','Greene County Courthouse','Leakesville','ms','gov','standing',31.15372,-88.55149,'exact','open','walk','','1939',
'The courthouse of 1939, built as a federal Public Works Administration project. It replaced a courthouse of 1899, which the state inventory records as destroyed in 1939. '
'It was made a Mississippi Landmark in 1989, and the county museum is now on its fourth floor.',
look='A square-built pale front in the Art Moderne style, with tall strips of windows between flat piers, the name spelled large across it and a plain attic story on top.',
accn='400 Main Street, Leakesville. A working courthouse: look from the sidewalk, or visit the Greene County Museum on the fourth floor in its hours. The hours are from the museum page on the county\'s website.',
hours='Museum on the fourth floor: Monday and Thursday 9 a.m. to 2 p.m.; closed on county holidays',
links=[HRI('8163'),L('Greene County Museum (county website)','https://www.greenecountyms.gov/projects-2'),HRI('8167')],
brick='no',bcol='maybe',stars=3),

N('vernal-presbyterian-church-ms','Vernal Presbyterian Church','Vernal','ms','worship','standing',31.03476,-88.61172,'exact','open','drive','','1906–1908',
'A white wooden country church in the Gothic style, built by volunteers from its own congregation from 1906 and dedicated in 1908. The congregation was organized in 1860 and '
'put up its first lasting building in 1882. The church was listed on the National Register in 2002 as an unusually whole rural Gothic church.',
look='A steep gabled roof, a front tower about 65 feet to the top of its pointed steeple, and pointed windows with coloured glass along both sides. Inside, the nomination lists heart pine floors, '
'beadboard walls and ceiling, oak pews and a handmade pine lectern. A Sunday school wing of 1954 and a hall of 1974 are joined on behind.',
accn='455 McInnis-Vernal Road, about three miles off Highway 63, between Leakesville and Lucedale. An active church: the times are from its own page. Outside those, look from the road.',
hours='Sundays: Sunday school 9:45 a.m., worship 11 a.m.',
links=[NR('02001389'),NF('37737'),HRI('37737'),L('Vernal Presbyterian Church: When We Meet','https://vernalpc.org/')],
brick='?',stars=3),

N('indian-hill-school-ms','Indian Hill School','Indian Hill','ms','school','standing',31.32073,-88.68489,'exact','view','drive','','about 1920',
'A one-story wooden country schoolhouse built about 1920 for the white children of the Indian Hill community, in the years of separate schools. It was made a Mississippi Landmark in 2008.',
look='A frame schoolhouse under a wide hipped roof, now rusty, with a recessed front porch on square posts, a row of small high windows and a tall brick chimney in a 2008 photograph, '
'which shows it empty with weeds up to the porch. The roof was still there on aerial pictures of September 2025.',
accn='Off Indian Hill Road, northwest of Leakesville. Who owns it now was not found, so look from the road and do not go onto the grounds or inside. Its condition has not been checked from the ground since 2008.',
links=[HRI('2117042873')],
brick='?',stars=3),

N('vernal-school-ms','Vernal School','Vernal','ms','school','standing',31.03390,-88.63797,'exact','view','drive','','1913',
'A one-story wooden rural school built in 1913, later the Vernal Community Center. It was made a Mississippi Landmark in 2002.',
look='A frame building under a hipped roof, among trees, with its roof whole on aerial pictures through 2025. No photograph of its walls was found.',
accn='In the Vernal community, west of the Vernal Presbyterian Church. Look from the road. Whether it is in use and when it opens were not found.',
links=[HRI('37386'),L('Mississippi Landmarks in Greene County (MDAH)','https://www.apps.mdah.ms.gov/Public/rpt.aspx?rpt=msLandmarkList&City=Any&County=Greene')],
brick='?',stars=2),

N('dan-breland-house-leakesville','Dan Breland House','Leakesville','ms','house','standing',31.14965,-88.55672,'exact','view','walk','','about 1907',
'A wooden Queen Anne cottage of about 1907, which the state inventory calls well detailed.',
look='A one-story house with the busy roof of its style: several steep gables and hips meeting over an irregular plan.',
accn='At Louisiana and McLeod Streets, Leakesville. A private house: look from the street.',
links=[HRI('8168')],
brick='?',stars=2),

N('clarks-chapel-methodist-church-ms','Clark\'s Chapel Methodist Church','Leakesville','ms','worship','standing',31.28813,-88.57375,'exact','view','drive','','1912',
'A small country Methodist church north of Leakesville, which the state inventory dates to 1912.',
look='A small white-roofed gabled church with a wing, and a second small building behind it, in a mown lot among big trees. No ground photograph was found, so how much of the 1912 work shows has not been checked.',
accn='Off the Leakesville road about nine miles north of town. Look from the road. Service times were not found.',
links=[HRI('8175')],
brick='?',conf='mixed',stars=2),

N('sand-hill-masonic-hall-ms','Sand Hill Masonic Hall','Sand Hill','ms','lodge','standing',31.34662,-88.76315,'exact','view','drive','','',
'The hall of Sand Hill Lodge No. 442 of the Free and Accepted Masons, a two-story building in the Sand Hill community. No source read gives the year it was built.',
look='A small two-story gabled building standing by itself on a grass corner.',
accn='At Sand Hill, northwest of Leakesville by way of Highway 63, beside the school grounds. A lodge hall: look from the road. Whether the lodge still meets there was not checked.',
links=[HRI('8177')],
brick='?',stars=2),
]
PIN_NOTES={
'avera-store-lighthouse-ms':'On the one roof at the river crossing with a square cupola in its middle, seen on a 2025 aerial; the place was found from the article\'s account of where it stands.',
'leaf-river-bridge-mclain-ms':'On the truss seen over the river on the aerial.',
'greene-county-courthouse-leakesville':'On the courthouse roof at its street address.',
'vernal-presbyterian-church-ms':'On the church roof seen on the aerial.',
'indian-hill-school-ms':'Moved about 90 m from the state inventory point onto the old hipped roof that matches its photograph.',
'vernal-school-ms':'Moved about 60 m west of the state inventory point onto the only roof there.',
'dan-breland-house-leakesville':'On the gabled house at the street corner the state inventory names.',
'clarks-chapel-methodist-church-ms':'On the church roof at the state inventory point.',
'sand-hill-masonic-hall-ms':'On the two-story building at the state inventory point.',
}
