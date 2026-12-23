# December 22, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Four places added: the Kirkland Store (Kirkland Bar and Steakhouse), Arizona;
# the Barcalo Manufacturing Company plant, Buffalo; Dickens Hall (the old Horticulture Hall), Kansas State University;
# and the 1929 Fort Jemseg monument, New Brunswick.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

NR='https://npgallery.nps.gov/AssetDetail/NRIS/'

BATCH={'key':'leads_cyew','label':'Leads settled: an Arizona boomtown store, a Buffalo factory, a K-State hall and the Fort Jemseg monument','added':'2026-12-22 23:57'}

PLACES=[
N('kirkland-store-az','Kirkland Store (Kirkland Bar and Steakhouse)','Kirkland','az','bank','standing',34.41735,-112.70927,'site','view','drive','',
  '1923',
  'The store at Kirkland, in the Kirkland Valley about 25 miles southwest of Prescott, was for decades the one gathering place of the valley: store, post office, Wells Fargo office, stage and railway ticket office, hotel, cafe and bar. A wooden store stood here from the late 1800s; after it partly burned in 1922, Louis Haselfeld put up the present poured-concrete building in 1923 on the old foundation, keeping the basement and the vault. It was listed on the National Register in 1998, by then the Kirkland Bar and Steakhouse.',
  look='A long one-storey concrete building with a western "boomtown" false front; the Register form says the year of building is stamped into the concrete of the front, and that the vault still holds an 1880 Mosher safe from the earlier store. A roping arena stands behind it. An E Clampus Vitus marker of 2002 is on a boulder to the left of the entrance. Interior seen only as the 1998 form describes it.',
  accn='Privately owned. The sources describe it as the Kirkland Bar and Steakhouse (the form of 1998, Sharlot Hall Museum in 1999, the marker of 2002); whether it is open today and its hours were not checked, so it is given here as a building to see from Skull Valley-Kirkland Road.',
  links=[L('National Register record: Kirkland Store',NR+'98001215'),L('National Register form: Kirkland Store','https://npgallery.nps.gov/GetAsset/f462bd74-f2ee-49f9-8fc9-aeb3e811bf27'),
         L('Sharlot Hall Museum, Days Past: Kirkland Store and Hotel','https://archives.sharlothallmuseum.org/articles/days-past-articles/1/kirkland-store-and-hotel'),
         L('HMdb: Kirkland Bar and Steakhouse marker','https://www.hmdb.org/m.asp?m=33046')],
  conf='mixed',brick='no',bcol='none',builder='Louis Haselfeld',archw='National Register form (Architect/Builder: "Builder: Louis Haselfeld") and Sharlot Hall Museum: "built by Louis Haselfeld and opened in 1923"',hours=''),

N('barcalo-manufacturing-buffalo','Barcalo Manufacturing Company plant (Barcalo Living and Commerce)','Buffalo','wny','industry','standing',42.86772,-78.86533,'site','view','drive','',
  '1896–1917',
  'Edward J. Barcalo, who came to Buffalo at 20 to work for a bedstead maker, founded his company in 1896, and eight buildings of one to five storeys went up for it on Louisiana Street in the Old First Ward between 1896 and 1917. The plant made metal beds, mattresses, hand tools, parts for Ford cars and, during the First World War, most of the country\'s aeroplane forgings, and later the BarcaLounger recliner. Mohasco bought the company in 1965 and moved the work to North Carolina. The complex has been turned into flats with commercial space, Barcalo Living and Commerce, a project that rebuilt a fire-damaged second floor and replaced about 600 windows.',
  look='A long run of joined red-brick factory buildings on Louisiana Street, one with a tower on its roof. Interior not checked; it is flats and businesses.',
  accn='Private: flats and commercial tenants. Look from Louisiana Street.',
  links=[L('Preservation Ready Sites: Barcalo Manufacturing Plant','https://www.preservationready.org/Buildings/BarcaloManufacturingCompanyPlant'),
         L('Erie County IDA: Barcalo Living and Commerce','https://www.ecidany.com/app/project/242'),
         W('National Register of Historic Places listings in Buffalo, New York')],
  brick='yes',bcol='red',hours=''),

N('dickens-hall-ksu','Dickens Hall (old Horticulture Hall), Kansas State University','Manhattan','ks','school','standing',39.1905,-96.5793,'exact','view','walk','',
  '1907–1908',
  'Built for the college\'s Departments of Horticulture, Botany and Plant Pathology and called Horticulture Hall until it was named for Albert Dickens, who taught horticulture here from 1899 to 1930. A Victorian conservatory, the "plant museum", went up just southeast of it in 1907, and greenhouses stood behind it until they were pulled down in the 1980s for the chemistry building. It now holds the philosophy and statistics departments. Its year is not settled: the university\'s building page says it was established in 1908, while its gardens history has the 1907 conservatory going up beside the hall. The college\'s first Horticultural Hall, put up in 1876, was another building.',
  look='The university says the entrance hall has a grand staircase with carved oak. Interior otherwise not checked.',
  accn='Kansas State University campus: the walks and lawns round the building are open ground; you look at it from outside. Parking on campus was not checked (look up the university\'s visitor parking before you go).',
  links=[L('Kansas State University: Dickens Hall','https://www.k-state.edu/maps/buildings/D/'),L('Kansas State University Gardens: history','https://www.k-state.edu/gardens/about/history.html'),
         L('History of the Kansas State Agricultural College (1912), KSGenWeb','https://www.ksgenweb.org/archives/1912/a/agricultural_college.html')],
  conf='mixed',brick='no',bcol='none',hours=''),

N('fort-jemseg-monument-nb','Fort Jemseg monument','Jemseg','nb','fort','marker',45.78418,-66.09897,'site','view','drive','forts',
  '1659–1692',
  'Thomas Temple built a trading post at the mouth of the Jemseg River on the Saint John in 1659, a palisaded enclosure with 18-foot walls and five iron guns. It passed to the French in 1670, was taken and dismantled by the Dutch buccaneer Jurriaen Aernouts, who claimed the country as New Holland, and was rebuilt; Governor Villebon made it the seat of Acadia in 1690 before moving on to Fort Nashwaak in 1692, and it fell out of use. Nothing of the fort shows: its exact spot is not known, and the New Brunswick Military Heritage Project places it near the old Scovil ferry landing opposite Gagetown.',
  look='A stone monument of 1929 with its bronze plaque, at the top of an old, moss-covered flight of stairs beside Jemseg Ferry Road in Lower Jemseg, looking over the narrows of the Saint John River. The plaque gives the story from 1659 and leaves out the Wolastoqey history of the place.',
  accn='Beside Jemseg Ferry Road; CBC News (2023) describes the roadside stairs up to it. Who owns the ground round the monument was not checked, so it is given as seen from the road; there is no visitor centre.',
  links=[L('CBC News, Roadside History: Fort Jemseg (2023)','https://www.cbc.ca/news/canada/new-brunswick/roadside-history-james-upham-fort-jemseg-new-brunswick-1.6708102'),
         L('New Brunswick Military Heritage Project: Fort Jemseg','https://www.unb.ca/nbmhp-database/queens-county/queens-county-points-of-interest/fort-jemseg.php')],
  brick='no',bcol='none',hours=''),
]

PIN_NOTES={
 'kirkland-store-az':'The position of the E Clampus Vitus marker beside the entrance, as HMdb gives it.',
 'barcalo-manufacturing-buffalo':'OpenStreetMap\'s outline of Barcalo Living and Commerce on Louisiana Street.',
 'dickens-hall-ksu':'OpenStreetMap\'s building for Dickens Hall.',
 'fort-jemseg-monument-nb':'OpenStreetMap\'s memorial point for Fort Jemseg on Jemseg Ferry Road; the aerial shows the road and a pull-off under trees there, not the monument itself.',
}
