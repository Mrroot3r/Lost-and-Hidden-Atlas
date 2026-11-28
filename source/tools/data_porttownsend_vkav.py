# November 28, 2026: Port Townsend, Washington (region wa), from the names in one short video about the town's old
# buildings (Old World Exploration, May 2022; the record is source/videos/20220529_cQj85oQQiaE.md). The video named about
# a dozen things; most were already on the Atlas from the Jefferson County batch (wa_nadm). This batch adds what was left
# that still stands: the Frank Bartlett House of 1883, the red-brick clam cannery over the Quincy Street tidelands, the
# Haller Fountain at the foot of the Taylor Street steps, and the downtown of brick blocks along Water Street that the
# video's street scenes show (the Port Townsend Historic District). Sources opened: the National Register record and form
# for the Bartlett House (73001870) and for the historic district (76001883), the University of Washington's Pacific Coast
# Architecture Database (PCAD), Wikipedia as raw text, the City of Port Townsend's pages for the fountain and its park,
# the Jefferson County Historical Society's building history of the Waterman & Katz Building, and two Peninsula Daily News
# articles of 2008 on the cannery's restoration. The two hospitals of the 1890s are gone (district form).
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'porttownsend_vkav','label':'Port Townsend, Washington (from a video)','added':'2026-11-28 21:35'}
def NR(r): return L('National Register nomination form '+r,'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/'+r+'_text')
PLACES=[
N('bartlett-house-port-townsend','Frank Bartlett House','Port Townsend','wa','landmark','standing',48.11466,-122.75912,'exact','view','walk','','1883',
  'Built in 1883 for Frank A. Bartlett, who had married Leila Seavey about 1880; the Register form gives the cost as $10,000 and says the house was once sold for taxes for $2,500. Bartlett ran his father\'s business in town and was county treasurer, a city councilman and president of the Port Townsend Steel, Wire and Nail Company. By 1900 the family had moved to a house on Lincoln Street (PCAD). Harry and Mary Johnson renovated it in the late 1950s. Sources disagree on Bartlett\'s birth: 1859 on the form, 1851 in PCAD. On the National Register since 1973.',
  'A Second Empire house with a concave mansard roof, patterned roof shingles and a bracketed frieze under the eaves; PCAD counts it one of the best of the few such houses left in the state. The form (1970) describes a marbleized pressed-iron fireplace from France in the living room, Portuguese tiles in the library fireplace and English tiles in the dining room, twelve-foot ceilings with centre medallions and a rosewood stair rail. It is a private house: interior not open, and what is still inside was not checked.',
  'A mansard-roofed house of the 1880s boom on the bluff above downtown.',
  'Private house at 314 Polk Street; seen from the street only. Street parking on the uptown streets.',
  [NR('73001870'),L('National Register record 73001870','https://npgallery.nps.gov/AssetDetail/NRIS/73001870'),L('PCAD: Bartlett House','https://pcad.lib.washington.edu/building/14009')],
  conf='mixed',brick='some',bcol='red'),
N('clam-cannery-port-townsend','Clam Cannery building','Port Townsend','wa','industry','standing',48.11468,-122.75412,'exact','view','walk','','',
  'A red-brick building that juts out over the tidelands at the foot of Quincy Street, behind the Waterman & Katz Building on Water Street. The Peninsula Daily News called it a turn-of-the-century cannery; when it was built was not settled from a source. Paul and Evelyn Guilford bought it in 1928 and canned fresh local clams there, with more than 20 people at work. It stood run down until Kevin Harris bought it in 2002 and restored it; in 2008 it reopened as shops on the ground floor and four flats upstairs.',
  'The red brick walls, arched doorways with heavy plank doors, and the deck over the water, seen from Quincy Street and the waterfront; a photograph on Wikimedia Commons shows 1885 on the lintel over one arched door. The interior was rebuilt as flats and shops in 2008; what is left of the cannery inside was not checked.',
  'A clam cannery of red brick standing over the tide.',
  'Privately owned flats and businesses at 181 Quincy Street; seen from the street and the waterfront. Whether the shops are open to visitors was not checked. Downtown street parking, and a mapped lot on Quincy Street about 100 m up the hill.',
  [L('Peninsula Daily News: Take a walk through history: restored cannery open to the public (2008)','https://www.peninsuladailynews.com/news/take-a-walk-through-history-restored-cannery-open-to-the-public'),L('Peninsula Daily News: Building renovation has historical link with family (2008)','https://www.peninsuladailynews.com/news/building-renovation-has-historical-link-with-family')],
  conf='mixed',brick='yes',bcol='red',th=[48.11569,-122.75525],thn='Quincy Street parking lot'),
N('haller-fountain-port-townsend','Haller Fountain (Galatea)','Port Townsend','wa','curio','standing',48.11520,-122.75726,'exact','public','walk','','1906',
  'A bronze fountain of a sea nymph with cherubs, given to the city by Theodore N. Haller and set up in 1906 at the foot of the Taylor Street steps. The figure was first shown at the 1893 World\'s Columbian Exposition in Chicago and was sold by J. L. Mott, a New York maker of plumbing fixtures. A bar owner, Charlie Lang, is said to have trained trout in the pool to jump through hoops. After a car came down the steps into it, years of paint, vandals and children climbing it in 1990, the Kiwanis Club raised money for a new bronze cast from the old parts, put up in 1993.',
  'The 1993 bronze figure on its basin, ringed by low benches at the foot of the steps that climb from downtown to uptown, with a landing halfway up. City pages give the original as 1903 in one place and 1906 in another.',
  'The fountain where a barkeeper is said to have taught trout to jump through hoops.',
  'A city park (Haller Fountain Park, 0.37 acres) at Taylor and Washington streets, open ground; the steps are a public walkway between downtown and uptown. Downtown street parking.',
  [L('City of Port Townsend: Haller Fountain or Galatea','https://cityofpt.us/bc/page/haller-fountain-or-galatea'),L('City of Port Townsend: Haller Fountain Park','https://cityofpt.us/parksrec/page/haller-fountain-park')],
  conf='mixed',brick='no',bcol='none'),
N('port-townsend-historic-district','Water Street and the Port Townsend Historic District','Port Townsend','wa','town','standing',48.11510,-122.75475,'site','public','walk','','1850s–1890',
  'Port Townsend grew from a customs port and lumber shipping point, and in the late 1880s, when local businessmen expected a railroad to Portland, it grew from under 1,000 people to about 4,500. The railroad venture failed in 1890 and the town shrank to about 2,000, so few of its Victorian buildings were torn down or remodelled. The district, about 200 acres of the waterfront downtown and the uptown above it, was listed on the National Register in 1976 and made a National Historic Landmark in 1977; it holds about 700 houses and 60 commercial and civic buildings. The register form names among the boom buildings the Waterman and Katz store (3 storeys of corbelled brick, with its iron cresting), the Hastings, Eisenbeis, Tucker and Bishop buildings and the Mount Baker Block, and says most of them still stand.',
  'Along Water Street, two- to four-storey commercial blocks of brick with stone trim, several in the Richardsonian Romanesque style. The Waterman & Katz Building at 701 Water Street (1885 by the county historical society, 1889 on the district form) had the town\'s first elevator. Uptown, frame Queen Anne and Stick-style houses. Separate Atlas entries cover the courthouse, city hall, customs house, Leader Building and several houses.',
  'A whole Victorian seaport left almost as it was when the boom collapsed in 1890.',
  'Public city streets; walk Water Street and climb the Taylor Street steps to uptown. Most buildings are private shops, offices and flats, seen from the street. Downtown street parking and a mapped lot on Quincy Street.',
  [NR('76001883'),L('National Register record 76001883','https://npgallery.nps.gov/AssetDetail/NRIS/76001883'),W('Port Townsend Historic District'),L('Jefferson County Historical Society: Waterman & Katz Building','https://mail.jchsmuseum.com/Resources/Building%20Bios/watermankatz.pdf')],
  conf='mixed',brick='yes',bcol='red',th=[48.11569,-122.75525],thn='Quincy Street parking lot'),
]
PIN_NOTES={
 'bartlett-house-port-townsend':'OpenStreetMap building for 314 Polk Street, the address on the Register form; checked on the aerial. The form\'s own coordinate is about 130 m east, on the slope.',
 'clam-cannery-port-townsend':'OpenStreetMap building named Clam Cannery on Quincy Street, checked on the aerial: the building standing over the water at the foot of Quincy Street.',
 'haller-fountain-port-townsend':'OpenStreetMap point for the fountain at Taylor and Washington streets, checked on the aerial.',
 'port-townsend-historic-district':'On Water Street by the Waterman & Katz Building, near the middle of the downtown part of the district; the district covers about 200 acres.',
}
