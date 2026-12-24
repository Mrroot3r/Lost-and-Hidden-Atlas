# December 23, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Added: the Van Bergen House, New Baltimore, New York; the Currier octagon house, Almont, Michigan;
# the Sewall Paint and Glass Company Building, Kansas City; the old Pacific County courthouse, Oysterville,
# Washington; Union Peak Lookout, Montana; the old Sabine County Jail, Hemphill, Texas.
from data_b import N

def L(t,u): return [t,u]
def R(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)

BATCH={'key':'leads_fpfb','label':'Leads settled: a 1786 stone house, an octagon, a paint works, a lost county seat\'s courthouse, a lookout and a jail','added':'2026-12-24 03:26'}

PLACES=[
N('van-bergen-house-new-baltimore','Van Bergen House','New Baltimore','hud','house','standing',42.38444,-73.83444,'area','view','drive','','about 1786; enlarged about 1820',
  "A stone farmhouse put up about 1786 and enlarged about 1820, on Route 9W at Schiller Park Road south of New Baltimore village. It is two storeys high, four bays by five, of stubblestone (rough fieldstone), with a hipped roof of slate, and was restored in the middle of the twentieth century. The National Register record names Anthony Van Bergen, gives the style as Federal, and names Thomas Houghtaling as its builder or architect. A smokehouse stands on the property. It was listed on the National Register in 1991.",
  look="A two-storey fieldstone house with a slate hipped roof, and a smokehouse on the grounds. Seen on the aerial only; what can be seen from the road was not checked.",
  hook='A fieldstone farmhouse of the 1780s on the Albany road.',
  accn="Private house: look from Route 9W or Schiller Park Road only. No source read says it is open to visitors.",
  links=[R('91000444'),L('Wikipedia: Van Bergen House','https://en.wikipedia.org/wiki/Van_Bergen_House')],
  brick='no',bcol='none',arch='Thomas Houghtaling',archw='National Register record (architect field)'),

N('currier-octagon-house-almont','Currier House (octagon house)','Almont','mi','house','standing',42.92098,-83.04227,'area','view','drive','','about 1854',
  "Frederick and Mary Currier came to Almont from New England in 1847 and built this house around 1854, inspired by Orson Fowler's book A Home for All, which promoted the octagon as a healthy shape to live in, says the state marker quoted on Wikipedia. Its eight sides are not equal: the front, back and side walls are 24 feet long and the four corner walls only six. It is two and a half storeys, with a wraparound porch, tall windows and five octagonal rooms inside. Currier, a machinist who later owned farms and factories, died in 1900; his family kept the house until 1961. It is a Michigan State Historic Site and was listed on the National Register in 1975.",
  look="A wooden octagon house with a porch round it, under trees on East St. Clair Street. The roof could not be made out on the aerial.",
  hook='Eight walls, but only four of them long.',
  accn="A private home at 231 East St. Clair Street: look from the street only. A state historic marker stands at the site.",
  links=[R('75000950'),L('Wikipedia: Currier House (Almont, Michigan)','https://en.wikipedia.org/wiki/Currier_House_(Almont,_Michigan)')],
  brick='no',bcol='none',arch='Frederick P. Currier',archw='National Register record (architect field); Wikipedia says he built it'),

N('sewall-paint-and-glass-building-kc','Sewall Paint and Glass Company Building','Kansas City','kcmo','industry','standing',39.10553,-94.59514,'site','view','drive','','1903',
  "Frederick Sewall's paint and glass firm, begun in the West Bottoms in the 1880s, had this five-storey plant designed by A. Van Brunt and Brother in the spring of 1903 and built the same year, the National Register nomination says. It is brick and stone, with a hint of the Romanesque Revival on the main front: wide brick piers, a recessed arched entrance and stone trim, with loading docks and rail tracks behind. After Sewall died his widow Ruby headed the company, renamed Sewall Paint and Varnish, into the 1940s; it made paints and an automobile finish called Dural. The firm later merged away, the building stood empty from 1971 to 1973, and in 1974 the Faultless Starch Company next door bought it. It was listed on the National Register in 2002 as one of the few surviving works of the Van Brunt firm.",
  look="A five-storey brick and stone works on West 8th Street, joined on the west by a low metal building to the Faultless Starch plant. Interior not checked.",
  hook='A paint works by one of Kansas City\'s great architectural firms.',
  accn="Private industrial property at 1009-1013 West 8th Street in the West Bottoms: look from the street. Street parking.",
  links=[R('02000469'),L('National Register nomination (Missouri State Parks copy)','https://mostateparks.com/sites/g/files/zuston361/files/media/pdf/2025/02/sewall-paint-and-glass-co-building.pdf')],
  brick='yes',bcol='red',arch='A. Van Brunt and Brother',archw='National Register nomination: designed by A. Van Brunt & Brother in 1903',
  apart='faultless-starch-building-kc: the Faultless Starch plant next door is a separate building and listing'),

N('old-pacific-county-courthouse-oysterville','Old Pacific County Courthouse (Oysterville)','Oysterville','wa','gov','standing',46.54515,-124.02931,'site','view','drive','','early 1860s; courthouse 1863–1875',
  "Oysterville was the seat of Pacific County from 1855 to 1893. This small building on Territory Road is said to be its first county courthouse: the Register nomination for the Oysterville Historic District says it was reportedly built in the early 1860s and served until a larger courthouse replaced it, and a Daughters of the Pioneers marker calls it the oldest house in Oysterville, the courthouse from 1863 to 1875. The larger courthouse of 1875 is gone; in February 1893 men from South Bend carried off the county records, and the seat went with them.",
  look="A small one-storey wooden building with a single low gable, six-over-six windows and a verandah the length of the front under the roof overhang. It has a newer composition-shingle roof and chimney, the nomination says. A marker stands in front.",
  hook='The courthouse of a county seat that was raided away.',
  accn="A private building in the Oysterville Historic District at 33519 Territory Road: look from the road. The village streets are public.",
  links=[L('National Register nomination: Oysterville Historic District','https://npgallery.nps.gov/GetAsset/cf986c5c-7856-4cac-b26e-6bd8e5ef9a9f'),L('HMdb: Oldest House in Oysterville (Daughters of the Pioneers marker)','https://www.hmdb.org/m.asp?m=302210'),L('HMdb: Oysterville Courthouse marker','https://www.hmdb.org/m.asp?m=302237')],
  brick='no',bcol='none',conf='mixed'),

N('union-peak-lookout-granite-county','Union Peak Lookout','Drummond','mt','tower','standing',46.80772,-113.39905,'site','permit','hike','',
  '1930; steel tower 1935; ground house 1952 or 1963',
  "The Blackfoot Forest Protective Association set up a lookout here in 1930 as a crow's nest platform in a tree, and five years later replaced it with a steel tower about 70 feet high, says the National Historic Lookout Register certificate. The lookout on the summit now is a small ground house: the certificate says the 15-by-15-foot house was built in 1963, while Fire Lookouts of the Northwest gives 1952 and says the tower carried only a tent. The Montana Department of Natural Resources and Conservation took it over in 1973. It is on the National Historic Lookout Register.",
  look="A one-storey lookout house on a 6,800-foot summit in the Garnet Range. The Forest Fire Lookout Association lists it as a ground lookout, standing; no source read says the steel tower is still there. Whether it is staffed now is not known.",
  hook='From a tree platform to a 70-foot tower to a house on the ground.',
  accn="Managed by the Montana Department of Natural Resources and Conservation, 28 miles east of Missoula in Granite County. Recreation on state trust land needs a conservation license, and vehicles may use only public roads or roads signed open, DNRC says. The road to the summit and its season were not checked.",
  links=[L('Fire Lookouts of the Northwest: Union Peak','https://www.firelookout.com/mt/unionpeak.html'),L('HMdb: Union Peak Lookout (National Historic Lookout Register)','https://www.hmdb.org/m.asp?m=301256'),L('Forest Fire Lookout Association: Montana','https://firelookout.org/lookouts/us/mt/mt-st/'),L('Montana DNRC: public use of trust land','https://dnrc.mt.gov/TrustLand/public-use/')],
  brick='no',bcol='none',conf='mixed'),

N('old-sabine-county-jail-hemphill','Old Sabine County Jail (Sabine County Jail Museum)','Hemphill','tx','jail','standing',31.34185,-93.84961,'area','open','walk','','1903–1904; remodeled 1925',
  "Sabine County's commissioners contracted for this two-storey Victorian jail in 1903 and it was finished the next year, says the state's Recorded Texas Historic Landmark marker. The bricks came from Henry Huffman's local kiln. The inside, which had a place for hangings, was remodeled in 1925 by the Southern Steel Company of San Antonio. It held prisoners until 1982, a museum write-up says, and now houses the Sabine County Jail Museum and the Vergie Speights Memorial Library.",
  look="A two-storey brick jail near the courthouse square. A museum write-up says the hanging rope and the trap door can be seen inside.",
  hook='A Victorian jail of local brick, trap door and all.',
  accn="A museum and library, street address 211 Starr Street, Hemphill. The Texas Historical Commission's museum listing (last updated 2021) gives the hours; the city's own page for the museum no longer opens, so check before you go.",
  links=[L('Texas Historical Commission: Sabine County Jail (marker 7578)','https://atlas.thc.texas.gov/Details/5403007578'),L('Texas Historical Commission: Sabine County Jail Museum and Vergie Speights Memorial Library','https://atlas.thc.state.tx.us/Details/4200001280'),L('HMdb: Sabine County Jail marker','https://www.hmdb.org/m.asp?m=107170'),L('Waymarking: Sabine County Museum','https://www.waymarking.com/waymarks/WM1BF08_Sabine_County_Museum_Hemphill_TX')],
  brick='?',hours='Wednesday to Saturday 9 a.m. to 2 p.m. (2021 listing)'),
]

