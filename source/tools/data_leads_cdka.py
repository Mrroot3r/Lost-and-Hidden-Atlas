from data_b import N
from data_ma import W

# Leads settled from the leads queue, December 5, 2026. Sources read: the New York City Landmarks
# Preservation Commission's 2016 press release; Catskill Mountaineer's Rip Van Winkle House and Sleepy
# Hollow Trail pages and Lost New England; Wikipedia, HMdb 20287, Clio and the Parris Island depot's own
# pages for Charlesfort-Santa Elena; the Canadian Register and Parks Canada for Fort Nashwaak.

BATCH={'key':'leads_cdka','label':'Leads settled (Brooklyn, Catskills, Parris Island, Fredericton)','added':'2026-12-05 09:52'}

PLACES=[
N('williamsburgh-trust-company-building','Williamsburgh Trust Company Building (Holy Trinity Ukrainian Orthodox Cathedral)','Brooklyn (Williamsburg)','nyc','civic','standing',40.71068,-73.96096,'exact','view','walk','','1906–',
  'A bank built as a temple, completed in 1906 for the Williamsburgh Trust Company at the Brooklyn end of the then-new Williamsburg Bridge. The Panic of 1907 hit the company and it served its last customer in 1910. The city bought the building and from 1916 to 1958 it was the Magistrates\' Court for Brooklyn\'s Fifth District. Since 1961 it has been Holy Trinity Cathedral of the Holy Ukrainian Autocephalic Orthodox Church in Exile. It became a New York City landmark in 2016.',
  'Neoclassical, faced in white glazed terra cotta rather than stone, with a classical portico on each of its two street fronts and a low saucer dome modelled on the Pantheon\'s. It was meant to stand alone, so all four sides are finished. The cross-shaped plan is what made it suit a church. Interior not checked.',
  'A 1906 bank temple at the foot of the Williamsburg Bridge, now an Orthodox cathedral.',
  accn='An active church at 177 South 5th Street, by the Williamsburg Bridge plaza. Seen from the street; when it opens to visitors and its service times were not checked. Street parking only.',
  links=[['NYC Landmarks Preservation Commission: designation press release (2016)','https://www.nyc.gov/site/lpc/about/pr2016/08-09.page'],
         ['Historic Districts Council: Williamsburgh Trust Company Building','https://hdc.org/buildings/williamsburgh-trust-company-building/']],
  brick='no', arch='Helmle, Huberty & Hudswell', archw='NYC Landmarks Preservation Commission press release, 2016: designed by Helmle, Huberty & Hudswell'),

N('rip-van-winkle-house-palenville','Rip Van Winkle House site, old Mountain House Road','Palenville','cat','hotel','ruins',42.21533,-74.02465,'site','public','hike','hotels','1845–c.1918',
  'A refreshment stop on the old carriage road from Catskill up to the Catskill Mountain House, in a ravine where the road turned and crossed a brook. A small shanty here sold drinks to travellers under the name of Rip Van Winkle; Catskill Mountaineer gives 1845 for it, while Lost New England finds a hut described here in 1826 and says other sources give the 1830s or 1840s. A larger boarding house was added in the late 1860s. Trade fell away after the Otis Elevating Railway opened in 1892; the place was abandoned about 1902 and burned around 1918.',
  'Stone foundations of the buildings beside the brook where the old road bends, partway up the escarpment, with the old road itself still in use as a trail. Hikers also look for "Rip\'s Rock" a few dozen metres away. How much of the foundations shows was not checked on the ground.',
  'The roadside stop that sold Rip Van Winkle to tourists on the way up to the Mountain House.',
  accn='On the old Mountain House Road, now a state hiking, horse and snowmobile trail (the Sleepy Hollow trail) on Forest Preserve land managed by the New York State Department of Environmental Conservation. Catskill Mountaineer puts the site about 0.9 mile up from the DEC register box at the bottom of the trail on Mountain House Road in Palenville, and about 4.2 miles down from the North-South Lake campground (day-use fee in season there). Hours and rules were not checked on the DEC\'s own page.',
  links=[['Catskill Mountaineer: Rip Van Winkle House','https://catskillmountaineer.com/history-RVW.html'],
         ['Lost New England: Rip Van Winkle House (then and now)','https://lostnewengland.com/2022/04/rip-van-winkle-house-catskill-new-york/'],
         ['Catskill Mountaineer: Sleepy Hollow Trail','https://catskillmountaineer.com/NSL-sleepy.html']],
  conf='mixed', brick='no'),

N('charlesfort-santa-elena-parris-island','Charlesfort–Santa Elena Site (Ribault Monument)','Parris Island','sc','fort','marker',32.30627,-80.67567,'site','permit','drive','forts','1562–1587',
  'Where Jean Ribault left 28 Frenchmen to build Charlesfort in 1562; they gave it up the next year. In 1566 the Spanish founded Santa Elena on the same ground as the first capital of Spanish Florida, with a fort built over the French one. The town was abandoned in 1576, returned to, and finally given up in 1587. The buried remains are well enough preserved that the site was made a National Historic Landmark in 2001.',
  'An archaeological site, so nothing stands above ground: what you find are the Ribault monument, the National Historic Landmark plaque at the circle at the end of Belleau Wood Road, and a group of interpretive markers on the French and Spanish forts and the island\'s first inhabitants along a short trail.',
  'The French and Spanish beachheads of the 1560s, under a Marine Corps base.',
  accn='On Marine Corps Recruit Depot Parris Island, a working military base. The depot\'s visitor page says visitors 18 and over need a REAL ID-compliant licence or ID, drivers must show registration and proof of insurance, and you tell the military police at the front gate where you are going. The depot reopened the site to the public in August 2018 after hurricane repairs. Whether the site has set hours was not checked; the depot museum is open Monday to Saturday.',
  links=[W('Charlesfort-Santa Elena Site'),
         ['HMdb: Charlesfort-Santa Elena Site marker','https://www.hmdb.org/m.asp?m=20287'],
         ['MCRD Parris Island: Things to See (visitor rules)','https://www.mcrdpi.marines.mil/Visitors/Things-to-See/'],
         ['Clio: Charlesfort-Santa Elena Site','https://www.theclio.com/entry/22410']],
  brick='no'),

N('fort-nashwaak-plaque-fredericton','Fort Nashwaak (Naxoat) plaque, Carleton Park','Fredericton','nb','fort','marker',45.96054,-66.62578,'site','public','walk','forts','1691–1700',
  'Joseph de Villebon, governor of Acadia, built Fort Nashwaak in 1691–1692 where the Nashwaak River meets the Saint John, and it served as the capital of Acadia; raids on New England were sent out from it, and the British tried to besiege it in 1696. After Villebon died in 1700 and a flood struck, it was abandoned. Erosion has since carried the site away. It was made a National Historic Site in 1924.',
  'Nothing of the fort is left. A Historic Sites and Monuments Board of Canada plaque in Carleton Park, near Union and Gibson streets, marks it; the fort itself stood about 700 m to the south, at the point where the two rivers meet.',
  'The forgotten capital of Acadia, now only a plaque by the river.',
  accn='In Carleton Park, which Parks Canada and the Canadian Register give as the plaque\'s place, on the north side of the river in South Devon, at the foot of Gibson Street off Union Street, beside the Nashwaak Trail. Open grass with a parking lot at the river end of the park, as the aerial shows.',
  links=[W('Fort Nashwaak'),
         ['Parks Canada: Fort Nashwaak (Naxoat) National Historic Site','https://www.pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=168'],
         ['Canadian Register of Historic Places: Fort Nashwaak (Naxoat)','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=13272']],
  brick='no'),
]

PIN_NOTES={
  'williamsburgh-trust-company-building':'Address lookup (ArcGIS) for 177 South 5th Street, Brooklyn; the aerial shows the domed building under the pin.',
  'rip-van-winkle-house-palenville':'GPS reading for the house site given by Catskill Mountaineer (N 42 12.920, W 74 1.479). It falls where the old road makes a hairpin across the ravine on the LiDAR; the foundations themselves do not show on the aerial or the LiDAR.',
  'charlesfort-santa-elena-parris-island':'HMdb position for the National Historic Landmark marker at the circle at the end of Belleau Wood Road. The LiDAR shows a square earthwork under the pin, by the marsh.',
  'fort-nashwaak-plaque-fredericton':'Carleton Park as OpenStreetMap maps it; the aerial shows open parkland by the river. The plaque itself is somewhere in the park near Union and Gibson streets and was not seen on the aerial.',
}
