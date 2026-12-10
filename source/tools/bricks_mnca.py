# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'center-of-progress-building-nys-fairgrounds':('?', 'Looked: Picture is a crowd on the fairgrounds midway; the Center of Progress Building is not identifiable in it', '', ''),
 'first-presbyterian-church-springfield-il':('yes', 'Photo of the church exterior: red brick walls and towers with stone trim; https://en.wikipedia.org/wiki/First_Presbyterian_Church_(Springfield,_Illinois)', 'red', ''),
 'lily-dale':('?', 'Looked: Picture shows two clapboard Victorian cottages; Lily Dale is a whole community, so two houses do not settle brick', '', ''),
 'north-blenheim-historic-district':('?', 'Looked: Only picture is captioned as one house (Chapman House) in a whole hamlet district; one house does not settle brick for the district', '', ''),
 'princes-bay-light-mount-loretto':('no', "Old postcard of Princes Bay Light House: walls of coursed stone blocks, no brick seen; https://en.wikipedia.org/wiki/Prince's_Bay_Light", 'none', ''),
 'sheridan-flouring-mills-mill-inn':('no', 'Photo of the Mill Inn: grey concrete grain silos and a tan, smooth-walled hotel tower; no red brick shows, hotel facing could be stucco or panel; https://commons.wikimedia.org/wiki/File:The_Mill_Inn_(Sheridan,_Wyoming).jpg', 'maybe', ''),
}