PIN_NOTES={
 'van-bergen-house-new-baltimore':'Wikipedia and Register list point near Route 9W and Schiller Park Road. On the leaf-off aerial it falls on open ground inside the loop of a side road, with two houses close by to the east and south; which of them is the stone house could not be told, so the pin marks the area.',
 'currier-octagon-house-almont':'Address point for 231 East St. Clair Street. On the aerial it falls on a house lot whose roof is hidden by trees, so the pin marks the lot, not the roof.',
 'sewall-paint-and-glass-building-kc':'Address point for 1009 West 8th Street. On the aerial it falls on a tall flat-roofed block beside the rail lines, east of the large Faultless Starch plant.',
 'old-pacific-county-courthouse-oysterville':'Address point for 33519 Territory Road, where HMdb places the marker. On the aerial it falls on a small building in a garden lot on the west side of the road.',
 'union-peak-lookout-granite-county':'Forest Fire Lookout Association coordinate for the summit. On the aerial it falls on a small building on the bare summit, with a track running to it.',
 'old-sabine-county-jail-hemphill':'Started at the HMdb position of the jail marker (South Texas and Worth Streets); moved a few metres onto a small building at the south-west corner of the courthouse square, where the state marker says the jail stands on the courthouse grounds. The museum\'s street address is given as 211 Starr Street, which an address lookup puts about 400 m west; the building was not confirmed on the aerial, so the pin marks the area.',
}
