# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'eagle-river-light':('some', 'Photo shows a white-painted house and tower with a red brick chimney; the rest is white siding or paint; https://en.wikipedia.org/wiki/Eagle_River_Light', 'red', ''),
 'elks-lodge-ouray':('?', 'Looked: Only picture is an old black-and-white photograph; the walls look like light brick or stone but the colour cannot be told', '', ''),
 'henry-covered-bridge-mingo-creek':('no', 'Photo shows a wooden covered bridge with red-painted boards on stone abutments; no brick; https://en.wikipedia.org/wiki/Henry_Covered_Bridge_(Pennsylvania)', 'none', ''),
 'joseph-story-house-salem':('yes', 'Photo shows a three-storey house with red brick walls, white trim and red brick chimneys on a granite base; https://en.wikipedia.org/wiki/Joseph_Story_House', 'red', ''),
 'kamman-building-buffalo':('yes', 'Photo shows a four-storey building with red brick walls and sandstone lintels and trim; https://en.wikipedia.org/wiki/Kamman_Building', 'red', ''),
 'nash-hooper-house-hillsborough':('some', 'Photo shows a white clapboard house with two red brick chimneys; walls are wood; https://en.wikipedia.org/wiki/Nash-Hooper_House', 'red', ''),
 'old-south-church-copley-boston':('no', 'Photo shows a church of banded brown and tan stone with a green copper dome; no brick in its walls (the red brick building at right is next door); https://en.wikipedia.org/wiki/Old_South_Church_in_Boston', 'none', ''),
 'san-juan-bautista-plaza-ca':('?', "Looked: The article's picture is of one hotel on the plaza; the entry is a whole plaza and historic district, so one building does not settle it", '', ''),
 'scottish-rite-cathedral-pasadena':('no', 'Photo shows smooth cream-coloured walls (plaster, stucco or concrete) with no courses to be seen; no red brick shows; https://en.wikipedia.org/wiki/Scottish_Rite_Cathedral_(Pasadena,_California)', 'maybe', ''),
}
