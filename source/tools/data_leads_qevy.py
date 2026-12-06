# December 6, 2026: a leads session (PROMPTS.md job 3), twelve leads from tools/leadq.py. Four stood up as places:
# Pear Valley, a cottage of about 1740 near Eastville, Virginia; Sweetwater Dam of 1888 near Bonita, California;
# a designated stretch of the Old Princetown Road in Prince Edward Island; and the 1908 Williams Depot with the
# Fray Marcos Harvey House in Williams, Arizona.
from data_b import N
from data_ma import W

BATCH={'key':'leads_qevy','label':'Leads: Eastville, Sweetwater Dam, Old Princetown Road, Williams Depot','added':'2026-12-06 17:50'}

DHR_PV=['Virginia Department of Historic Resources: Pear Valley','https://www.dhr.virginia.gov/historic-registers/065-0052/']
NHPS_PV=['Northampton Historic Preservation Society: Pear Valley history','https://www.northamptonhistoricpreservationsociety.com/pv-sculpture-and-pv-history']
ASCE_SW=['ASCE: Sweetwater Dam, Historic Civil Engineering Landmark','https://www.asce.org/about-civil-engineering/history-and-heritage/historic-landmarks/sweetwater-dam']
SDP_SW=['San Diego County Parks: Sweetwater Summit Regional Park','https://www.sdparks.org/content/sdparks/en/park-pages/SweetwaterSummit.html']
CRHP_OPR=['Canadian Register of Historic Places: Old Princetown Road','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=10672']

