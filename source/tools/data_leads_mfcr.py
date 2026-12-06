# December 6, 2026: four places from the leads queue: the first building of Nashville's City Hospital on Rolling
# Mill Hill; the Fort Carleton monument and the Krupp cannon on Broadway Boulevard in Grand Falls, New Brunswick;
# and the Amos Bristol Tavern at West Meredith, New York.
from data_b import N
from data_ma import W

BATCH={'key':'leads_mfcr','label':'Leads (December 6, 2026)','added':'2026-12-06 08:50'}

def NR(ref,label):
    return [label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]

PLACES=[
N('old-city-hospital-rolling-mill-hill-nashville','Old Nashville City Hospital (Victorian Building), Rolling Mill Hill','Nashville','tn','inst','standing',36.15739,-86.76603,'site','view','drive','','1890–1998',
  'Nashville\'s City Hospital opened on Rolling Mill Hill, above downtown, in 1890 with 60 beds; the city\'s historical marker gives February 1890 and other local histories April 23, 1890. A nursing school followed in 1891, and additions were built in 1913, 1914 and 1932. As Nashville General Hospital it stayed on the hill until 1998, when it moved to the former Meharry-Hubbard Hospital building. The Metropolitan Development and Housing Agency kept the first hospital building, a Victorian-style building of the 1890s, and turned it into apartments.',
  look='The 1890s Victorian-style hospital building, now apartments, with the 1930s Art Deco hospital building beside it, also apartments, and the hospital\'s smokestack, kept as a landmark (its boiler house was built in 1927). The old trolley barns on the same hill are now offices and shops. A Metro Historical Commission marker of 1971 tells the hospital\'s story. Interior not checked; private homes.',
  accn='The building is private apartments: see it from the streets of Rolling Mill Hill and from the Rolling Mill Hill Greenway along the Cumberland River. Parking not checked.',
  links=[['Nashville Sites: Nashville General Hospital','https://nashvillesites.org/records/nashville-general-hospital'],['MDHA: Rolling Mill Hill','https://nashville-mdha.org/?p=1564'],['HMdb: Nashville General Hospital marker','https://www.hmdb.org/m.asp?m=147536'],['SeeMidTN: Old General Hospital','https://seemidtn.blogspot.com/2020/09/old-general-hospital-nashville-2015.html']],
  conf='mixed',brick='?'),
N('fort-carleton-site-grand-falls','Fort Carleton site','Grand Falls','nb','fort','marker',47.04696,-67.74188,'site','public','walk','','1791',
  'Thomas Carleton, the first governor of New Brunswick, set up a military post here in 1791 to guard the mail route between Halifax and Quebec City. The post, named for him, also asserted the province\'s claim to the area against American ones, and it was the start of Grand Falls and of its local militia. The town put a plaque on the site in 1991.',
  look='A plaque on a granite base on the median of Broadway Boulevard, where the fort stood. The provincial register says some traces of the post survive in historic buildings next to the site; which ones was not checked.',
  accn='A monument of the Town of Grand Falls (the register names the town as recognising it and as having put up the plaque) on the public median of Broadway Boulevard, the main street; street parking along Broadway.',
  links=[['Canada\'s Historic Places: Fort Carleton Commemorative Site','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=9627']],
  brick='no',bcol='none'),
N('krupp-cannon-grand-falls','Krupp Cannon','Grand Falls','nb','curio','standing',47.0486,-67.73879,'site','public','walk','','1918',
  'A German 77 mm field gun of the First World War, number 8283, captured by the 25th Battalion of the Canadian Expeditionary Force on August 27, 1918, at the Moon Quarry near Chérisy in France, during the Battle of Arras. After the war Ottawa handed out captured guns to towns, and Grand Falls was one of them; the gun has stood on Broadway Boulevard since 1929.',
  look='The cannon on the central median of Broadway Boulevard, between Victoria Street and Church Street.',
  accn='A town-recognised historic place (Grand Falls local register) on the public median of Broadway Boulevard, the main street; street parking along Broadway.',
  links=[['Canada\'s Historic Places: Krupp Cannon','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=9609']],
  brick='?'),
N('amos-bristol-tavern-west-meredith','Amos Bristol Tavern','West Meredith','scho','hotel','standing',42.34887,-75.01258,'area','view','drive','','c. 1800',
  'A tavern built about 1800, where Amos Bristol and his wife Jerusha Pratt served travellers on the Susquehanna Turnpike in the early 1800s. It is a two-storey, five-bay post-and-beam building with walls of wooden planks. It was listed on the National Register in 2000, and the Meredith Historical Society put up a New York State historical marker for it in 2018.',
  look='A two-storey Federal-style wooden building of five bays on a fieldstone foundation, clad in narrow clapboards, with the 2018 roadside marker nearby. A private home being restored by its owners; interior not checked.',
  accn='Private house on County Route 14; see it and the marker from the road only.',
  links=[W('Amos Bristol Tavern'),NR('00001526','National Register record'),['Waymarking: Bristol Tavern marker','https://www.waymarking.com/waymarks/wm11QR6_Bristol_Tavern_West_Meredith_NY'],['Delaware County NY Genealogy and History: Bristol Tavern','https://dcnyhistory.org/tavernbristol.html']],
  brick='?',arch='John Bristol',archw='National Register record: architect "Bristol, John"'),
]

PIN_NOTES={
 'old-city-hospital-rolling-mill-hill-nashville':'The OpenStreetMap building named "Victorian Building" on Rolling Mill Hill; which of the hill\'s buildings it is was matched by that name to MDHA\'s description.',
 'fort-carleton-site-grand-falls':'The position on the Canadian Register\'s map for the site, on the Broadway Boulevard median.',
 'krupp-cannon-grand-falls':'The position on the Canadian Register\'s map for the cannon, on the Broadway Boulevard median.',
 'amos-bristol-tavern-west-meredith':'The position Waymarking gives for the 2018 roadside marker, on County Route 14; the aerial shows the road with a few buildings just south of it there. The position Waymarking gives for the tavern itself, like the National Register point, falls in woods about 110 m to the west, so the pin marks the marker and which of the buildings beside it is the tavern was not settled from the aerial.',
}
