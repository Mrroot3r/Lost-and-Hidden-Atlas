# December 9, 2026: places taken from the leads queue (rows of the leads list and earlier notes), each checked in
# sources opened for this batch. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_jtzy','label':'Leads: an iron foundry, a log blockhouse, a crossroads house and a fur-trade fort','added':'2026-12-09 22:58'}

PLACES=[
N('leeds-iron-foundry-new-orleans','Leeds Iron Foundry building (Leeds-Davis Building)','New Orleans','la','industry','standing',29.94283,-90.06777,'exact','open','walk','','1852',
  "The three-storey warehouse and showroom of the Leeds Iron Foundry, built in 1852 to designs by James Gallier Jr. of the firm Gallier and Turpin (SAH Archipedia; New Orleans Historical credits Gallier, Turpin and Company and dates it to the 1850s). The foundry itself, founded in 1824 or 1825 (the two sources differ), was the second largest in the South before the Civil War; it made steam engines, boilers and sugar and sawmill machinery, and built the submarine Pioneer in 1861. The Preservation Resource Center of New Orleans bought the endangered building in 1998, renovated it and has had its headquarters there since 2000. Listed on the National Register in 1976.",
  "A Gothic Revival front on Tchoupitoulas Street whose cast-iron window tracery, hood mouldings and clustered columns on the ground floor were made by the foundry itself, as an advertisement for its work (SAH Archipedia). Interior not checked.",
  accn="Owned by the Preservation Resource Center of New Orleans, which uses it as its headquarters. New Orleans Historical says it is open to the public; the center's own site could not be opened when this was written, so no hours are given. Street parking in the Warehouse District.",
  hours='?',
  arch='Gallier and Turpin',archw="SAH Archipedia: designed by James Gallier Jr. for the firm Gallier and Turpin; New Orleans Historical: designed and built by Gallier, Turpin and Company",
  links=[L('SAH Archipedia: Leeds-Davis Building (Leeds Iron Foundry)','https://sah-archipedia.org/node/81285'),
         L('New Orleans Historical: Leeds Iron Foundry','https://neworleanshistorical.org/items/show/1047'),
         L('National Park Service: Leeds Iron Foundry, 76000970','https://npgallery.nps.gov/AssetDetail/NRIS/76000970')],
  conf='mixed',brick='no',bcol='maybe'),

N('fort-yamhill-blockhouse-dayton','Fort Yamhill Blockhouse, Courthouse Square Park','Dayton, Oregon','or','fort','standing',45.22111,-123.07639,'site','public','walk','','1856; moved 1911',
  "A two-storey log blockhouse built by the U.S. Army in March and April 1856 at Fort Yamhill, on the edge of the Grand Ronde Reservation; Lieutenant Philip Sheridan finished it (Oregon Encyclopedia). It served the fort until 1866, then was moved to the Grand Ronde agency and used as a jail and storehouse. By 1910 it was falling apart, and in 1911 John G. Lewis of Dayton got federal leave to take it about thirty miles to Dayton's Courthouse Square Park, where it was rebuilt and dedicated on August 13, 1912, as a memorial to Joel Palmer (City of Dayton; HMdb). It is one of the few buildings left from the years of war and treaties with the Native people of western Oregon.",
  "A 20-by-20-foot blockhouse of squared logs whose upper storey is turned on the diagonal over the lower one, so rifles could fire from eight sides through the loopholes (HMdb marker). It stands in the town square among old firs and oaks, with interpretive panels. Interior not checked.",
  accn="Courthouse Square Park is a city park in downtown Dayton (City of Dayton). Park hours not checked. Street parking round the square. The fort's own site, near Grand Ronde, is the Fort Yamhill State Heritage Area, a separate place.",
  links=[L('Oregon Encyclopedia: Fort Yamhill Blockhouse','https://oregonencyclopedia.org/articles/joel_palmer_block_house'),
         L('City of Dayton: History of Courthouse Square Park','https://www.daytonoregon.gov/page/parks_courthouse_history'),
         L('HMdb: Courthouse Square Park marker','https://www.hmdb.org/m.asp?m=114311'),
         W('Courthouse Square Park'),W('Fort Yamhill')],
  brick='no',bcol='none'),

N('jug-tavern-ossining','Jug Tavern (Davids-Garrison House)','Ossining','midh','landmark','standing',41.14481,-73.86393,'site','view','walk','','c. 1758–1760; rebuilt 1883',
  "A frame house at the old crossroads hamlet of Sparta, on the first line of the Albany Post Road, built for the tenant farmer Charles Davids between about 1758 and 1760; its stone foundation and part of its frame are thought to be the oldest work in the village (Wikipedia, from the Register nomination and the owners' history). Whether it was ever a tavern is not known: the name Jug Tavern is first found in 1947, and it was also called the Grapevine Inn. Michael Geisler bought it in 1882 and rebuilt it almost as it was; his family kept it until 1974. It was listed on the National Register in 1976, passed to the nonprofit Jug Tavern of Sparta in 1986, and was restored by 1991.",
  "A clapboarded house of six bays built into a slope, so its stone foundation shows on the east and it looks two and a half storeys high, with a long balustraded porch across the second storey and one chimney. Inside, the finishes are modern; only part of the old mortise-and-tenon frame survives (Wikipedia, from the nomination).",
  accn="Owned by the Jug Tavern of Sparta, Inc., a nonprofit, at 74 Revolutionary Road at Rockledge Avenue; see it from the street. The group runs monthly Sunday walking tours of the Sparta neighbourhood, which its site says resume in April 2027, and talks listed on its events page.",
  links=[W('Jug Tavern'),L('Jug Tavern of Sparta','https://www.jugtavern.org/'),L('Jug Tavern of Sparta: events','https://www.jugtavern.org/events')],
  brick='?'),

N('fort-assiniboine-ab','Fort Assiniboine National Historic Site and museum','Fort Assiniboine','ab','fort','marker',54.33359,-114.77369,'site','open','drive','','1823–1877',
  "The Hudson's Bay Company built a fur-trade post here on the Athabasca River in 1823 (Parks Canada). Once a pack trail from Edmonton House was cut in 1824 and 1825, it became the point where goods carried overland were put on the river for the Athabasca and Yellowhead passes, a link in the main route across the West. The post was used until 1877 (Woodlands County); it burned after the company left it (Wikipedia). The ground was named a National Historic Site in 1935 for its archaeological value.",
  "Nothing of the post stands. In the hamlet are the cairn and plaque of the historic site and, just east of them beside the Legion hall, the Fort Assiniboine Museum, a building in the style of a Hudson's Bay post with exhibits on the fort and the district (Canadian Register; Woodlands County).",
  accn="The museum is run with Woodlands County, at 24 State Avenue; hours from the county's museum page for the 2026 season. When it is closed, appointments may be possible (the page gives telephone numbers). The cairn stands in the open.",
  hours='Weekends from May 30 to June 30; July 1 to August 31; and the September long weekend: 11 a.m. to 5 p.m. (2026 season)',
  links=[L('Woodlands County: Fort Assiniboine Museum','https://woodlands.ab.ca/p/fort-assiniboine-museum'),
         L('Parks Canada: Fort Assiniboine National Historic Site','https://pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=6'),
         L('Canadian Register: Fort Assiniboine NHS (pictures)','https://historicplaces.ca/en/rep-reg/image-image.aspx?id=17704'),
         W('Fort Assiniboine')],
  brick='?'),
]

PIN_NOTES={
 'leeds-iron-foundry-new-orleans':'Address lookup for 923 Tchoupitoulas Street, which matches the Register point (29.94279, -90.06802).',
 'fort-yamhill-blockhouse-dayton':"Wikipedia's coordinate for Courthouse Square Park; the blockhouse is in the park.",
 'jug-tavern-ossining':"Address lookup for 74 Revolutionary Road, the owners' address: about 30 m north-west of the Register point, which falls in the road junction; the aerial shows the house under trees on that corner.",
 'fort-assiniboine-ab':'Address lookup for 24 State Avenue, the address Parks Canada gives for the plaque and the museum.',
}
