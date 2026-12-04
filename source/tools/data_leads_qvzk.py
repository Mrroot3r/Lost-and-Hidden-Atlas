# December 3, 2026: five places taken from the leads queue and each checked in sources opened for this batch: the
# National Register record and form for the Warren Guard Station and for Harmony Church, the Forest Service's Warren
# Auto Tour page, Wikipedia, the Delaware Public Archives' marker page for Harmony United Methodist Church, Parks Canada's
# designation pages and Hydro-Quebec's tour page for Beauharnois, Parks Canada's federal heritage page and
# Lighthousefriends.com for East Ironbound, and the City of Concord's marker text, the Concord Insider and Patch for the
# Walker School. Nothing in an entry comes from a video or a lead row.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_qvzk','label':'Leads: Warren Guard Station, Harmony Church, Beauharnois, East Ironbound light, Walker School','added':'2026-12-03 23:51'}

PLACES=[
N('warren-guard-station-id','Warren Guard Station (Building 1206)','Warren','id','landmark','standing',45.26295,-115.67410,'area','public','drive','','1934',
  "A small Forest Service office and storeroom built by the Civilian Conservation Corps in 1934 at Warren, an old gold-mining town deep in the Payette National Forest. The Register form calls it one of the first CCC projects in Idaho. It was built to a standard Forest Service plan for the region and was still in use when it was listed in 1994.",
  look="A one-storey frame cabin with a temple front: columns with capitals, six-over-six windows and a metal gable roof, clad in Shevlin siding milled to look like logs. The form names three more old buildings on the station, among them a peeled-log barn. The Forest Service says the guard station holds a small historic display on the area's prehistory and mining days; when it is open was not found. Interior not checked.",
  hook="A CCC cabin in siding that only pretends to be logs.",
  accn="Federal land (the Register form gives the owner as public, federal), managed by the Payette National Forest on the southwest side of the Warren Wagon Road (Forest Highway 21) in Warren, about 45 minutes north and east of McCall by the Forest Service's count. Seen from the road. Warren has an old-town walking tour; the Forest Service's McCall Ranger District has the auto tour and pamphlets. Hours of the display not checked; the road over the mountains may be closed in winter (not checked).",
  links=[L('National Register record 94000271','https://npgallery.nps.gov/AssetDetail/NRIS/94000271'),
         L('National Register form (Park Service)','https://npgallery.nps.gov/GetAsset/3953ed97-820a-4be8-8297-bfb910e0308d'),
         L('Payette National Forest: Warren Auto Tour','https://www.fs.usda.gov/r04/payette/recreation/warren-auto-tour'),
         W('Warren Guard Station, Building 1206')],
  brick='no',bcol='none',builder='Civilian Conservation Corps',
  archw="National Register form 94000271: 'Builder: Civilian Conservation Corps'; built to the Forest Service's Region 4 standard plan No. 51"),
N('harmony-church-millsboro','Harmony Church (Harmony United Methodist Church)','Millsboro','de','worship','standing',38.60605,-75.21877,'exact','view','drive','','1818; 1891 or 1940–1943',
  "A Methodist congregation organized in 1818 among the Nanticoke families east of Millsboro; it bought its first half acre for a meeting house in 1819. Before 1888 it served all the Nanticoke families of the community, until a bitter dispute over hiring a Black minister led many to leave and form what became the Indian Mission Church. When the building was built is not settled: the Register and Wikipedia give a late-19th-century church of 1891, while the Delaware Public Archives' marker says a new church went up beside Harmony Cemetery in 1891 and that the present church was begun in 1940, its cornerstone laid on September 13, 1942 and its first service held on April 18, 1943.",
  look="A Gothic church with a crenellated two-storey tower at the corner, lancet windows (the front one with Y-tracery) with coloured glass borders, a lower wing and a newer wing on the west side, as the 1979 Register form describes it; then covered in asbestos siding on a rock-faced block foundation. The state marker SC-187 stands at the church. Interior not checked.",
  hook="The church a community split over in 1888.",
  accn="An active United Methodist church at 27270 John J. Williams Highway (Route 24) east of Millsboro: seen from the road and the church's own lot. Service times not checked. The Indian Mission Church and the Nanticoke Indian Center are nearby on the same road.",
  links=[L('Delaware Public Archives: Harmony United Methodist Church (marker SC-187)','https://archives.delaware.gov/delaware-historical-markers/harmony-united-methodist-church/'),
         L('National Register record 79003308','https://npgallery.nps.gov/AssetDetail/NRIS/79003308'),
         L('National Register form (Park Service)','https://npgallery.nps.gov/GetAsset/f0ad20b4-6b25-4801-aad3-1e6322d131ba'),
         W('Harmony Church')],
  conf='mixed',brick='?',hours='?'),
N('beauharnois-power-station-qc','Beauharnois Generating Station (Beauharnois Power Development)','Beauharnois','qc','industry','standing',45.31389,-73.90889,'site','open','drive','','1929–1932; enlarged to 1961',
  "A hydro-electric power station across the head of the Beauharnois canal, begun in 1929 by the Beauharnois Light, Heat and Power Company and on line in 1932, though the Depression kept it from reaching its planned size. The canal was enlarged and the plant extended between 1948 and 1961, and it now stretches about 900 metres across the canal with 38 generating units by Parks Canada's count. It was made a National Historic Site of Canada in 1990 as the symbol of Quebec's entry into the technological age.",
  look="A very long Art Deco powerhouse (Parks Canada and Hydro-Quebec both say Art Deco), its later sections built to match the first. Hydro-Quebec gives free guided tours on foot, with some stairs, through the station; the plant was refurbished between 1994 and 2021.",
  hook="A 900-metre Art Deco powerhouse you can tour for free.",
  accn="Run by Hydro-Quebec. Tours are free but must be booked at least 24 hours ahead by telephone (1 800 365-5229); English tours may be had on request. Visitors with some medical implants may not go into the station itself. The guide gives the address as 80 boulevard de Melocheville, Beauharnois; where to park was not checked. Hours from Hydro-Quebec's tour page.",
  links=[L('Parks Canada: Beauharnois Power Development National Historic Site','https://pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=592'),
         L('Hydro-Quebec: Beauharnois generating station tours','https://hydroquebec.com/facility-tours/tours-general-public/beauharnois-monteregie.html'),
         L('Quebec museums guide: Beauharnois generating station','https://musees.qc.ca/en/museums/guide/beauharnois-generating-station.html'),
         W('Beauharnois generating station')],
  brick='?',hours='Tours mid-June to end of August daily at 9:30 a.m., 11:15 a.m., 1 p.m. and 2:45 p.m.; September to mid-June Saturdays at the same times; booking needed'),
N('east-ironbound-lighthouse-ns','East Ironbound Island Lighthouse','East Ironbound Island','ns','light','standing',44.4395,-64.0832,'area','boat','boat','','1870–',
  "A lighthouse and keeper's house in one wooden building, built in 1870 and first lit in January 1871 at the highest point of East Ironbound Island, at the eastern entrance to Mahone Bay. It replaced a light of 1867 on the island's south-east end that was lost on the night of January 3, 1870. Lighthousefriends.com says it is the only one left standing of several church-like lighthouses of 1871 in Nova Scotia. Three generations of the Finck family kept it until it was automated in 1990, and it is a Recognized Federal Heritage Building.",
  look="A two-storey gable-roofed house in white-painted shingles on a stone foundation, with a square two-storey light tower rising from one gable end, topped by an eight-sided cast-iron lantern with a railed gallery.",
  hook="A lighthouse built like a country church on a family's island.",
  accn="Owned by the Canadian Coast Guard and still a working light. Lighthousefriends.com says it is best seen by boat, and that a distant view is possible from New Harbour Road near New Harbour. Whether anyone may land on the island was not checked: do not land without asking.",
  links=[L('Parks Canada: East Ironbound Combined Lighthouse and Dwelling','https://www.pc.gc.ca/apps/dfhd/page_fhbro_eng.aspx?id=11739'),
         L('Lighthousefriends.com: East Ironbound Island Lighthouse','https://lighthousefriends.com/light.asp?ID=1675')],
  brick='no',bcol='none'),
N('walker-school-concord-nh','Walker School','Concord','nhs','civic','standing',43.21483,-71.54268,'exact','view','walk','','1910 or 1915',
  "Concord's last school of a wave of eleven built in twenty-five years, on Church Street across from the Old North Cemetery, on a lot where an earlier Walker School stood from 1873. The City's marker gives 1915 and the Concord Insider 1910 for the building. It was designed by the Concord-born architect Huse Templeton Blanchard of New York and built by the Hutchinson Building Company of Concord. The school closed in June 2012, and in 2013 Binnie Media bought it at auction for its radio and television headquarters.",
  look="A large school in a plain version of the Beaux-Arts style (the City's marker), its outside brick made locally to look like 'Harvard' brick, with brick bearing walls and terra-cotta partitions inside (the Concord Insider). Its present use was not checked. Interior not checked.",
  hook="The 1910s school that became a television station.",
  accn="Privately owned: seen from the public sidewalks of Church Street and North State Street. Street parking (no particular spot checked). The Old North Cemetery across the street is open to the public.",
  links=[L('City of Concord: marker text for 4 Church Street (Walker School)','https://www.concordnh.gov/DocumentCenter/View/14234/11_4-Church-Street'),
         L('Concord Insider: School constructed on historic lot','https://www.theconcordinsider.com/?p=56829'),
         L('Concord Insider: 1900, Old Walker School','https://theconcordinsider.com/?p=58990'),
         L('Patch: Binnie gets Walker School for $900K','https://patch.com/new-hampshire/concord-nh/binnie-gets-walker-school-for-900k')],
  conf='mixed',brick='yes',bcol='red',arch='Huse Templeton Blanchard',builder='Hutchinson Building Company',
  archw="City of Concord marker text for 4 Church Street: 'Huse Templeton Blanchard of New York City to prepare plans and local contractor Hutchinson Building Company to construct the school'"),
]

PIN_NOTES={
 'warren-guard-station-id':"Wikipedia's coordinate fell in woods about 600 m from the road. The corrected position in the Register form falls in trees just south-west of the road through Warren; the pin is on the Warren Wagon Road beside the buildings there. Which building is the guard station could not be picked out on the aerial.",
 'harmony-church-millsboro':"Address lookup (ArcGIS) for 27270 John J. Williams Highway; within 30 m of the National Register point; checked on the aerial.",
 'beauharnois-power-station-qc':"Wikipedia's coordinate, on the powerhouse across the canal; checked on the aerial. The address lookup for the tour reception fell in the water, so no parking point is given.",
 'east-ironbound-lighthouse-ns':"A position written down with the lead, near the middle of the island (Lighthousefriends.com puts the light near the centre of the island). On the aerial the pin is in open ground on the island's top and the light could not be picked out, so it marks the area only.",
 'walker-school-concord-nh':"Address lookup (ArcGIS) for 4 Church Street; checked on the aerial.",
}
