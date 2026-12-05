# December 5, 2026: leads from the queue (tools/leadq.py), settled one at a time by a scheduled leads session.
# Facts come from the National Register record and forms (tools/form.py), Wikipedia read as raw text
# (tools/wiki_raw.py), and the other pages named in each place's links. Pins are looked at on the aerial with
# tools/pincheck.py, as each pin note says.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_yzqs','label':'Leads settled, December 5','added':'2026-12-05 15:50'}
NR=lambda n,t:L('National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
PLACES=[
N('rock-island-stone-arch-shelby-ia','Rock Island Old Stone Arch (Chicago, Rock Island and Pacific stone arch viaduct)','Shelby','ia','rail','standing',41.52389,-95.43667,'site','public','walk','','1868',
  'A limestone arch that carried the Chicago, Rock Island and Pacific Railroad over Little Silver Creek, the first railroad built into Shelby County. The Register form dates it to late 1868, when the grade was built through the county; the first Rock Island train reached Council Bluffs in May 1869. The railroad gave up this stretch in the early 1950s when it built the Atlantic cutoff, and the tracks were taken up but the arch, the grade and the right of way were left. The City of Shelby bought the bridge in the late 1990s and made the grade a trail.',
  'One semicircular stone arch about 35 feet from the water to the deck, with stepped wingwalls running out diagonally, stone headwalls over the arch and a row of capping stones along the top. The trail crosses it, so you walk over the arch and can look down to the creek. The limestone is believed to have come from a quarry at Earlham, Iowa. TrailLink gives the bridge as built in 1883; the Register form says 1868, and an 1883 railroad report is where it is listed among the line\'s four 30-foot arch culverts.',
  '',
  'John Marvig\'s bridge pages say the City of Shelby bought the bridge in the late 1990s; it is on the Rock Island Old Stone Arch Nature Trail, on the old railroad grade, nearly 4 miles long and mostly paved. TrailLink says the northern trailhead has parking on Hackberry Road, 0.2 mile off County Road F66 (Spring Street) east of town, and the arch is about 1.1 miles along the trail from the restored depot on Station Street, where there is parking too. Hours not checked.',
  [W('Chicago, Rock Island and Pacific Railroad Stone Arch Viaduct'),NR('98000870','Chicago, Rock Island and Pacific Railroad Stone Arch Viaduct'),
   L('City of Shelby: Rock Island Old Stone Arch Nature Trail','https://www.shelbyia.com/attractions.asp?key=1'),
   L('TrailLink: Rock Island Old Stone Arch Nature Trail','https://www.traillink.com/trail/rock-island-old-stone-arch-nature-trail'),
   L('John Marvig: Rock Island Old Stone Arch Nature Trail Bridge','https://johnmarvigbridges.org/new/bridge.php?id=933')],
  conf='mixed',brick='no'),
N('shannock-mill-village-ri','Shannock mill village and Horseshoe Falls','Richmond and Charlestown','risouth','town','standing',41.44806,-71.64111,'area','public','walk','','1834–1969',
  'A mill village on both banks of the Pawcatuck River, which is the line between Richmond and Charlestown. The Register form says the first factory, John T. Knowles\'s cotton and woollen mill, went up at the lower falls in 1834, after the railroad was coming through, and burned in 1884; the brothers Charles Clarke and Simeon P. Clark began the factory complex that still dominates the village in 1848. Two mill complexes framed it in 1983: the Carmichael mill of 1885 on the west, near the Knowles site, a big clapboard mill and a smaller brick power house at either end of a dam, and in the middle the Clark cotton mill, later Columbia Narrow Fabrics, a stone mill below a horseshoe-shaped stone dam, fed by a stone-lined power canal. Columbia Narrow Fabrics left for the South in 1969. Most of the rest is mill-workers\' houses of the later 1800s close to the road, with two Greek Revival mill-owners\' houses of about 1850; the district went on the National Register in 1983.',
  'The Horseshoe Falls dam still holds the river, with a stone-faced fish ladder beside it on the left bank, built in 2011 or 2012 (the two accounts read differ). The Day wrote in 2015 that a burned-out mill, once a workplace for about 250, stands just uphill of the dam behind trees and vines, and parts of it can be seen from the fishing spot across the dam; and that ruins of the first mills stand beside the lower Shannock Falls, where the lower dam was taken out in 2010 and the river now runs over rapids, with Knowles Mill park beside them. The 1983 Register form already said the original stone mill had lost its gable roof and cupola to a fire in the mid-1970s. Which mill building is which on the ground was not checked.',
  '',
  'The village roads (Shannock Road, Railroad Street, Shannock Village Road) are public, and the dam and the falls can be seen from them. The mills and houses are private: look from the road. Who owns Knowles Mill park, where to park and any hours were not checked. River paddlers carry round the Horseshoe Falls dam on the left and cross the road, so watch for traffic.',
  [W('Shannock Historic District'),NR('83000005','Shannock Historic District'),
   L('Shannock Village Historic District: Register form (Rhode Island Historical Preservation and Heritage Commission)','https://preservation.ri.gov/sites/g/files/xkgbur406/files/pdfs_zips_downloads/national_pdfs/charlestown/char_shannock-village-hd.pdf'),
   L('The Day: From Kenyon to Carolina (2015)','https://www.theday.com/article/20150523/NWS01/150529651'),
   L('Explore RI: Pawcatuck fish passage','https://exploreri.org/news/summer15/pawcatuck_fish_passage.html')],
  conf='mixed',brick='some'),
N('hammond-house-eastview-ny','Hammond House (Philipsburg Manor tenant farmhouse)','Mount Pleasant (Eastview)','midh','landmark','standing',41.07611,-73.81167,'site','view','drive','','1719–',
  'One of only two survivors of about 200 tenant farmhouses on Philipsburg Manor. William Hammond, from Bermuda, built it on leased land, Clio says in 1719 and Wikipedia in the 1720s, with no cellar and dovetailed beams so it could be taken down and moved if the lease ended. His family bought the farm when the state sold the manor lands in 1785; his son James led the Patriot Westchester militia, and local tradition, partly borne out, has George Washington calling here in 1780. New York City took the land for its watershed in 1923, and the Westchester County Historical Society restored the house and ran it as a museum from 1926 to 1989. New York Medical College then used it as a laboratory, and since the 1990s it has been privately owned and under restoration.',
  'A wooden farmhouse: the original middle part is a storey and a half under a broad roof that overhangs a full-length front porch, with a two-bay west wing that was built elsewhere and moved here, and an east wing of 1860. It stands on a one-acre lot at the east corner of a short dead-end lane off Grasslands Road, set off by trees along the road and a wooden fence. Its present state was not checked on the aerial beyond the roof being there.',
  '',
  'Privately owned and not open. Look from Grasslands Road (NY 100C); the lane beside it serves as the house\'s driveway, so do not drive up it.',
  [W('Hammond House (Eastview, New York)'),NR('80002790','Hammond House'),L('Clio: Hammond House','https://theclio.com/entry/104271')],
  conf='mixed',brick='?'),
N('denniston-steidle-house-new-windsor','Denniston–Steidle House (Pineview Farm)','New Windsor','midh','landmark','standing',41.46193,-74.10648,'exact','view','drive','','1875–',
  'An Italianate farmhouse of about 1875, also called Pineview Farm or the Steidle Farm, built of unreinforced lime concrete, which Wikipedia calls a rare way of building in the region. A rear ell of terra cotta block was added in 1915. It went on the National Register in 2012.',
  'A two-storey, three-bay main block with a storey-and-a-half rear ell. On the place are a timber-framed bank carriage house of about 1875, a terra cotta block well house of about 1915 and a frame outhouse. What the concrete walls look like from the road was not checked.',
  '',
  'A private house at 575 Jackson Avenue: look from the road only.',
  [W('Denniston–Steidle House'),NR('12000257','Denniston--Steidle House')],
  brick='?'),
]
PIN_NOTES={
  'rock-island-stone-arch-shelby-ia':'The Register list coordinate; the aerial shows it where the old grade, now the trail, crosses the wooded creek.',
  'shannock-mill-village-ri':'The Wikipedia coordinate for the historic district, which covers the whole village; the aerial shows village houses by the railroad, so the pin marks the area only.',
  'hammond-house-eastview-ny':'The Wikipedia coordinate; the aerial shows a house with outbuildings on a lane just north of Grasslands Road.',
  'denniston-steidle-house-new-windsor':'The ArcGIS geocoder\'s PointAddress for 575 Jackson Avenue, New Windsor, which matches the Register list point; the aerial shows a house there among trees beside the road.',
}
