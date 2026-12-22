# December 22, 2026: places taken from the leads queue (a name heard in a walk-through video, a session note's lead and a
# row of the leads list), each checked in sources opened for this batch. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_whfw','label':"Leads: Kaufmann's in Pittsburgh, a Hudson foundry and an Alberta ranch house",'added':'2026-12-22 08:51'}

PLACES=[
N('kaufmanns-department-store-pittsburgh',"Kaufmann's Department Store and Clock (Kaufmann's Grand on Fifth)",'Pittsburgh','paw','bank','standing',40.43979,-79.99827,'site','view','walk','','1898–',
  "The flagship of Kaufmann's, the Pittsburgh department store founded by the Kaufmann brothers in 1871, on the corner of Fifth Avenue and Smithfield Street. The Pittsburgh History & Landmarks Foundation lists the store and its clock as a landmark (1981), with building dates of 1898 and 1913 and the architects Charles Bickel and Janssen & Abbott; Wikipedia says the store was built in 1887 and gives Bickel alone. Its corner clock was the city's meeting place ('meet me under Kaufmann's clock'): the first, a free-standing four-faced clock, went up in 1887, and the store marked the clock's hundredth year in 2013. Kaufmann's became Macy's in 2006; Macy's closed the store on September 20, 2015 and sold it to Core Realty, which named it Kaufmann's Grand on Fifth. The upper floors have been made into 311 apartments.",
  "The big store block on the corner of Fifth Avenue and Smithfield Street, with the bronze clock on the corner. Kaufmann's plaques were still on the building in 2006 (Wikipedia). Inside not checked.",
  "Pittsburgh's old meeting place under the clock.",
  "Privately owned, now apartments with shops and a hotel planned on the lower floors; look from the public sidewalks of Fifth Avenue and Smithfield Street. Downtown street and garage parking.",
  [W("Kaufmann's"),W('List of Pittsburgh History and Landmarks Foundation Historic Landmarks')],
  conf='mixed',th=None,thn=None,brick='no',bcol='maybe',hours='',arch='Charles Bickel; Janssen & Abbott',
  archw="The Pittsburgh History & Landmarks Foundation landmark list on Wikipedia gives 'Charles Bickel and Janssen & Abbott' for the 1898 and 1913 building; the Kaufmann's article names Charles Bickel."),
N('railway-steel-spring-foundry-hudson','Railway Steel Spring Company Foundry and Sand House','Hudson','hud','industry','standing',42.2519,-73.7985,'area','view','walk','','1905–',
  "A foundry and its sand house built in 1905 for the Railway Steel Spring Company, to the design of the Hudson architect Henry S. Moule. The state's review board recommended them for the State and National Registers in March 2026 as exceptionally intact early twentieth-century foundry buildings that together show every space and process a metal-casting works needed. The Register list calls the building the last intact rail-related industrial building left near Hudson's station; it later housed several rail-related firms.",
  "Red brick buildings with arched windows and a long raised roof light along the ridge (a 2026 photograph on Wikimedia Commons), close to Hudson's station. Inside not checked; the nomination itself was not read.",
  '',
  "Owner not checked; treat it as private and look from the public streets near Hudson's Amtrak station, where there is parking.",
  [W('National Register of Historic Places listings in Columbia County, New York'),
   L('New York State Parks: 25 nominations for the State and National Registers (via NYSTIA)','https://www.nystia.org/news/new-york-state-parks-announces-25-nominations-for-state-and-national-registers-of-historic-places'),
   L('NYS Historic Review Board, minutes of March 12, 2026 (PDF)','https://parks.ny.gov/sites/default/files/2026-06/202nd%20SRB%20Meeting%20Minutes%20-%20March%2012%2C%202026.pdf')],
  conf='',th=None,thn=None,brick='yes',bcol='red',hours='',arch='Henry S. Moule',
  archw="New York State Parks' nomination announcement: 'designed by local architect Henry S. Moule'."),
N('drewry-house-cowley','Drewry House (Glen Ranche)','Cowley','ab','house','standing',49.6045,-114.121,'area','view','drive','','1910–',
  "A two-storey ranch house of rough-faced sandstone quarried nearby, built in 1910 by the local stonemasons Tom Iredale and William Lighthart for John Climie Drewry, a Toronto journalist who came west in 1905 and in 1909 bought the land for his Glen Ranche, where he raised Percheron horses and Holstein cattle. After his death in 1914 his brother Andrew and sister Mary ran the ranch; the farm was sold to Reners' Farm Limited in 1972. Alberta made it a Provincial Historic Resource in 1993 as a rare rural stone house in the English stone-building tradition.",
  "A plain two-storey house of semi-coursed rough sandstone with a hipped roof and window bays on its west and south sides, on the north bank of the Crowsnest River. Inside not checked.",
  '',
  "On a private working farm: no source read says the public may visit. Look only from a public road; the aerial shows a gravel road passing just north of the farmyard, but whether the house can be seen from it, and whether that road is public, was not checked.",
  [L('Canadian Register of Historic Places: Drewry House','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=5890'),W('List of historic places in Southern Alberta')],
  conf='',th=None,thn=None,brick='no',bcol='none',hours='',builder='Tom Iredale; William Lighthart',
  archw="Canadian Register of Historic Places: 'erected by local stonemasons Tom Iredale and William Lighthart'."),
]

PIN_NOTES={
 'kaufmanns-department-store-pittsburgh':'Address lookup of 400 Fifth Avenue, Pittsburgh; the aerial shows the pin on the large store block on the corner of Fifth Avenue and Smithfield Street.',
 'railway-steel-spring-foundry-hudson':'Coordinate from the National Register list on Wikipedia; the aerial shows it on a group of industrial buildings beside the railway tracks south of the station. Photographs taken inside the Basilica Hudson hall were made within 40 m of this point while the photograph of the foundry was made about 80 m away, so the pin may sit on the neighbouring building: it marks the area only.',
 'drewry-house-cowley':'Coordinate from the Wikipedia list of historic places in Southern Alberta. The aerial shows a farm lane loop just south of a gravel road, with a small building and a larger one about 60 m to the southeast, and the Crowsnest River beyond; which is the stone house could not be told, so the pin marks the area only.',
}
