# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'cable-car-barn-san-francisco':('?', "Looked: Article's first picture is a cable car on a street, not the barn; no picture of the building seen", '', ''),
 'fort-pitt-block-house-pittsburgh':('yes', 'Blockhouse walls of red brick with brick arch over the door, on a stone base; https://en.wikipedia.org/wiki/Fort_Pitt_Block_House', 'red', ''),
 'hassenplug-covered-bridge-mifflinburg':('no', 'Covered bridge with red-painted vertical board siding on stone abutments; no brick; https://en.wikipedia.org/wiki/Hassenplug_Bridge', 'none', ''),
 'hayes-covered-bridge-mifflinburg':('no', 'Covered bridge sheathed in red-painted corrugated metal on a stone abutment; no brick; https://en.wikipedia.org/wiki/Hayes_Bridge', 'none', ''),
 'ives-house-providence':('?', 'Looked: Black-and-white historic survey photograph: walls look brick but the colour cannot be told', '', ''),
 'loomis-homestead-windsor':('?', 'Looked: Only picture is a 1910 hand-coloured postcard: clapboard walls, chimneys; does not show the house as it stands, so not settled', '', ''),
 'michael-billmeyer-house-philadelphia':('some', 'Walls of rough fieldstone with brick chimneys (one red chimney visible); no red brick walls; https://en.wikipedia.org/wiki/Michael_Billmeyer_House', 'red', ''),
 'sweetwater-mansion-florence-al':('?', 'Looked: 1934 black-and-white survey photograph: walls are brick but the colour cannot be told', '', ''),
 'williams-mansion-charleston':('yes', 'Walls of dark red-brown brick with dark stone quoins and white porches; https://en.wikipedia.org/wiki/Williams_Mansion', 'red', ''),
 'zacke-cox-covered-bridge-mecca':('no', 'Wooden covered bridge, board siding painted white and red, wooden Burr arch truss; no brick; https://en.wikipedia.org/wiki/Zacke_Cox_Covered_Bridge', 'none', ''),
}
