# Texas lighthouses the Atlas did not have, from the list of lighthouses in Texas: read from Wikipedia, Lighthousefriends.com, the Lighthouse
# Directory, the Texas Historical Commission and the Historical Marker Database.
from data_b import N
from data_ma import W

def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Southeast Texas', 'https://www.ibiblio.org/lighthouse/tx.htm']
LS = ['The Lighthouse Directory: South and Central Texas', 'https://www.ibiblio.org/lighthouse/txs.htm']

BATCH={'key':'light_tx','label':'Lighthouses, Texas','added':'2026-12-23 03:52'}

PLACES=[
N('aransas-pass-light-port-aransas','Aransas Pass Light (Lydia Ann)','Port Aransas','tx','light','standing',27.86418,-97.05642,'exact','view','boat','','1857',
  'A small brick lighthouse in the marsh behind the islands, with its keepers\' houses round it on boardwalks. On Christmas Day of 1862 the Confederate General Magruder ordered the tower destroyed. A hurricane on August 18, 1916 leveled the brick keeper\'s house and tore the porches off the wooden one. The pass itself moved away from the light, which was put out in 1952. A private owner restored the station and lit it again on July 3, 1988, and it is still looked after by a caretaker who lives there.',
  look='An eight-sided red brick tower about 68 feet tall among wooden houses on stilts and long docks, on the edge of the Lydia Ann Channel.',
  hook='A brick lighthouse with a caretaker still living beside it.',
  accn='On Harbor Island, on the Lydia Ann Channel north of Port Aransas. Privately owned; the grounds and tower are closed. The channel is public water, so it can be seen from a boat, and at a distance by looking up the waterway from Port Aransas.',
  links=[W('Aransas Pass Light Station'), LF('158'), LS], brick='yes', bcol='red'),

N('halfmoon-reef-light-port-lavaca','Halfmoon Reef Light','Port Lavaca','tx','light','standing',28.63690,-96.61727,'exact','open','drive','','1858, moved 1943 and 1979',
  'It stood on iron legs in Matagorda Bay from 1858, and of all the Texas lighthouses of its kind it is the only one left. One keeper\'s daughter walked in her sleep, a bad habit in a house with water all round, so every night her toe was tied by a string to her sister\'s. The storm of 1875 that wrecked Indianola hardly hurt it. One in 1942 left it sagging, and the Coast Guard sold it. It was brought ashore by barge in 1943 for a dredging company, and later given to the county and moved here.',
  look='A white six-sided wooden house with green trim, a porch all round and a small lantern on the roof, standing on low piers on a lawn beside the highway.',
  hook='A keeper\'s girl was tied to her sister by the toe so she would not sleepwalk into the bay.',
  accn='Beside Highway 35 at the west end of the Lavaca Bay causeway, next to the Bauer Community Center, where you ask to be let in. It belongs to the county and serves as a visitor center.',
  hours='?', links=[W('Halfmoon Reef Light'), LF('155'), LS], brick='no'),

N('matagorda-island-light-port-oconnor','Matagorda Island Light','Port O\'Connor','tx','light','standing',28.33785,-96.42400,'exact','boat','boat','','1852, moved 1873',
  'The oldest lighthouse in Texas, made of iron plates cast in Baltimore and first lit in December 1852. Confederate soldiers tried to blow it up and broke six of the plates. The sea was also eating the ground under it, so it was taken down, and lit again on higher ground on September 1, 1873. In the hurricane of August 1886 the keepers and their families took refuge inside with four feet of water on the floor, and the tower swayed so hard that the lens fell out. The keepers\' graveyard is close by.',
  look='A tapering iron tower about 79 feet tall, painted black, alone on a grassy barrier island. It once had bands of white, red and black.',
  hook='The oldest lighthouse in Texas survived a Confederate bomb and a storm that shook its lens out.',
  accn='On Matagorda Island, reached only by boat; the lighthouse is about three miles from the dock. The grounds are open and the tower is closed, though the stair shows through a window. The state parks department and the US Fish and Wildlife Service both have a part in the island, and sources differ on which owns the tower.',
  links=[W('Matagorda Island Light'), LF('156'), LS], conf='mixed', brick='no', builder='Murray and Hazlehurst', archw='Wikipedia names the Baltimore ironworks that had the contract'),

N('point-bolivar-light-port-bolivar','Point Bolivar Light','Port Bolivar','tx','light','standing',29.36680,-94.76696,'exact','view','drive','','1872',
  'When the great hurricane of September 1900 came over the Bolivar Peninsula, at least 125 people climbed into this tower and lived. They caught rain in a bucket held out at the top, and the keeper, H. C. Claiborne, and his wife fed them until the food ran out. Sixty more sat on the same stairs in the storm of 1915. An earlier iron lighthouse here was pulled down in the Civil War. This one went dark on May 29, 1933, and was sold in 1947. The 1970 film My Sweet Charlie was made here.',
  look='A round iron tower 117 feet tall between two old keepers\' houses. It had rusted dark brown, and was painted again in black and white bands in 2024. The lantern was lifted off on May 15, 2023 to be repaired.',
  hook='At least 125 people rode out the 1900 hurricane on its stairs.',
  accn='Privately owned; the grounds and tower are closed. It is easily seen from the road, Highway 87, near 7th Street.',
  links=[W('Point Bolivar Light'), LF('152'), LD], conf='mixed', brick='no', builder='Bailey and Debevoise', archw='Lighthousefriends.com names the New York firm that supplied the tower'),

N('point-isabel-light-port-isabel','Point Isabel Lighthouse','Port Isabel','tx','light','standing',26.07777,-97.20753,'exact','open','drive','','1853',
  'A white brick lighthouse on the town square, first lit on March 20, 1853, and used as a lookout by both sides in the Civil War. In 1888 it was put out because it turned out that the government did not own the ground it stood on. The land was finally bought, and it burned again from 1895 to 1905. The state took it over in 1950. A new lens, a copy of the kind it once had, was lit on December 9, 2022.',
  look='A stout round tower of white painted brick with a black lantern, on a green mound in the middle of town, with a copy of the keeper\'s house beside it.',
  hook='It was shut off when the government found it did not own the land.',
  accn='A state historic site run by the city, in the middle of Port Isabel by Highway 100. There is a charge, and the climb depends on the weather. Children must be at least five.',
  hours='Daily 9 am to 6 pm; summer 10 am to 9 pm',
  links=[['Texas Historical Commission: Port Isabel Lighthouse','https://thc.texas.gov/state-historic-sites/port-isabel-lighthouse/plan-your-visit-port-isabel-lighthouse'], W('Point Isabel Light'), LF('159'), LS], conf='mixed', brick='no', bcol='painted', builder='John E. Garrey', archw='Lighthousefriends.com names the contractor, of Brownsville'),

N('brazos-santiago-light-south-padre-island','Brazos Santiago Light and Coast Guard Station','South Padre Island','tx','light','standing',26.07446,-97.16412,'site','view','drive','','about 1923',
  'The last light of the Brazos Santiago Pass shone from the roof of a Coast Guard building. The Confederates destroyed one earlier beacon here, a hurricane took another in 1874, and the third, a house on iron legs in the water, burned in March 1940 when painters set it alight by accident. By 1943 the light was on the Coast Guard station. The old station house of the 1920s, built with a lookout tower for the men who patrolled the coast and went out to rescues, still stands and is now a laboratory for studying the sea.',
  look='A long station house with a red roof, raised on piles, beside the road to the present Coast Guard station.',
  hook='After painters burned down the lighthouse, its light moved to the Coast Guard\'s roof.',
  accn='On Wallace Reed Road by Isla Blanca Park, at the south end of the island. A university marine laboratory; look from the road. Whether visitors are let in was not found. No page read says in so many words that the light was on this building and not on another at the station.',
  links=[['Texas Historical Commission marker','https://atlas.thc.texas.gov/Details/5061000032'], ['US Life-Saving Service Heritage Association','https://uslife-savingservice.org/station-sites/brazos-port-isabel-since-1940/'], LF('1792'), LS], conf='mixed', brick='?', arch='Victor Mindeleff', archw='The US Life-Saving Service Heritage Association names the designer of the station type'),

N('sabine-bank-lighthouse-lantern-sabine-pass','Sabine Bank Lighthouse Lantern','Sabine Pass','tx','light','standing',29.73482,-93.89390,'exact','public','drive','','1906, moved 2004',
  'The top twenty feet of a lighthouse that stood out of sight of land. The Sabine Bank Light was an iron tower made in Detroit and lit on March 15, 1906 in the open Gulf, and ship pilots called it the Eighteen Mile Light. Life on it was hard: in 1915 a storm spoiled the drinking water and drove the keepers off, and in 1920 one of them drifted two and a half days in a boat with no food. The tower was cut down in 2002. Two local men saved the top and set it up in this park in May 2004.',
  look='A round iron watch room with a glass lantern on top, standing at ground level on the grass of a small town park.',
  hook='The top of an iron lighthouse from the open sea, now standing in a town park.',
  accn='In the Lions Park on Broadway in Sabine Pass, on the right going south. Owned by the city; the park is open ground.',
  links=[W('Sabine Bank Light'), LF('150'), ['Historical Marker Database','https://www.hmdb.org/m.asp?m=118814'], LD], brick='no'),

N('sabine-bank-light-gulf-of-mexico','Sabine Bank Light','Sabine Pass','tx','light','traces',29.47270,-93.72260,'site','boat','boat','','1906, tower removed 2002',
  'The iron and concrete foot of a lighthouse built from 1904 to 1906 in the open Gulf. The caisson was sunk twenty feet into the shoal in eighteen feet of water. When a storm came in October 1905 the builders took shelter in the half-finished tower. It lost its keepers early, in the 1920s, and in the Second World War was manned again as a lookout. The tower was removed in 2002, and a small steel frame with a light now stands on the old base.',
  look='A round caisson standing in the sea with a modern steel frame about 20 feet tall on top. The lantern of the old tower is in a park at Sabine Pass.',
  hook='The base of a 1906 lighthouse is still at work fifteen miles out in the Gulf.',
  accn='In open water about 15 miles off the mouth of the Sabine River, seen only from a boat. Owned by the Coast Guard and a working light; keep off.',
  links=[W('Sabine Bank Light'), LF('150'), LD], brick='no'),

N('brazos-river-lighthouse-lantern-angleton','Brazos River Lighthouse Lantern','Angleton','tx','light','standing',29.16885,-95.43178,'site','public','drive','','1896',
  'The top of a lighthouse that stood at the mouth of the Brazos River, set up by the old county courthouse. The iron tower was first lit on May 30, 1896. The hurricane of 1900 destroyed a smaller light at the station and damaged its buildings. In 1913 the keeper and his assistant rescued three men from a burning dredge. It was put out in 1967, when a chemical company bought the ground, and the tower was taken apart. People who had tried to save all of it managed to save the lantern and its glass lens.',
  look='An iron lantern room from the top of a tower, on the lawn under big trees. The great lens is kept indoors, in the museum in the old courthouse.',
  hook='All that was saved of a 96-foot iron lighthouse.',
  accn='On North Velasco Street beside the Brazoria County Historical Museum, 100 East Cedar Street, Angleton. The lantern is outdoors. The museum is free and closed on Sundays.',
  links=[LF('1791'), ['Historical Marker Database','https://www.hmdb.org/m.asp?m=173314'], LD], brick='no'),

N('galveston-jetty-lighthouse-lantern-galveston','Galveston Jetty Lighthouse Lantern','Galveston','tx','light','standing',29.28536,-94.80730,'exact','public','drive','','1918, moved 2006',
  'The lantern of the Galveston Jetty Lighthouse, which was begun in 1914, was half built when the hurricane of 1915 hit, and was first lit on November 12, 1918. It stood at the end of the south jetty on iron legs, and they rusted through: on May 2, 2000 a storm tipped the whole lighthouse into the sea. The Coast Guard fished out the lantern and lent it to the college, which put it on a new tower dedicated in November 2006.',
  look='An old iron lantern on top of a new steel tower about 40 feet tall, at the corner of the campus. Only the lantern is from the lighthouse.',
  hook='The rest of the lighthouse fell into the Gulf in a storm in May 2000.',
  accn='In Beacon Square at Galveston College, at the corner of 39th Street and Avenue Q; open ground, seen from the sidewalk. The lens belongs to the county museum.',
  links=[LF('154'), ['Galveston College on the beacon','https://gc.edu/news/gc-beacon-restored-after-recent-renovation.php'], LD], brick='no'),
]

