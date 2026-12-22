# December 22, 2026: places finished from the leads queue (tools/leadq.py, sixteen leads handed out to a scheduled session).
# Every fact below comes from a page opened in this session: Wikipedia read as raw text, the Michigan History Center's
# pages, the Forty Mile Point Lighthouse Society's pages and the Speedwell Forge bed and breakfast's own page.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_zfdt','label':'Leads finished: Lake Huron lights, Hartwick Pines, Speedwell Forge','added':'2026-12-22 20:59'}

PLACES=[
N('forty-mile-point-light-rogers-city','Forty Mile Point Light','Rogers City (Presque Isle County)','mi','light','standing',45.48617,-83.91366,'exact','open','drive','','1896–1897',
  'A brick light station on the Lake Huron shore, put up in 1896 roughly halfway between the lights at Old Mackinac Point and Thunder Bay, at a cost of $25,000. It is a two-storey duplex for the keeper and his assistant, mirror-image apartments on either side of a square tower 52 feet high with a cast-iron lantern. The society that cares for it says construction was finished by November 12, 1896 and the first keeper lit it on April 30, 1897; Wikipedia gives the first lighting as April 1, 1897. It was automated in 1969 and still shows a light.',
  'The lighthouse and keepers\' house, with the wooden barn built in 1896 to house the work crew (now the gift shop), the fog signal building, and the pilot house of the steamer Calcite (1912), moved here and restored. Half of the house is a museum. The society says the walls are two skins of brick with an air space between.',
  '',
  'Owned by Presque Isle County, in its Lighthouse Park, 7323 US 23 North, about 7 miles north of Rogers City; the museum and gift shop are run by the 40 Mile Point Lighthouse Society. The park and grounds are open all year, 8 a.m. to sunset; parking inside the park. Museum admission is free. Do not turn at 40 Mile Point Avenue: the park entrance is a little further on, marked with a brown sign. Hours from the society\'s About page.',
  [W('Forty Mile Point Light'),
   L('40 Mile Point Lighthouse Society: About','https://fortymilepointlighthouse.org/about/'),
   L('40 Mile Point Lighthouse Society: History','https://fortymilepointlighthouse.org/history/'),
   L('40 Mile Point Lighthouse Society: How to find the lighthouse','https://fortymilepointlighthouse.org/')],
  conf='mixed',th=[45.48575,-83.91311],thn='Lighthouse Park parking loop, off US 23',brick='?',
  hours='Memorial Day weekend to mid-October: Tuesday to Saturday 10 a.m. to 4 p.m., Sunday 12 to 4 p.m., closed Mondays. Grounds all year, 8 a.m. to sunset'),

N('tawas-point-light','Tawas Point Light','East Tawas (Iosco County)','mi','light','standing',44.25377,-83.44954,'exact','open','walk','','1876–1877',
  'The second lighthouse on Tawas Point. The first, of 1853, was left more than a mile inland as sand built the point out, and Congress paid for a new light in 1875. The Michigan History Center gives 1876 for it; Wikipedia says it was finished in 1877. The point has grown again since, and in 2016 the Coast Guard turned off the light in the tower and put a modern light on a pole at the tip of the point.',
  'The tower and keeper\'s house, now a museum, with the original fourth-order Fresnel lens still in the tower. Volunteer keepers give guided tours, and visitors may climb the 85 steps of the tower. Wikipedia adds that the Coast Guard planned to remove the lens in 2015 and left it after public comment.',
  '',
  'Run by the Michigan History Center (Michigan Department of Natural Resources) inside Tawas Point State Park, 686 Tawas Beach Road; a Recreation Passport is needed to drive into the park. Lighthouse admission was $5 for adults and $2 for ages 6 to 17 when read; it is open in season only and was closed for the winter when read, so the season was not given. About 475 feet from the parking lot on an asphalt, then brick, path.',
  [W('Tawas Point Light'),
   L('Michigan History Center: Tawas Point Lighthouse','https://www.michigan.gov/mhc/museums/tawas')],
  conf='mixed',th=[44.25429,-83.44697],thn='Tawas Point State Park lot, Tawas Beach Road',brick='?',hours='?'),

N('hartwick-pines-logging-museum','Hartwick Pines Logging Museum','Grayling (Crawford County)','mi','industry','standing',44.74382,-84.66106,'site','open','walk','','1934–1935',
  'Two log buildings put up by the Civilian Conservation Corps in 1934 and 1935 in Hartwick Pines State Park, made to look like the buildings of an 1890s logging camp, when Michigan led the country in lumber. They stand beside the 49 acres of old-growth white pine that a timber firm held back from cutting in 1927; much of the rest of the park was logged in the 1880s and 1890s and replanted by the CCC.',
  'Inside: a bunkhouse, cook\'s shack, mess hall and blacksmith shop. Outside: equipment for hauling logs and building logging roads, and a 1914 steam engine and sawmill run at summer events. Interpreters in costume show camp life in summer.',
  '',
  'Run by the Michigan History Center (Michigan Department of Natural Resources) in Hartwick Pines State Park, 3612 State Park Drive, Grayling. Admission is free; a Recreation Passport is needed to drive into the park. The museum and the visitor center are barrier-free; the paved Old-Growth Forest Trail has two steep grades. Hours from the museum\'s page; its summer days were not given there.',
  [W('Hartwick Pines State Park'),
   L('Michigan History Center: Hartwick Pines Logging Museum','https://www.michigan.gov/mhc/museums/hp')],
  th=[44.74072,-84.66454],thn='Hartwick Pines visitor center lot',brick='?',builder='Civilian Conservation Corps',
  archw='Wikipedia (Hartwick Pines State Park): erected by the Civilian Conservation Corps in 1934–1935; the Michigan History Center: built in the 1930s by the CCC',
  hours='Opens May 1. September 2 to October 31: Saturday and Sunday 10 a.m. to 4 p.m.'),

N('speedwell-forge-mansion','Speedwell Forge Mansion','Elizabeth Township (Lancaster County)','pae','mansion','standing',40.21556,-76.33111,'site','open','drive','','c. 1760',
  'The ironmaster\'s house of Speedwell Forge on Hammer Creek, which James Old and David Caldwell built in 1760 on land bought from John Jacob Huber of Elizabeth Furnace. Robert Coleman, who later ran ironworks of his own, lived with the Old family as a young clerk. The forge ran until 1854, when iron making moved west. The house, of about 1760 with a wing of about 1795, was listed on the National Register in 2006.',
  'A two-and-a-half-storey Georgian house of brownstone and fieldstone, with a Georgian and Federal wing, and around it a stone summer kitchen of about 1760, a stone and frame workshop, a stone paymaster\'s office and a stone privy of about 1795. Nothing of the forge itself is described. Interior not checked.',
  '',
  'Private: a bed and breakfast at 465 Speedwell Forge Road, near Lititz, just upstream of Speedwell Forge Lake; the Wolf Sanctuary of Pennsylvania is on the same property. The B&B\'s page says guests may sign up for the sanctuary\'s public daytime tour. Without a booking, look from the road only.',
  [W('Speedwell Forge'),
   L('Speedwell Forge Bed and Breakfast','https://speedwellforge.com/')],
  brick='no',hours='Overnight guests by reservation'),
]

PIN_NOTES={
 'forty-mile-point-light-rogers-city':'The lighthouse as mapped on OpenStreetMap (Forty Mile Point Light, 7323 US-23 North); the aerial shows the house under the pin. The parking point is the turnaround loop just south-east of it, where cars show on the aerial.',
 'tawas-point-light':'The lighthouse building as mapped on OpenStreetMap (Tawas Point Lighthouse, operator DNR).',
 'hartwick-pines-logging-museum':'The building mapped on OpenStreetMap as the Logging Museum in Hartwick Pines State Park.',
 'speedwell-forge-mansion':'The coordinate Wikipedia gives for the house (40°12\'56"N 76°19\'52"W).',
}
