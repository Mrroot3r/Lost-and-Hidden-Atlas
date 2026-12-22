# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'boggy-depot-ok':('?', 'Looked: article names no picture; none found to settle it', '', ''),
 'brandywine-springs-park':('?', 'Looked: article names no picture; amusement park site', '', ''),
 'cottage-row-historic-district-saranac-lake':('?', 'Looked: picture shows one shingled cottage (brick chimney only) of a whole district; does not settle the district', '', ''),
 'fairview-manor-clayton':('no', 'walls of rounded fieldstone/cobbles, no brick; https://en.wikipedia.org/wiki/Fairview_Manor', 'none', ''),
 'first-baptist-church-interlaken':('yes', 'red brick walls with stone trim and sills, brick tower; https://en.wikipedia.org/wiki/First_Baptist_Church_of_Interlaken', 'red', ''),
 'indian-fields-cemetery':('?', 'Looked: article (Alcove) picture is a paper mill chimney, not the cemetery', '', ''),
 'jonathan-child-house-rochester':('no', 'walls painted/rendered cream with no courses visible; no red brick shows; https://en.wikipedia.org/wiki/Jonathan_Child_House_&_Brewster–Burke_House_Historic_District', 'maybe', ''),
 'menands-manor':('?', 'Looked: article names no picture; none found to settle it', '', ''),
 'montauk-manor':('some', 'red brick towers, piers and chimneys with white stucco and half-timbering; https://en.wikipedia.org/wiki/Montauk_Manor', 'red', ''),
 'oswego-city-library':('?', 'Looked: black-and-white photograph (1966-67): brick walls plainly, but red cannot be told', '', ''),
 'richmond-hill-livingston':('yes', 'two-storey house with red brick walls on a stone basement; https://en.wikipedia.org/wiki/Richmond_Hill_(Livingston,_New_York)', 'red', ''),
 'saint-marys-college-le-mans-hall':('?', 'Looked: picture is the Haggar College Center, another building of the campus', '', ''),
 'sidney-historic-district':('?', 'Looked: picture shows one red brick municipal building of a whole historic district; does not settle the district', '', ''),
 'st-patricks-church-syracuse':('?', 'Looked: black-and-white 1890 print of brick-looking church; colour cannot be told', '', ''),
 'st-pauls-lutheran-schoharie':('yes', "walls of red brick, white-trimmed windows; https://en.wikipedia.org/wiki/St._Paul's_Lutheran_Church_Historic_District", 'red', ''),
 'st-stephens-episcopal-church-olean':('no', "rough-faced brownstone/sandstone walls, no brick; https://en.wikipedia.org/wiki/St._Stephen's_Episcopal_Church_(Olean,_New_York)", 'none', ''),
}