PIN_NOTES={
 'aransas-pass-light-port-aransas':'On the tower at the northeast end of the station, seen with its shadow on the federal aerial.',
 'halfmoon-reef-light-port-lavaca':'On the six-sided roof beside the highway, seen on the satellite picture.',
 'matagorda-island-light-port-oconnor':'On the tower in its ring path, seen with its long shadow on the satellite picture.',
 'point-bolivar-light-port-bolivar':'On the banded tower between the two houses, seen on the satellite picture.',
 'point-isabel-light-port-isabel':'On the white tower in the square, seen on the satellite picture.',
 'brazos-santiago-light-south-padre-island':'On the red-roofed building beside Wallace Reed Road, some 35 meters from the position the state marker record gives; taken to be the old station house.',
 'sabine-bank-lighthouse-lantern-sabine-pass':'On the lantern in the park, seen on the satellite picture, at the position the marker record gives.',
 'sabine-bank-light-gulf-of-mexico':'The published position. No picture shows this water, so the light could not be seen.',
 'brazos-river-lighthouse-lantern-angleton':'At the position the marker record gives, on the courthouse lawn; trees hide most of the ground.',
 'galveston-jetty-lighthouse-lantern-galveston':'On the tower at the street corner, seen with its shadow on the federal aerial.',
}
