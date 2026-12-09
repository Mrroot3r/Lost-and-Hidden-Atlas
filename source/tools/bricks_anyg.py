# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'de-land-carnegie-library':('?', 'Looked: Only picture is a street view of the town of De Land (water tower, grain silos); the library cannot be picked out', '', ''),
 'montrose-plantation-house-tallulah':('?', 'Looked: Dark photo under a live oak; walls look white-painted or stuccoed with only a sliver of red brick at the far left edge, so the walls cannot be judged', '', ''),
 'old-labor-hall-barre':('yes', 'Photograph with the Old Labor Hall sign: red brick walls, pale stone sills; https://en.wikipedia.org/wiki/Socialist_Labor_Party_Hall', 'red', ''),
 'waverly-hills-sanatorium-ky':('yes', 'Photograph of the sanatorium front: walls of red brick with pale stone trim and entrance arches; https://en.wikipedia.org/wiki/Waverly_Hills_Sanatorium', 'red', ''),
 'white-horse-tavern-newport':('some', 'Red-painted clapboard house; the chimney on the ridge is red brick; https://en.wikipedia.org/wiki/White_Horse_Tavern_(Newport,_Rhode_Island)', 'red', ''),
 'woodrow-store-cleburne':('no', 'White clapboard store with stone-block porch piers; no brick; https://en.wikipedia.org/wiki/Woodrow_Store', 'none', ''),
}
