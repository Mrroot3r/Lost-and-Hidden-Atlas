# January 2, 2027: leads from the queue (tools/leadq.py next 6), settled one by one. Four places added: Pineville Presbyterian
# Church near Pass Christian, Mississippi; The Oaks, the W.H.L. Wallace house at Ottawa, Illinois; the Sheep Ranch Fortified House
# near Arock, Oregon; the Leavy Tobacco Barn near Midway, Kentucky. Facts from the National Register forms, the state inventory
# record, Wikipedia and a newspaper article, all opened for this batch. Pins set on aerial pictures; nothing was visited.
from data_b import N
def L(t,u): return [t,u]

BATCH={'key':'leads_ndrx','label':'Leads settled: a stone fort house, a general\'s house, a pegged barn and a bell-tower church','added':'2027-01-02 18:15'}

PLACES=[
N('pineville-presbyterian-church-pass-christian','Pineville Presbyterian Church','Pass Christian','ms',
  'worship','standing',30.35220,-89.21633,'exact',
  'view','drive','','1918',
  "A Presbyterian congregation of 1877, begun as a mission of the First Presbyterian Church in Pass Christian, built this as its second church after fire destroyed the first. The Register nomination for the Cuevas Rural Historic District dates it 1918 and says it uses parts of the Pass Christian church that a hurricane destroyed in 1915. The state inventory dates it about 1917. A Sunday school wing was added at the back in 1962.",
  "A small wooden church in weatherboard with a square bell tower on one front corner, a low pointed roof with a finial on the tower, bare rafter ends under wide eaves, and a pair of windows with diamond panes in the front gable, as the nomination of 2010 describes it. The doors are in the foot of the tower. Interior not checked.",
  "Built with pieces of a church the 1915 hurricane wrecked.",
  "A church at 4476 Menge Avenue, north of Pass Christian. Look from the road. Service times were not found on a page of the church's own, so they are not given here.",
  [L('National Register nomination: Cuevas Rural Historic District','https://www.apps.mdah.ms.gov/nom/dist/219.pdf'),
   L('Mississippi historic resources inventory: Pineville Presbyterian Church','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=11290&view=facts&y=900')],
  stars=2, brick='no'),

N('the-oaks-wallace-house-ottawa-il','The Oaks (General W.H.L. Wallace House)','Ottawa','il',
  'mansion','standing',41.36404,-88.84883,'exact',
  'view','drive','','1858–1860',
  "William H. L. Wallace, an Ottawa lawyer, and his wife Martha Ann began this house in 1858 and finished it in 1860, Shaw Local reports. Wallace became a Union general and was fatally wounded at Shiloh in 1862. Martha Ann lived here until 1889, and their daughter Isabel until 1933. The house was a state museum from about 1940 to about 1950, later became six apartments, and has been made one home again since 2024.",
  "A two-storey house of pale, rough-faced stone blocks with steep gables, carved drops hanging from the eaves, a small pointed window high in the front gable and tall narrow windows. Most windows are original, the paper was told. A private home: interior not open to the public.",
  "The stone house a Civil War general built and barely lived in.",
  "A private home at 2101 Caton Road. Look from the street only; do not walk into the yard. The paper reports that community groups sometimes meet here by arrangement.",
  [L('Shaw Local: Guardians of The Oaks (2026)','https://www.shawlocal.com/illinois-valley-living/2026/09/30/guardians-of-the-oaks/'),
   L('Shaw Local: a meeting at The Oaks, 2101 Caton Road','https://www.shawlocal.com/illinois-valley/2026/04/08/la-salle-county-retired-teachers-association-meets-april-27-at-the-oaks')],
  stars=3, brick='no', bcol='none'),

N('sheep-ranch-fortified-house-arock','Sheep Ranch Fortified House','Arock','or',
  'house','standing',42.91993,-117.54713,'exact',
  'ask','drive','','1863',
  "A man named McWilliams, who came from the California gold fields, built this stone house in 1863, the first place permanently settled in the middle part of the Jordan Creek valley, the Register form says. It served as ranch house, stage stop, telegraph station and fort, and was a field headquarters in the Bannock war of 1878. Pascual Eiguren, a Basque immigrant, bought it in 1914, and his family still owned it when it was listed in 1974.",
  "When it was listed: a two-storey, T-shaped house of quarried sandstone with walls three feet thick, heavy stone lintels over the upper windows and small gun ports in the ground floor. The form's photographs of 1972 show it among trees in a working ranch yard. An aerial picture of July 2023 shows a roof on the spot; its condition today was not checked.",
  "A sandstone ranch house with gun ports, out in the sagebrush.",
  "Private ranch. Ask the owners before going near; no source read says the public may visit. The nearest public road is Old Ion Highway, about 250 m (800 feet) to the north, and whether the house can be seen from it was not checked.",
  [L('Sheep Ranch Fortified House (Wikipedia)','https://en.wikipedia.org/wiki/Sheep_Ranch_Fortified_House'),
   L('National Register nomination (1974)','https://npgallery.nps.gov/GetAsset/bd8c9064-1b27-4621-a954-af2baf24a665'),
   L('National Register photographs (1972)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/74001695_photos')],
  stars=3, brick='no'),

N('leavy-tobacco-barn-midway-ky','Leavy Tobacco Barn','Midway','ky',
  'barn','standing',38.16773,-84.65793,'exact',
  'ask','drive','','c.1875–1885',
  "A tobacco barn framed in hand-hewn timbers and pegged together, probably from the late 1870s. The Register form of 1992 found no other like it among 107 older tobacco barns surveyed in the area. Its first owner, William Leavy, was growing the new white burley tobacco by the early 1880s.",
  "A long wooden barn with a steep metal gable roof, on a dry-laid limestone foundation. Inside, the form describes 12-inch square sills and posts on large stone pads; most of the outer boards are replacements. Its roof shows on an aerial picture of May 2024. Interior not checked.",
  "A barn put together with pegs, the only one of its kind the survey found.",
  "Private farm off Georgetown Road north of Midway, above South Elkhorn Creek. The barn stands well back and no public road was found near it: ask at the farm first, and do not cross fields without permission.",
  [L('National Register nomination: Leavy Tobacco Barn (1993)','https://npgallery.nps.gov/GetAsset/ab976b71-4856-4dfe-9626-1655cd84df95'),
   L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/93001528')],
  stars=2, brick='no', bcol='none'),
]

PIN_NOTES={
 'pineville-presbyterian-church-pass-christian':"The state inventory's point, which falls on the church's roof on the aerial picture.",
 'the-oaks-wallace-house-ottawa-il':'Address point for 2101 Caton Road, checked against the aerial picture.',
 'sheep-ranch-fortified-house-arock':'The mapped building on OpenStreetMap at the place Wikipedia gives; on the aerial picture it is the small roof among trees in the ranch yard.',
 'leavy-tobacco-barn-midway-ky':"Moved about 20 m from the Register's point onto the barn roof on the aerial picture.",
}
