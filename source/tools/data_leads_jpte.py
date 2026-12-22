# December 22, 2026: a "leads" session started by a schedule (PROMPTS.md job 3), sixteen leads from the queue.
# Four stood up as places: the Cheshire Railroad depot at Troy, New Hampshire (a LEADS.md row), Chemung District
# School No. 10 at Lowman, New York (a LEADS.md row), the Indian Queen Tavern and Black's Store at Charlestown,
# Maryland (a note's lead) and the Allen Building in Dallas (a video name). Sources read with page.py, form.py and
# wiki_raw.py; the outcome of every lead is in lead_jpte.py.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_jpte','label':'Leads settled: Troy NH depot, Lowman schoolhouse, Charlestown taverns, Dallas Allen Building','added':'2026-12-22 19:15'}

PLACES=[
N('troy-cheshire-railroad-depot-nh','Cheshire Railroad Depot, Troy','Troy','nhs','rail','standing',42.82455,-72.18438,'site','open','walk','','',
  'The village depot of the Cheshire Railroad, the line from Fitchburg, Massachusetts, to Bellows Falls, Vermont; railway timetables list a station at Troy on the Cheshire Railroad in 1881 and on the Boston and Maine\'s Cheshire Branch into the 1960s. The line is now the Cheshire Recreational Rail Trail. The Troy Historical Society looks after the depot, and a Budd rail diesel car, number 6154, now stands on the depot grounds and is being cleaned up and restored. When the depot was built was not found in any source read.',
  'A small wooden depot with deep bracketed eaves and a brick chimney, painted yellow in a 2021 photograph on Wikimedia Commons, beside the rail trail on Water Street, with the Budd rail car on its grounds. A railroad-station guide calls it completely restored and a historical-society museum. The town\'s page invites visitors to the depot and the car in the society\'s open hours. Not checked on the ground.',
  'A restored village depot on a rail trail, with a Budd rail car beside it.',
  'Run by the Troy Historical Society (Cheshire Railroad Depot, PO Box 593, Troy, NH 03465); the town\'s page gives the hours and says the depot can also be opened by appointment. New Hampshire State Parks list limited parking for the Cheshire Recreational Rail Trail on Water Street next to the depot.',
  [L('Town of Troy: Railroad Depot Committee','https://troy.nh.gov/railroad-depot'),
   L('NH State Parks: Cheshire Recreational Rail Trail','https://nhstateparks.org/find-parks-trails/recreational-rail-trails/cheshire-recreational-rail-trail'),
   L('Nashua City Station: Troy station timetables','https://www.nashuacitystation.org/station/new-hampshire/cheshire/troy/troy/'),
   L('New Hampshire railroad stations: what, where, when','https://www.lightlink.com/sglap3/newhampshire/whatwherewhen.html')],
  conf='mixed',brick='some',bcol='red',hours='1st and 3rd Saturday 10 a.m. to noon; in summer also 2nd and 4th Wednesday 1 to 4 p.m.; or by appointment'),
N('chemung-district-school-no-10-lowman','Chemung District School No. 10','Lowman','wny','school','standing',42.02875,-76.71577,'site','view','drive','','1898',
  'A one-room district schoolhouse of 1898 at Lowman, in the Chemung valley east of Elmira. The National Register record, which listed it in 2008, gives its style as Colonial Revival and its builder as the Welliver Construction Company, and counts it for its architecture and for education.',
  'A small schoolhouse by Old Route 17 at Lowman Road. The Register\'s form was not to be had and no other description was found: interior, present owner and use not checked.',
  'A one-room school of 1898 on the old main road.',
  'At Old New York Route 17 and Lowman Road in the hamlet of Lowman, Town of Ashland. Who owns it and whether it ever opens was not found: look from the road.',
  [W('Chemung District School No. 10'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/08000449')],
  conf='mixed',brick='?',builder='Welliver Construction Co.',archw='National Register record (08000449): "Architects: Welliver Construction Co."'),
N('indian-queen-tavern-blacks-store-charlestown-md','Indian Queen Tavern and Black\'s Store','Charlestown','md','hotel','standing',39.57423,-75.97714,'exact','view','walk','','about 1750',
  'Two mid-18th-century taverns side by side on Market Street in Charlestown, a port chartered in 1742 on the Annapolis to Philadelphia post road at its ferry crossing on the Chesapeake. The Red Lyon, a gambrel-roofed log building on the west, was where the town council met in 1755 by the town minutes; the Indian Queen, a two-storey frame tavern beside it, is one of the several places on the eastern seaboard said to have had George Washington as a guest. In 1830 the Indian Queen passed by marriage to Major John Nelson Black, who made it a house, and two decades later the family took the Red Lyon too, which was then known as Black\'s Store. When Elkton overtook Charlestown about 1800 the town stopped growing, which is why so much of it is left.',
  'The two buildings stand on a bank behind picket fences. The Indian Queen is a thirty-foot-square post-and-beam house with brick nogging, wide shiplap boards with beaded edges, a great central chimney, a galleried front porch and a Victorian roof with a fleur-de-lis dripboard. The Red Lyon is of hewn poplar logs under siding, with a later 18th-century rear wing. Behind them, round a court, are a log kitchen, a spring house and a two-storey smokehouse of stone below and brick above. Both are private; the interior was described in 1975 and not checked since.',
  'A pair of colonial taverns on the old post road.',
  'Private houses at 322 Market Street (Maryland Route 267) in Charlestown: look from the street.',
  [W("Indian Queen Tavern and Black's Store"),
   L('Maryland Historical Trust: National Register properties (CE-127, CE-128)','https://apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=268'),
   L('National Register form, 1975 (NPGallery)','https://npgallery.nps.gov/GetAsset/46cfa7ef-346d-460b-9e08-4ea73be19cd0')],
  brick='?'),
N('allen-building-dallas','Allen Building','Dallas, Texas','tx','civic','standing',32.78014,-96.79652,'exact','view','walk','','1925–1926',
  'An eighteen-storey office building at Commerce and Ervay streets, put up by Dallas County Judge Archibald C. Allen and the Allen Investment Company. It was planned as a 320-room hotel, but on March 1, 1925, weeks before work was to start, the plans were changed to an office building of 357 offices, each on an outer wall with at least two windows, and James N. McCammon became the architect. It opened formally on August 2, 1926, and was made a Dallas Landmark.',
  'The base (floors one to four) and the top floor are faced in terra cotta and the shaft between in brick, the three-part division of the Commercial Style; the entrance on Ervay Street is two round arches rising to the second floor, flanked by three shields. The windows were replaced in the late 1970s and the ground floor has newer shopfronts. Interior not checked.',
  'A 1926 skyscraper that was meant to be a hotel.',
  'Privately owned building at 1700 Commerce Street, downtown Dallas: look from the street.',
  [L('City of Dallas, Historic Preservation: Allen Building','https://dallascityhall.com/departments/sustainabledevelopment/historicpreservation/Pages/Allen-Building.aspx'),
   L('Dallas Landmark nomination, 2014 (PDF)','https://dallascityhall.com/departments/sustainabledevelopment/historicpreservation/HP%20Documents/Landmark%20Structures/Allen%20Building%20Landmark%20Report.pdf')],
  brick='?',arch='James N. McCammon',archw='Dallas Landmark nomination (2014): "Architect original construction: James N. McCammon"; the first hotel design was by The Midwest Company'),
]

PIN_NOTES={
 'troy-cheshire-railroad-depot-nh':'OpenStreetMap point for the Troy Railroad Depot; on the aerial it is on a small red-roofed building beside the rail trail.',
 'chemung-district-school-no-10-lowman':'Moved from Wikipedia\'s coordinate, which is on the crossroads, about 25 m south-west onto the small building beside the road on the aerial; that it is the schoolhouse is taken from its place at the corner.',
 'indian-queen-tavern-blacks-store-charlestown-md':'ArcGIS address point for 322 Market Street, Charlestown; on the aerial it falls on a house among trees on the north side of Market Street, where the Register coordinate also lies.',
 'allen-building-dallas':'ArcGIS address point for 1700 Commerce Street, Dallas; on the aerial it falls on the tall block at the corner.',
}
