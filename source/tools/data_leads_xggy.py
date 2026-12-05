# Leads settled from the queue (tools/leadq.py), December 5, 2026.
# Sources: Wikipedia (wiki_raw.py), National Register records and forms (form.py), the Maine state parks page for Fort Popham,
# the Portal 31 mine tour's own page, a PBS "House With a History" episode page and the Western Nevada Historic Photo Collection.
from data_b import N
from data_ma import W
BATCH={'key':'leads_xggy','label':'Leads: Fort Popham, the Lynch coal camp and the Sparks mansion','added':'2026-12-05 21:51'}

PLACES=[
N('fort-popham-phippsburg-me','Fort Popham','Phippsburg','mec','fort','standing',43.75501,-69.78381,'exact','open','drive','forts','1861–1869',
  'A half-moon granite fort at the mouth of the Kennebec River, begun during the Civil War as part of the Third System of coastal forts and never finished: work stopped in 1869 with two of three planned tiers built, because rifled guns had made masonry forts obsolete. Wikipedia gives the start of work as 1861 and the state park page as 1862. It was garrisoned at the end of the Civil War and again in the Spanish–American War and World War I. Small batteries stood on the point before it, during the Revolution and from 1808. The Popham Colony of 1607, the first English attempt to settle New England, lay about 500 m to the west; that site is mostly private land and was known only by excavation.',
  'The curved granite wall, about 30 feet high and over 500 feet round, enclosing a parade ground, with a spiral stone staircase at each end leading to the upper tier (Register form). A 100-pounder Parrott gun sits near the fort grounds. Visitors walk through the fort on their own.',
  'An unfinished Civil War granite fort on the Kennebec, the most visited state park in Maine in 2024.',
  'Fort Popham State Historic Site, Maine Bureau of Parks and Lands, 219 Popham Road (Route 209), where the road ends at the fort\'s parking, about 15 miles from Bath and two miles past Popham Beach State Park. A fee is charged in season. Out of season visitors may park outside the gate and walk in during the same hours; facilities are then closed. Hours from the state park page.',
  [W('Fort Popham'),['Fort Popham State Historic Site (Maine Bureau of Parks and Lands)','https://www.maine.gov/fortpopham'],['National Register record, Fort Popham Memorial (69000012)','https://npgallery.nps.gov/AssetDetail/NRIS/69000012'],W('Popham Colony')],
  conf='mixed',brick='?',hours='April 15 to October 30, daily 9 a.m. to sunset; off season walk in from outside the gate, same hours'),

N('lynch-coal-camp-portal-31-ky','Lynch coal camp and Portal 31','Lynch','ky','town','standing',36.96623,-82.91771,'site','open','drive','','1917–',
  'Lynch was laid out in 1917 by the U.S. Coal and Coke Company, a subsidiary of U.S. Steel, as a company town for its mines, and named for the company\'s head, Thomas Lynch. By the 1940s it had about 10,000 people, a hospital and a movie theatre; the mine tour\'s page calls it the world\'s largest coal camp, with people from 38 nations. Portal 31 is one of the company\'s mine entrances: on February 12, 1923, miners there are said to have loaded 12,820 tons of coal in one nine-hour shift, a world record at the time. Mining declined in the 1960s and 1970s, and the railroad to Lynch was abandoned in 1996. The town is listed on the National Register as the Lynch Historic District (2003).',
  'At Portal 31, a rail car ride into the mine in miner\'s gear, with animated exhibits, and the restored 1920s lamphouse, bathhouse and L&N railroad depot. A walking tour of 35 signs runs through the town, with a black granite monument to John L. Lewis and a memorial to the miners of U.S. Steel\'s District 1. The houses and other buildings of the historic district were not checked one by one.',
  'Ride a rail car into a U.S. Steel coal mine in what was called the largest coal camp in the world.',
  'Portal 31 Underground Mine Tour, Lynch, Harlan County, reached by Kentucky Route 160. Tours of about 45 minutes leave on the hour, for 10 to 15 adults at a time; reservations are suggested (606-848-3131) and admission is charged. The streets of the town are public; the houses are private. Hours and prices from the tour\'s own page.',
  [W('Lynch, Kentucky'),['Portal 31 Underground Mine Tour','https://www.portal31.org/'],['National Register record, Lynch Historic District (03000086)','https://npgallery.nps.gov/AssetDetail/NRIS/03000086']],
  brick='?',hours='Tuesday to Saturday 10 a.m. to 5 p.m.; mine tours leave on the hour'),

N('alamo-ranchhouse-sparks-mansion-nv','Alamo Ranchhouse (Sparks Mansion)','Pleasant Valley, Washoe County','nv','landmark','standing',39.36307,-119.75853,'site','view','drive','','1887–1908',
  'The ranch house of John Sparks, governor of Nevada from 1903 until his death in 1908, and later of the cattle baron William H. Moffat. Sparks bought the property, with a smaller house that had stood at a busy crossroads of pioneer roads, in 1887, named it the Alamo after the Texas mission, and enlarged the house into a 14-room mansion at the heart of a 2,500-acre ranch on South Virginia Street at Peckham Lane in Reno. In December 1978, with the ranch down to about 14 acres and the city closing in, the house and its 60-foot water tower were moved about nine miles south to their present place on US 395, set the same way they had faced before. It was listed on the National Register in 1979.',
  'A one-and-a-half-storey house with bay windows, a large front porch with fluted columns on octagonal bases and dentil work, and a sleeping porch upstairs; it is set back more than 200 feet from the highway (Register form and PBS). Inside, mahogany and white oak woodwork and a dining room atrium said to have been added in 1917; a private home, so the interior is not open.',
  'A Nevada governor\'s mansion that was moved nine miles down the highway in 1978.',
  'A private home at 20205 South Virginia Street (US 395) between Reno and Washoe Valley. Look from the highway side only; do not enter the grounds.',
  [W('Alamo Ranchhouse'),['National Register record and form, Alamo Ranchhouse (79001466)','https://npgallery.nps.gov/AssetDetail/NRIS/79001466'],['House With a History: Sparks Mansion (PBS Reno)','https://www.pbs.org/video/sparks-mansion-f4nimt'],['Western Nevada Historic Photo Collection: Sparks Mansion','https://wnhpc.com/details/photo1724']],
  brick='?'),
]

PIN_NOTES={
 'fort-popham-phippsburg-me':'Started from the coordinate on the Maine state park page, which fell on the outer wall at the water; moved about 37 m west onto the fort on the state aerial.',
 'lynch-coal-camp-portal-31-ky':'The Portal 31 mine entrance as mapped in OpenStreetMap, looked at on the aerial; the town spreads along Looney Creek around it.',
 'alamo-ranchhouse-sparks-mansion-nv':'Address point for 20205 South Virginia Street from the ArcGIS geocoder, looked at on the aerial.',
}
