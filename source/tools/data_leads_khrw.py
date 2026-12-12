# Leads settled on December 12, 2026: the Weiser post office in Idaho, the Smith-Ely Mansion (Erie Mansion) at Clyde, New York,
# and the Puʻuʻōpae Bridge near Kapaʻa on Kauaʻi. Sources: the National Register records and the Idaho post offices
# multiple-property form; Wikipedia; HMdb; a Kauaʻi County project page for the bridge.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def REC(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n]
BATCH={'key':'leads_khrw','label':'Leads: the Weiser post office, the Erie Mansion at Clyde and a homestead bridge on Kauaʻi','added':'2026-12-12 02:58'}
PLACES=[
N('weiser-post-office-id','Weiser Post Office','Weiser','id','civic','standing',44.24688,-116.97132,'site','view','walk','','1932–1934',
  'A two-storey federal post office at Main and West First Streets, designed by the Idaho firm Tourtellotte and Hummel in the Georgian or Colonial Revival manner. Weiser, the Washington County seat, had lost people in the farm slump of the 1920s, yet got a building as large as those at Nampa and Caldwell. The dates differ: the National Register record and Wikipedia give 1932, while the Register\'s statewide study of Idaho post offices says it was completed in 1934.',
  'Red brick with stone trim (Wikimedia Commons photograph, Post Office 1 - Weiser Idaho), two storeys with a rear wing, under a flat roof hidden behind a parapet with panels of balustrade. The study of about 1989 listed it as a working main post office; whether it still is, and the inside, were not checked.',
  'A Depression-era post office by Idaho\'s best-known architects.',
  'On the street corner in town: look from the sidewalk. Whether the public can go in today was not checked.',
  [REC('82000383'),W('Weiser Post Office'),L('National Register: US Post Offices in Idaho, multiple-property form','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/64500197_text')],
  conf='mixed',brick='yes',bcol='red',arch='Tourtellotte & Hummel',archw='National Register record 82000383 (architect field); the Idaho post offices form: "Designed by the prominent Idaho architectural firm of Tourtellotte and Hummel"'),
N('smith-ely-mansion-clyde','Smith-Ely Mansion (Erie Mansion)','Clyde','cny','landmark','standing',43.08528,-76.87361,'site','view','walk','','c. 1850–1911',
  'A large brick house of two and a half storeys at 39 West Genesee Street. Wikipedia says it was first built about 1850 (its summary box gives 1858), greatly altered in 1875–1877, when a wide veranda and a three-storey tower were added, and given its giant four-column portico in a remodelling of 1908–1911. It was listed on the National Register in 1992.',
  'The white columned portico on West Genesee Street against brick walls painted red (Wikimedia Commons photograph, October 2009), and the tower. Wikipedia says the house is now a bed and breakfast called the Erie Mansion, and an HMdb marker stands in front of it; interior not checked.',
  'A Clyde mansion that grew a tower and then a temple front.',
  'A private house run as a bed and breakfast (Erie Mansion): look from West Genesee Street; rooms are for overnight guests.',
  [W('Smith-Ely Mansion'),L('HMdb: Erie Mansion B&B marker','https://www.hmdb.org/m.asp?m=131848')],
  conf='mixed',brick='no',bcol='painted'),
N('puuopae-bridge-kapaa','Puʻuʻōpae Bridge (Kalama Stream Bridge)','Kapaʻa','hi','landmark','standing',22.06833,-159.37306,'site','view','drive','','1915',
  'A one-lane, single-span steel bridge cased in concrete, carrying Puʻuʻōpae Road over Kalama Stream in the Wailua Homesteads above Kapaʻa. It was built in 1915, to plans by Joseph H. Moragne by the Register record, to reach the Kapaʻa uplands, opened to homesteaders two years earlier, when the territory was trying to break up the sugar planters\' hold on the land. Its end posts appear to be pieces of the old Wailua River bridge taken down in 1919, and its trusses were removed in repairs of 1958. It was listed on the National Register in 2005.',
  'The short concrete-cased span and the end posts on a back road; the Register photographs show an old rock abutment. Wikipedia called it in poor condition, and in 2012 Kauaʻi County held meetings on repairing or replacing it with the ʻŌpaekaʻa and Kapahi bridges: whether it has been rebuilt was not checked.',
  'A homesteaders\' bridge built from bits of an older one.',
  'A county road through homestead lots: look from the road, do not stop on the one-lane bridge, and keep off the pasture on either side, which is private. Check that it still stands before going.',
  [REC('05000536'),W('Puʻuʻōpae Bridge'),L('Kauaʻi County: Puʻuʻōpae Bridge repair project (2012)','https://puuopaebridgeproject.blogspot.com')],
  brick='no',bcol='none',arch='Joseph H. Moragne',archw='National Register record 05000536 (architect field)'),
]
PIN_NOTES={
 'weiser-post-office-id':'The coordinate of the Register list for Main and West First Streets; on the aerial it falls on a corner building at the crossing of two streets.',
 'smith-ely-mansion-clyde':'Wikipedia\'s coordinate for the house, about 25 m from the HMdb position of the marker at 39 West Genesee Street; the aerial shows a large house on the street front in the ring.',
 'puuopae-bridge-kapaa':'Wikipedia\'s coordinate, on Puʻuʻōpae Road where it crosses Kalama Stream; the Register list point lies in pasture about 360 m away. On the aerial the pin sits where the road crosses the line of trees along the stream.',
}
