# Alaska lighthouses the Atlas did not have, from the list of lighthouses in Alaska: read from Wikipedia, the National Register records and forms that
# open, Lighthousefriends.com and the Lighthouse Directory.
from data_b import N
from data_ma import W

def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def LF(n): return ['Lighthousefriends.com', 'https://www.lighthousefriends.com/light.asp?ID=' + n]
LD = ['The Lighthouse Directory: Alaska', 'https://www.ibiblio.org/lighthouse/ak.htm']
LHS = 'US Lighthouse Service'

BATCH={'key':'light_ak','label':'Lighthouses, Alaska','added':'2026-12-23 03:52'}

PLACES=[
N('cape-decision-light-kuiu-island','Cape Decision Light','Kuiu Island','ak','light','standing',56.00151,-134.1360,'exact','boat','boat','','1929-1932',
  'The last of Alaska\'s big lighthouses. When the steamer Ramona was lost in fog close by in 1911 a newspaper blamed the want of a light on this cape, but the work only began in September 1929, and the lamp was lit on March 15, 1932. It was the first in Alaska to run on electricity. On December 22, 1935, a new keeper, Ernest Evanson, went out in a small boat for supplies, his motor failed, and he was never found. In October 1989 a fire, likely from barrels of burning trash, took the boathouse and part of the pier.',
  look='A square concrete building with a tower rising from the middle of its roof to about 75 feet, in the plain Moderne style of its day: white walls, sunk panels and a red roof with the letters V CDE painted across it. A boardwalk crosses the rocks to it from the dock.',
  hook='Alaska\'s last great lighthouse, and a keeper who vanished.',
  accn='Owned by the Cape Decision Lighthouse Society, which has been restoring it. Far from any road or town and hard to reach, usually by helicopter from Petersburg or by boat. Lighthousefriends.com says visitors who sign a waiver may see the grounds and tower, and the Lighthouse Directory lists the tower as closed, so ask the society first.',
  links=[W('Cape Decision Light'), NF('62458c50-733c-43e9-8d6a-c1210f1095b2'), LF('1049'), LD], conf='mixed',
  brick='no', bcol='none', arch=LHS, archw='National Register form'),

N('five-finger-islands-light','Five Finger Islands Light','Petersburg','ak','light','standing',57.27039,-133.63155,'exact','boat','boat','','1902, 1935',
  'Often called Alaska\'s first lighthouse, lit in March 1902. In 1903 the keepers flagged down the steamer Amur: they had been living on flour and fish. In December 1933 the pipes froze, and a blowtorch used to thaw them set the wooden building on fire. A keeper ran back in to save what he took for the logbook and came out holding a Sears catalog. The concrete lighthouse was in service by December 1935. In August 1984 it was the last light in Alaska to lose its keepers.',
  look='A square concrete building with a tower in the middle, about 68 feet tall, in a plain Art Deco style, painted white with green trim, on a small rocky island. The boathouse and carpenter\'s shop of 1902 were saved from the fire and still stand. In 2011 whale researchers here counted up to 100 humpbacks on a good day.',
  hook='He ran into the fire for the logbook and saved the Sears catalog.',
  accn='On an island about 37 miles northwest of Petersburg, owned by the Five Finger Lighthouse Society. The grounds are open and the tower is shown by arrangement; reached only by boat or helicopter. It can be seen from Alaska ferries and whale-watching trips.',
  links=[W('Five Finger Islands Light'), NF('15fcb8d9-5a74-4a7f-9fc9-f81e6d955a86'), LF('825'), LD],
  brick='no', bcol='none', arch=LHS, archw='National Register record names the Lighthouse Service'),

N('mary-island-light-ketchikan','Mary Island Light','Ketchikan','ak','light','standing',55.09901,-131.18263,'exact','boat','boat','','1903, 1937',
  'Ships coming north from Canada passed this light on the way to Ketchikan from July 15, 1903. On December 30, 1920, the assistant keeper, Herbert Scott, and two high school boys were caught in a blizzard four miles from the station. One boy walked for more than 21 hours and got back. The other, Leslie Williams, was found at the foot of a cliff near the light, and Scott had crawled more than two miles before he died. Edward Pierce, six months old, the son of a relief keeper, was buried on the bluff in 1926. In 1964 a crewman brewed beer in a jar in the basement, and it was hidden in the woods when an inspecting officer was on the way.',
  look='Only the concrete light and fog signal building of 1937 still stands, a white block with a square tower about 61 feet tall in the Moderne style. Its windows and front door are gone and it is close to an empty shell, but the medallion of the old Lighthouse Service, with an eagle, a sailing ship and a lighthouse, is recorded over the doorway. Foundations of the houses are in the brush around it.',
  hook='An empty Art Deco lighthouse with a keeper\'s child buried beside it.',
  accn='Owned by the US Coast Guard. Boat only, about 25 miles south of Ketchikan. The Lighthouse Directory says the site is open and the tower closed; Lighthousefriends.com says the grounds are closed too.',
  links=[W('Mary Island Light'), NF('01b06db0-62c1-4936-8575-889626a506ed'), LF('822'), LD], conf='mixed',
  brick='no', bcol='none', arch='US Lighthouse Service; Edwin Laird; D. A. Chase', archw='National Register form'),

N('tree-point-light-ketchikan','Tree Point Light','Ketchikan','ak','light','standing',54.80293,-130.93394,'exact','boat','boat','','1904, 1935',
  'The southernmost of Alaska\'s old light stations, about seven miles from the Canadian border. Lighthousefriends.com calls it the only lighthouse built on the Alaska mainland. It was lit on April 30, 1904. In 1954 a crewman drunk on smuggled whiskey split the lighthouse door with a hunting arrow, and the officer in charge locked himself in and radioed for help. In 1974 a contract was signed to tear down everything but the tower. The contractor defaulted, and so more is left here than at any other station in this part of Alaska.',
  look='A white concrete tower about 60 feet tall in an Art Deco style, finished in 1935, rising from a fog signal building on the rocks, with most of its windows and doors gone. Back in the woods are one keeper\'s house, in poor shape, two oil houses, a boathouse and the line of the old tramway. The foundation of the wooden light of 1904 is there too.',
  hook='Saved because the wrecking crew never showed up.',
  accn='Owned by the US Coast Guard. About 45 miles southeast of Ketchikan, best seen from the air or the water. Lighthousefriends.com says the grounds and buildings are closed.',
  links=[W('Tree Point Light'), NF('3e6cc693-aef7-4aa1-a124-dcaa12e4087e'), LF('817'), LD],
  brick='no', bcol='none', arch='US Lighthouse Service; Edwin Laird; D. A. Chase', archw='National Register form; Lighthousefriends.com calls Laird the designer'),

N('point-sherman-light-lynn-canal','Point Sherman Light, keeper\'s house','Lynn Canal','ak','light','ruins',58.85313,-135.15153,'site','view','boat','','1904',
  'A small light on the way up to Skagway, built in the summer of 1904 and lit on October 18. The first keeper, Andrew Jackson, was proud of his garden. In a letter of 1907 he told of his potatoes: the tops stood over five feet tall, and one hill gave up to 40 of them. The last keeper was replaced by an automatic gas light in 1911.',
  look='The six-sided beacon is gone. The Lighthouse Directory says the small wooden keeper\'s house is still there, in very poor condition; Wikipedia says that nothing stands. The aerial picture shows only woods behind the beach.',
  hook='The keeper grew potatoes with tops five feet tall.',
  accn='Closed, and reached only by water. The point can be seen from the ferries between Juneau, Haines and Skagway.',
  links=[W('Point Sherman Light'), LF('876'), LD], conf='mixed',
  brick='no', bcol='none'),

N('lincoln-rock-light-clarence-strait','Lincoln Rock Light','Clarence Strait','ak','light','ruins',56.05668,-132.69764,'exact','view','boat','','1903',
  'The rock fought back from the start: the first contractor lost his lumber, a small steamer and a barge trying to build on it. The light was finished in 1903. On November 28, 1909, the sea went right over it, broke in a wall and carried off the boats and the food. The keepers\' distress signals went unnoticed by one ship before an Army vessel took them off. After that only the lamp stayed on the rock and the keepers lived on Lincoln Island, a third of a mile east. On July 9, 1923, President Harding\'s ship passed, and the log says why nobody saluted: "Did not put flag out as sun was not up yet and President would be asleep."',
  look='A bare rock in the strait with the concrete base of the 1903 lighthouse and a modern steel light on top of it. Lincoln Island has only the concrete foundations of the keepers\' station.',
  hook='No salute: the President would be asleep.',
  accn='Off the west side of Etolin Island and seen from the water. The light belongs to the US Coast Guard; whether anyone may land was not checked.',
  links=[W('Lincoln Rock Light'), LF('1782'), LD],
  brick='no', bcol='none'),

N('scotch-cap-light-unimak-island','Scotch Cap Light, ruins','Unimak Island','ak','light','ruins',54.39461,-164.74461,'site','boat','boat','','1903, 1940',
  'At 2:18 in the morning on April 1, 1946, a wave more than 100 feet high struck this lighthouse, a strong concrete building only six years old, and wiped it out. All five men of its crew were killed: Anthony Petit, Leonard Pickering, Dewey Dykstra, Paul Ness and Jack Colvin. The wave went on across the Pacific. When the ship Columbia was wrecked nearby in 1909, her 194 people lived at the light for two weeks.',
  look='Broken pieces of concrete and scattered debris where the 1940 lighthouse stood. A bronze plaque of 1962 honors the five men. A plain modern light stands nearby. The aerial picture shows two roofless concrete shells on the grass above the shore, which may be what is left of the station built after the wave.',
  hook='The lighthouse taken by a wave 100 feet high.',
  accn='On the southwest corner of Unimak Island in the Aleutians, with no road and no town near. Reached or seen only by boat or small plane. The US Coast Guard keeps the modern light; the landing rules of the wildlife refuge on the island were not checked.',
  links=[W('Scotch Cap Light'), LF('1780'), LD],
  brick='no', bcol='none'),
]

PIN_NOTES={
 'cape-decision-light-kuiu-island':"OpenStreetMap's coordinate for the lighthouse; the aerial picture shows the tower at the point.",
 'five-finger-islands-light':"OpenStreetMap's coordinate for the lighthouse; the aerial picture shows the tower at the point.",
 'mary-island-light-ketchikan':"OpenStreetMap's coordinate for the lighthouse; the federal aerial picture shows the building and the shadow of its tower at the point.",
 'tree-point-light-ketchikan':"OpenStreetMap's coordinate for the lighthouse; the federal aerial picture shows the white building at the point.",
 'point-sherman-light-lynn-canal':"Wikipedia's coordinate, at the edge of the woods behind the beach; no building can be made out on the aerial picture, and Lighthousefriends.com puts the light about 170 m farther north.",
 'lincoln-rock-light-clarence-strait':"OpenStreetMap's coordinate for the light; the aerial picture shows a pale block at the north end of the bare rock.",
 'scotch-cap-light-unimak-island':"OpenStreetMap's coordinate for the light; the aerial picture shows roofless concrete remains beside the point and up the slope from it. Which spot the 1940 lighthouse stood on could not be told.",
}