PLACES=[
N('pear-valley-eastville','Pear Valley','Eastville','va','landmark','standing',37.39667,-75.92472,'area','ask','drive','','c. 1740',
  'A one-room yeoman planter\'s cottage on Virginia\'s Eastern Shore, dated by tree rings to about 1740 and long thought to be older. It is a framed house of one and a half stories with weatherboard walls and one end wall of brick, and digging has shown it is the surviving end of a house that once had two rooms. From the 1940s to the 1980s it was barely used, at times housing farm workers and once chickens; Preservation Virginia bought it in 1986 and restored it, and in 2014 handed it to the Northampton Historic Preservation Society. It was listed on the National Register in 1969 and made a National Historic Landmark in 2014 (the society\'s page gives both 2013 and March 2014).',
  look='A small weatherboarded cottage with a steep shingle roof. The brick end has glazed headers laid in chevrons, and a big pyramid-shaped chimney with long tiled slopes, both described by the state\'s historic resources department. Inside is a single room with a sleeping loft and open attic joists; interior seen only by arrangement.',
  hook='One room, about 1740, and the brick end wall the whole house leans on.',
  accn='Owned by the Northampton Historic Preservation Society, a nonprofit in Eastville (Box 501, Eastville, VA 23347), which holds talks on the lawn there. Wikipedia says it is open to the public by appointment; the society\'s pages give no visiting hours, so ask the society before going. Whether the house can be seen from the public road was not checked.',
  links=[W('Pear Valley'),DHR_PV,NHPS_PV],conf='',brick='?',hours=''),

N('sweetwater-dam-bonita','Sweetwater Dam','Bonita','ca','water','standing',32.69139,-117.00806,'exact','view','walk','','1886–1888; raised 1911',
  'A curved masonry dam across the Sweetwater River, built by the San Diego Land and Town Company to store water for farms along the coast and for San Diego\'s towns. Ground was broken on November 17, 1886, stone was quarried just downstream, and the dam was topped out on April 7, 1888 at 90 feet, then the highest masonry arch dam in the United States and a sight people came to see. A masonry parapet raised it in 1911; a flood in 1916 broke through both ends, and it was rebuilt and overhauled again in 1939 and 1940. It still holds Sweetwater Reservoir and was named a Historic Civil Engineering Landmark in 2006.',
  look='A rubble-masonry arch about 700 feet long between the canyon walls, with the spillways to the south and an intake tower on the reservoir side. Not checked on the ground.',
  hook='The highest masonry arch dam in the country in 1888, still holding water.',
  accn='The dam and its service roads belong to the water utility, Sweetwater Authority; OpenStreetMap marks the dam service road private. OpenStreetMap maps the Sweetwater Park Trail, open to walkers, riders and cyclists, about 250 m south of the dam, and San Diego County\'s Sweetwater Summit Regional Park has 15 miles of trails with views of the reservoir; how well the dam itself shows from them was not checked.',
  links=[W('Sweetwater Dam'),ASCE_SW,SDP_SW],conf='',brick='no',bcol='none',hours='',
  arch='Frank E. Brown; James D. Schuyler',archw='ASCE landmark page: construction began in November 1886 under the direction of Frank E. Brown, and James D. Schuyler was called on to continue and complete it; the later work was under Schuyler and Hiram N. Savage'),

N('old-princetown-road-south-granville','Old Princetown Road (designated section)','South Granville','pe','landmark','traces',46.409,-63.4871,'site','public','drive','','1733',
  'One of the first colonial roads on Prince Edward Island, cut through the woods between Malpeque (Princetown) and Charlottetown. A road was first ordered here under the French in 1733; the British began improving it in 1771 to join the two county seats, marked the miles on trees by 1806 and with tin plates in 1810, and had it resurveyed in 1825. A stretch of about 1.6 km is designated by the province for its narrow width, its banks cut into the land and the forest that shades it.',
  look='A narrow, unpaved road under a cover of trees, running about 175 m west and then 1.4 km north-west from the junction of the Adams and McCourt Roads to Route 254. Parts of the travelled way are cut down into the ground.',
  hook='A 1733 road that still runs under the trees.',
  accn='A road running between two road junctions; the Canadian Register describes its travelled way and gives the designated section as the stretch from the Adams and McCourt Roads junction to Route 254. Not checked on the ground; an unpaved road may be rough in wet weather.',
  links=[CRHP_OPR],conf='',brick='no',bcol='none',hours=''),

N('williams-depot-fray-marcos','Williams Depot and Fray Marcos Hotel','Williams','az','rail','standing',35.25134,-112.19113,'site','open','walk','hotels,stations','1908',
  'The Santa Fe built a new station at Williams in 1908 with one of the first Harvey House hotels inside it, the Fray Marcos, named for the Spanish friar Marcos de Niza. The hotel closed in 1954, and passenger trains stopped in 1969, after which the building stood unused. It was restored with the line and is now the southern end of the Grand Canyon Railway. Wikipedia calls it the oldest poured-concrete building in Arizona.',
  look='The long concrete depot and hotel by the tracks. Inside are the railway\'s ticket counter, a gift shop, a coffee stand and a restaurant. The older Atlantic and Pacific station across the tracks also survives, used by the chamber of commerce since 1994. Original hotel rooms not checked.',
  hook='A Harvey House hotel of 1908, poured in concrete, still meeting the Grand Canyon train.',
  accn='A privately owned station, the southern end of the Grand Canyon Railway, whose trains leave from here; the public rooms are open when the railway is running. Opening times were not read on the railway\'s own pages.',
  links=[W('Williams Depot'),W('Grand Canyon Railway')],conf='',brick='no',hours='?'),
]

PIN_NOTES={
 'pear-valley-eastville':'Wikipedia coordinate, in a field; the aerial shows a small building beside the road about 60 m east and a farm group about 150 m north, and which one is the cottage was not settled, so the pin marks the area only.',
 'sweetwater-dam-bonita':'Wikipedia coordinate, 15 m from the dam as OpenStreetMap maps it; checked on the aerial.',
 'old-princetown-road-south-granville':'Point on the designated stretch, checked on the aerial against the road between the Adams and McCourt Roads junction and Route 254.',
 'williams-depot-fray-marcos':'Wikipedia coordinate; checked on the aerial.',
}
