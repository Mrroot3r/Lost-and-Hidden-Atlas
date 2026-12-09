# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'anchuca-vicksburg':('?', "Looked: Only picture is a 1936 black-and-white HABS photo; walls' colour cannot be told", '', ''),
 'detroit-observatory-ann-arbor':('no', 'Photo shows the observatory walls white, smooth, no courses visible (red brick belongs to the neighbouring hospital buildings, not this one); https://en.wikipedia.org/wiki/Detroit_Observatory', 'maybe', ''),
 'dudley-house-exeter':('no', 'Photo shows yellow clapboard-sided wooden walls; no brick; https://en.wikipedia.org/wiki/Dudley_House_(Exeter,_New_Hampshire)', 'none', ''),
 'first-presbyterian-covenant-erie':('no', 'Photo shows dark coursed stone walls with pale stone trim and tower; no brick; https://en.wikipedia.org/wiki/First_Presbyterian_Church_of_the_Covenant_(Erie,_Pennsylvania)', 'none', ''),
 'los-angeles-memorial-coliseum':('no', 'Aerial photo shows pale concrete/plaster walls and red seats; no brick; https://en.wikipedia.org/wiki/Los_Angeles_Memorial_Coliseum', 'none', ''),
 'osgoode-hall-toronto':('some', 'Photo shows red brick upper walls in the wings over a pale stone ground floor and stone trim, central block stone; https://en.wikipedia.org/wiki/Osgoode_Hall', 'red', ''),
}
