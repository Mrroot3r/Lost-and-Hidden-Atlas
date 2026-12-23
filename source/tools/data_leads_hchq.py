# December 23, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session. Five places:
# three ironmasters' houses of the Centre County iron country round Bellefonte, Pennsylvania (Logan Furnace Mansion,
# Harmony Forge Mansion, Bellefonte Forge House), the First Thought fire lookout cab in Orient, Washington, and the
# Greenport Village Historic District on Long Island. Sources were read when this was written; nothing was checked on the ground.
from data_b import N
from data_ma import W
def NPS(n,label): return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
BATCH={'key':'leads_hchq','label':'Leads settled: Bellefonte iron houses, Orient, Greenport','added':'2026-12-23 20:56'}
PLACES=[
N('logan-furnace-mansion-bellefonte','Logan Furnace Mansion','Spring Township, near Bellefonte','pac','mansion','standing',40.87722,-77.76417,'site','view','drive','','1798–1818',
  'The house of the Logan Furnace, an iron furnace that John Dunlop, a Bellefonte ironmaster, built with the house. Its stone kitchen ell was the first home, built between 1798 and 1800, and the two-and-a-half-storey, five-bay stone main house was added in 1818. By 1826 the furnace could make 1,200 tons of pig iron a year. The house was put on the National Register in 1977.',
  'An L-shaped stone house: the main block and its two-storey stone kitchen ell. Wikipedia says the house, a few large millstones and an ironworker\'s house can still be seen. A private house; interior not checked.',
  accn='Private property, about three miles south of Bellefonte on Pennsylvania Route 144 in Benner Township (National Register record). See it from the road only; do not go onto the grounds. No parking of its own was found.',
  links=[W('Logan Furnace Mansion'),NPS('77001138','Logan Furnace Mansion')],
  brick='no',bcol='none',hours=''),
N('harmony-forge-mansion-milesburg','Harmony Forge Mansion','Boggs Township, near Milesburg','pac','mansion','standing',40.93472,-77.78667,'area','view','drive','','1795–1820',
  'The site of the Harmony Forge, or Milesburg Iron Works, one of the first of the charcoal iron works that grew up in central Pennsylvania after the Revolution. Colonel Samuel Miles bought the land; the forge was put up in 1795, with the ironmaster John Dunlop overseeing the work for the firm of Miles, Patton and Miles. Miles never lived here: he sent his sons John and Joseph, who laid out the town of Milesburg about 1793, and the mansion was built by Joseph Miles, between 1810 and 1820 by one account (Wikipedia also says only that it dates from between 1796 and 1820). It was put on the National Register in 1979.',
  'The mansion stands with a large old barn and other outbuildings (Wikipedia). What the walls are made of was not checked. A private property; interior not checked.',
  accn='Private property, south of Milesburg on Pennsylvania Route 144 in Boggs Township (National Register record). See it from the road only; whether it can be seen from the road was not checked. No parking of its own was found.',
  links=[W('Harmony Forge Mansion'),NPS('79002183','Harmony Forge Mansion')],
  conf='mixed',brick='?',hours=''),
N('bellefonte-forge-house','Bellefonte Forge House (John Dunlop House)','Spring Township, near Bellefonte','pac','mansion','standing',40.90697,-77.77954,'area','view','drive','','1803',
  'A limestone house built in 1803 by the ironmaster John Dunlop, who lived here with his wife and four daughters until he was killed in the collapse of an iron mine in October 1814. Dunlop built the Harmony Forge (1795), the Belle Font Forge (1797), Logan Furnace (1797) and the Washington Forge (1810). The Valentine family of ironmasters ran the works from 1815 to 1879 and added the Victorian porches in the 1860s. The house was lived in until 1994, stood empty and was damaged by vandals and animals, and was restored after 2001.',
  'A two-and-a-half-storey limestone house in the Federal manner, with ceilings ten and a half feet high, overlooking Logan\'s Branch, where Dunlop started the Belle Font Forge. It had nine fireplaces; two were taken out for a kitchen in the 1930s. A private house; interior not checked.',
  accn='Private property at 4098 Axemann Road, Spring Township (National Register record). See it from the road only; whether it can be seen from the road was not checked. No parking of its own was found.',
  links=[W('Bellefonte Forge House'),NPS('99001020','Bellefonte Forge House')],
  brick='no',bcol='none',hours='',
  arch='John G. Lowrey',archw='The National Register record lists John G. Lowrey and John Patterson; Wikipedia says Lowry is thought to have been the architect, the only one in the area then, and that Patterson was the finish carpenter',
  builder='John Patterson'),
N('first-thought-lookout-orient','First Thought fire lookout cab','Orient','wa','landmark','standing',48.86633,-118.2058,'site','public','walk','','1947–1985',
  'The cab of the third fire lookout on First Thought Mountain, some five kilometres northeast of Orient, where a lookout station was first set up for the Colville National Forest in 1914. A pole platform with a log shelter came in 1916, a 76-foot pole tower with a six-foot cab in 1925, and in 1947 a 40-foot steel Aermotor tower with an L-4 cab. The Forest Service gave it up in 1985; the Orient Improvement Club bought it, and in 1986 the cab was lifted by crane onto a trailer and brought down to the Orient Community Park.',
  'The lookout cab, set low in the community park at Main Street and Fourth Avenue. A Waymarking page says it is the centrepiece of the park and open to the public through the summer; that was not checked on the club\'s own page.',
  accn='Orient Community Park, Main Street and Fourth Avenue, Orient, bought with the lookout cab by the Orient Improvement Club (Waymarking); who owns the park ground now was not checked. Park on the street. When the cab is open was not checked.',
  links=[['Washington fire lookouts: First Thought Lookout site','https://www.willhiteweb.com/washington_fire_lookouts/first_thought/lookout_088.htm'],['Waymarking: First Thought Lookout, Orient','https://www.waymarking.com/waymarks/WM14EZ5_First_Thought_Lookout_Orient_WA']],
  conf='mixed',brick='no',hours=''),
N('greenport-village-historic-district','Greenport Village Historic District','Greenport','nyc','town','standing',41.10472,-72.36472,'area','public','walk','','about 1750–1935',
  'The old part of the whaling and fishing village of Greenport, on the North Fork of Long Island, roughly between Stirling Basin, Main, Monsell, Second and Front streets. Its 254 contributing buildings, mostly little changed, run from about 1750 to the 1930s: an early settlement house, a large mix of mid- and late-nineteenth-century houses in the Federal, Greek Revival and later Victorian manners, a small Main Street of shops, and churches and public buildings. The Park Service record gives its listing on the National Register as September 13, 1984; Wikipedia says 1986.',
  'Walk Main Street and the side streets off it toward Stirling Basin. Buildings in or close to it with their own entries: the Congregation Tifereth Israel synagogue (1903–1904), the railroad station and museum, and the antique carousel in Mitchell Park. The best single buildings named in the nomination were not checked: the form could not be read when this was written.',
  accn='Public streets in the village of Greenport. Most buildings are private homes and shops: see them from the street. Parking along the streets and in the village lots.',
  links=[W('Greenport Village Historic District'),NPS('84002973','Greenport Village Historic District')],
  conf='mixed',brick='?',hours=''),
]
PIN_NOTES={
 'logan-furnace-mansion-bellefonte':'Wikipedia\'s coordinate for the listing. On the aerial it falls on a small building among larger farm or works buildings between Route 144 and a creek; that it is the stone house was not confirmed, so the pin marks the site.',
 'harmony-forge-mansion-milesburg':'Wikipedia\'s coordinate for the listing. On the aerial it falls in an open field between Route 144 and a line of trees, with houses and farm buildings nearby; which of them is the mansion could not be told, so the pin marks the area only.',
 'bellefonte-forge-house':'The address, 4098 Axemann Road, found with an address lookup. Wikipedia\'s coordinate fell on an industrial yard; at the address the aerial shows woods and scattered buildings beside the road, and the house itself could not be picked out, so the pin marks the area only.',
 'first-thought-lookout-orient':'From the position the Waymarking page gives for the cab in the park. On the satellite picture it falls on a small structure in an open patch at a street corner in the village.',
 'greenport-village-historic-district':'Wikipedia\'s coordinate for the district. On the aerial it falls among the village\'s houses north of the main streets; it marks the district, not one building.',
}
