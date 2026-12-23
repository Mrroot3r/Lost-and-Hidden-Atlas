from data_b import N
from data_ma import W
BATCH={'key':'octagon_md_ocmd','label':'Octagon houses and many-sided old buildings, Maryland','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('wildfell-octagon-house-darlington','Wildfell','Darlington','md','house','standing',39.65145,-76.21929,'exact','view','drive','',
 'about 1850–',
 "Timbers from a retired warship are said to be in this house. The story has William Hensel, a carpenter who had been in the navy, building it for the Jewett family of Baltimore round about 1850 with wood from a ship of the War of 1812. The walls are odd enough without that: narrow oak planks laid flat and nailed one on top of another, making a nearly solid 7 inches of wood. The planks can be seen under the shutters of a false window. The Jewetts summered here from 1854 to 1874.",
 'A two-story eight-sided house with a flat walk on the roof between two brick chimneys, and a porch on eight-sided posts.',
 'Walls of solid stacked oak.',
 'Private home at 4429 Conowingo Road (US 1). Look from the public road.',
 [W('Wildfell'),NR('73000927')],
 brick='some',builder='William Hensel',archw='the National Register form names the carpenter'),
N('mercy-chapel-mill-run-selbysport','Mercy Chapel at Mill Run','Selbysport','md','worship','standing',39.71119,-79.37201,'site','view','drive','',
 '1874–',
 "Six windows of this little wooden chapel swing on a pin down the middle: the top half is fixed and the bottom half turns. John Miller, a local carpenter, built it in 1874. The eight-sided roof is cut off on four sides to make small gables, which the National Register form calls possibly unique in Maryland. Only three eight-sided churches were known in the state when it was listed. The inside had hardly been changed since the 1870s.",
 'A one-room white wooden chapel in a clearing, with pointed glass over the door, a painted shield and two small graveyards.',
 'The windows turn on a pin.',
 'On the south side of Mill Run Road, about six tenths of a mile west of the Friendsville to Addison road. Look from the road. No service times were found.',
 [W('Mercy Chapel at Mill Run'),NR('84001792')],
 brick='some',builder='John Miller',archw='the National Register form names him as the builder',
 stone='M. R. Mercy Chapel 1874',stonew='painted shield on the front gable, quoted in the National Register form'),
N('mount-washington-octagon-baltimore','Mount Washington Octagon','Baltimore','md','school','standing',39.36931,-76.65488,'exact','view','drive','',
 '1855–',
 "A German Reformed minister, Elias Heiner, put up this great eight-sided building in 1855 for a women's college. The college lasted only until 1861. Mount St. Agnes College then held the hill for about a century, until it merged with Loyola in the 1970s. The Octagon is now part of a conference center.",
 'A large eight-sided building on the hill of the Mount Washington campus.',
 'Built as a college for women.',
 'On the Mount Washington campus, 5801 Smith Avenue, private property with a conference center. Look from the public street unless you have business there.',
 [['Baltimore Heritage: Octagon Houses','https://baltimoreheritage.org/?p=520'],['Mt. Washington Conference Center','https://jhfre.jhu.edu/real-estate/mwcc']],
 brick='?'),
]
PIN_NOTES={
 'wildfell-octagon-house-darlington':'Moved from the published coordinate to the eight-sided roof with a square walk on top, about 53 m northeast.',
 'mercy-chapel-mill-run-selbysport':'Published coordinate at the edge of a clearing in the woods; trees hide the chapel on the aerial.',
 'mount-washington-octagon-baltimore':'The large eight-sided roof shows plainly on the aerial.',
}
