# December 24, 2026: leads from the queue (tools/leadq.py), a scheduled leads run.
# Sources: Wikipedia read as raw text, National Register records and forms (npgallery), the VA's page for Finn's Point,
# and the Star Island Corporation's visit page.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_rzsb','label':'Leads: Finn\'s Point, Star Island, the Goshen Turnpike and Marion','added':'2026-12-24 06:58'}

VA='https://www.cem.va.gov/cems/nchp/finnspoint.asp'
PHA14A='https://cloud-1de12d.b-cdn.net/media/original/b914b766e7041a61d6c3d92f97f75fc9.pdf'
PHA14J='https://cloud-1de12d.b-cdn.net/media/original/fe52607bf0d04c5283cb4c74e5e1cc7d.pdf'

PLACES=[
N('finns-point-national-cemetery','Finn\'s Point National Cemetery','Pennsville Township','njs','burial','standing',39.6111,-75.5556,'site','public','drive','cemeteries','1863–',
  'Land bought by the government for a battery to guard Philadelphia became, by 1863, the burying ground for Confederate prisoners who died at Fort Delaware across the river. The 2,436 of them lie in one common grave in the northwest corner, beside 135 Union soldiers who died guarding the prison camp. It was made a national cemetery on October 3, 1875, after Virginia\'s governor complained of the state of the graves.',
  'An 85-foot obelisk of granite and concrete, put up by the government in 1910, carries bronze tablets with the prisoners\' names; the Union monument of 1879 stands for the guards. Wikipedia says the common grave still shows as a large hollow near the obelisk. Thirteen white marble stones mark German prisoners of the Second World War. The VA describes stone walls round the ground and a stone superintendent\'s lodge with contrasting quoins.',
  'Two and a half thousand prisoners of war under one obelisk in the marsh.',
  'US Department of Veterans Affairs, run from Washington Crossing National Cemetery. 454 Fort Mott Road, at the north end of the old Fort Mott reservation, next to Fort Mott State Park and surrounded by wildlife refuge. The VA gives visiting hours as daily from 8 a.m. to sunset; no firearms on VA ground. A small parking area is at the gate on Fort Mott Road.',
  [W('Finn\'s Point National Cemetery'),L('US Department of Veterans Affairs: Finn\'s Point National Cemetery',VA)],
  th=[39.61047,-75.55547],thn='Fort Mott Road, at the cemetery gate',brick='?',hours='Daily 8 a.m. to sunset'),

N('isles-of-shoals-star-island','Star Island and the Isles of Shoals','Rye','nhl','town','standing',42.97667,-70.61389,'area','boat','boat','hotels','1715–',
  'A cluster of rocky islands ten miles out, split between New Hampshire and Maine. Fishermen moved from Hog Island (now Appledore) to Star Island from 1680, and New Hampshire made it the township of Gosport in 1715; the islanders were taken off to Rye in the Revolution and the islands stood nearly empty until summer hotels came in the mid-1800s: the Appledore House on Appledore, the Mid-Ocean House on Smuttynose and the Oceanic Hotel on Star. The poet Celia Thaxter grew up here, and Smuttynose was the scene of the murders of 1873.',
  'On Star Island: the Oceanic Hotel, still used for summer conferences, the stone Gosport Chapel of 1800, other buildings of the old village, and a monument of 1864 to John Smith\'s visit of 1614. Smuttynose has two old dwellings kept by a volunteer group; Appledore is a marine laboratory. The district is on the National Register (80000419). Interiors not checked.',
  'A fishing township ten miles out to sea, with its stone chapel of 1800.',
  'Star Island belongs to the Star Island Corporation, which welcomes day visitors in season. Day boats run from Portsmouth (Isles of Shoals Steamship Company) and Rye (Island Cruises); the Corporation says to check that a trip includes time ashore on Star Island, that visits are seasonal, and to keep to the paths. Boat schedules not checked. Cedar Island is private; the other islands were not checked for landing.',
  [W('Isles of Shoals'),W('Star Island (New Hampshire)'),L('Star Island Corporation: visit','https://starisland.org/visit/')],
  conf='mixed',brick='?',apart='isles-of-shoals-light-white-island: the lighthouse stands on White Island; this entry is the village on Star Island'),

N('john-tears-inn-wallkill','John Tears Inn','Wallkill','midh','tavern','standing',41.49976,-74.37292,'exact','view','drive','','c. 1790; 1824',
  'A house of about 1790 on the Goshen Turnpike, halfway between Bloomingburg and Goshen, which John Tears bought in 1793. When his father died in 1824 he took out a tavern licence, and the Federal addition, with its fine entrance, moulded woodwork and marbled fireplaces, is thought to date from then. It passed through several families after his death in 1840 and became a farm.',
  'The inn and, Wikipedia says, many of the later farm buildings stand on the property, with the old stepping stone for getting down from a carriage. Interior not checked.',
  'A turnpike tavern of the 1820s halfway between Bloomingburg and Goshen.',
  'A private home: see it from the Goshen Turnpike only. 1224 Goshen Turnpike, between Circleville and Scotchtown.',
  [W('John Tears Inn'),L('National Register record: John Tears Inn','https://npgallery.nps.gov/AssetDetail/NRIS/97000940')],
  brick='no',bcol='none'),

N('king-sledge-house-marion-al','King-Sledge House','Marion','al','house','standing',32.6273,-87.3245,'site','view','walk','','c. 1835',
  'A raised cottage of about 1835 that was the home of General E. D. King, a planter and statesman and a trustee of Howard College, the Baptist college that began in Marion. A Victorian porch was added later.',
  'A story-and-a-half frame house over a full basement, with chimneys on the outside, a wraparound porch with sawn posts and railings, and a double door with transom and sidelights. Interior not checked.',
  '',
  'A private home in the West Marion historic district: see it from West Clay Street only.',
  [L('National Register form: West Marion Historic District','https://npgallery.nps.gov/GetAsset/3b986480-2c2f-4402-963d-92dc8f40c9d0')],
  brick='?'),

]

PIN_NOTES={
 'finns-point-national-cemetery':'Wikipedia\'s coordinate for the cemetery, inside the walled ground on the aerial; the parking point is a lot mapped in OpenStreetMap on Fort Mott Road at the gate.',
 'isles-of-shoals-star-island':'Wikipedia\'s coordinate for Star Island; on the aerial it falls among the village buildings beside the big hotel, not on one building.',
 'john-tears-inn-wallkill':'The address 1224 Goshen Turnpike found by the geocoder; on the aerial the pin sits on the house at the fork of the turnpike. Wikipedia\'s coordinate is about 1 km south.',
 'king-sledge-house-marion-al':'The geocoder\'s point for 309 Clay Street; on the aerial it falls on a house set well back from the street.',
}
