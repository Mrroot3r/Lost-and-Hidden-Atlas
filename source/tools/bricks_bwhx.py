# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'andrew-dickson-white-house-cornell':('yes', 'Red brick walls with stone trim and slate mansard roof, clearly shown; https://en.wikipedia.org/wiki/Andrew_Dickson_White_House', 'red', ''),
 'brinkerhoff-street-historic-district-plattsburgh':('?', 'Looked: Only picture is a single house in a whole historic district; does not settle the district', '', ''),
 'clinton-house-ithaca':('no', 'Walls are covered in smooth stucco/render with no brick courses visible, under a white columned portico; https://en.wikipedia.org/wiki/Clinton_House_(Ithaca,_New_York)', 'maybe', ''),
 'gray-jewett-house-amsterdam':('yes', 'Red brick walls on both main floors with stone porch piers; gables shingled; https://en.wikipedia.org/wiki/Gray-Jewett_House', 'red', ''),
 'holy-rosary-church-rochester':('no', 'Walls are tan-brown brick (no red) with white trim and red tile roof accents; https://en.wikipedia.org/wiki/Holy_Rosary_Church_(Rochester,_New_York)', 'buff', ''),
 'hubbard-memorial-hall-dc':('?', 'Looked: Only picture is a montage of several buildings of the historic district; caption does not single out this hall', '', ''),
 'ithaca-falls-mill-ruins':('?', 'Looked: Picture shows the waterfall only; no mill ruins or walls visible', '', ''),
 'lime-rock-furnace-ct':('?', 'Looked: Only picture is a stone chapel in Lime Rock village, not the furnace; does not settle it', '', ''),
 'market-house-oswego':('yes', 'Red brick upper storeys over a stone base, plainly shown; https://en.wikipedia.org/wiki/Market_House_(Oswego,_New_York)', 'red', ''),
 'niagara-county-courthouse-lockport':('no', "Walls are tan rusticated stone with a stone portico; no brick in the walls; https://en.wikipedia.org/wiki/Niagara_County_Courthouse_and_County_Clerk's_Office", 'none', ''),
 'odd-fellows-lincoln-lodge-syracuse':('?', 'Looked: Only picture is a tinted 1915 postcard; its colours are not reliable and it shows the building as it was, not now', '', ''),
 'park-square-franklinville':('some', 'Picture shows the red brick municipal building on the square, with a brick-paved street; the rest of the district is not shown (a clapboard house at left); https://en.wikipedia.org/wiki/Park_Square_Historic_District_(Franklinville,_New_York)', 'red', ''),
 'peck-house-north-chatham':('no', 'White painted clapboard front; no brick in the walls (brick chimney only just visible as a pale cap); https://en.wikipedia.org/wiki/Peck_House_(Chatham,_New_York)', 'none', ''),
 'richmond-aqueduct':('?', 'Looked: Only picture is captioned as a stretch of the original canal ditch, not the aqueduct; does not settle it', '', ''),
 'st-francis-de-sales-geneva':('yes', 'Red brick tower and church with stone trim, plainly shown (warm evening light, brick courses clear); https://en.wikipedia.org/wiki/St._Francis_deSales_Church_(Geneva,_New_York)', 'red', ''),
 'wawayanda-furnace-nj':('?', 'Looked: Only picture the article names is captioned as mallards on the lake, not the furnace; does not settle it', '', ''),
}
