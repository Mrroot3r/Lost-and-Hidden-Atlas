# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'beersheba-springs-resort':('?', 'Looked: Only picture named is a valley view; no building shown.', '', ''),
 'cape-meares-lighthouse':('?', 'Looked: Only picture is the lighthouse lens; no walls shown.', '', ''),
 'heritage-hall-cincinnatus':('?', 'Looked: Picture is titled for the whole historic district; shows a white clapboard church but nothing confirms it is this building.', '', ''),
 'kaymoor-mine-ruins':('?', 'Looked: Black and white picture of a steel conveyor; no walls or coke ovens shown.', '', ''),
 'lewis-mill-telluride':('no', 'Weathered dark wooden board walls and metal roof; no brick; https://en.wikipedia.org/wiki/Lewis_Mill_(Telluride,_Colorado)', 'none', ''),
 'louisville-gardens-armory':('no', 'Sign reads Louisville Gardens; tan/buff brick upper walls with rusticated stone corners and base; no red brick; https://en.wikipedia.org/wiki/Louisville_Gardens', 'buff', ''),
 'rainier-bottling-plant-reno-nv':('yes', "Two-storey building with red-brown brick walls, blind arches and brick chimney; picture named for the plant's street address, 310 Spokane Street; https://en.wikipedia.org/wiki/Rainier_Brewing_Company_Bottling_Plant", 'red', ''),
 'st-johns-episcopal-montgomery':('no', "Cream rendered or stuccoed walls with no brick courses visible; street signs Madison and Perry; no red brick shows; https://en.wikipedia.org/wiki/St._John's_Episcopal_Church_(Montgomery,_Alabama)", 'maybe', ''),
 'tillinghast-mill-site':('no', 'Picture titled Tillinghast Mill Ruins: ruined walls of fieldstone, no brick; https://en.wikipedia.org/wiki/Tillinghast_Mill_Site', 'none', ''),
 'trolley-museum-of-new-york':('?', 'Looked: Only picture is a logo.', '', ''),
 'west-albany-shops':('?', 'Looked: Only picture is a locomotive in 1905; no building.', '', ''),
}
