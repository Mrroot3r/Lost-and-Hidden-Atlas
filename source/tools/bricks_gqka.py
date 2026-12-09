# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'eastern-state-hospital-lexington-ky':('?', "Looked: the article's first picture is a newspaper clipping about the Williamsburg hospital, not this building", '', ''),
 'fort-worth-hall-swbts':('?', "Looked: the article's first picture is the seminary seal, not this building", '', ''),
 'glenn-springs-big-bend':('?', "Looked: the article's first picture is a topographic map", '', ''),
 'hamilton-ghost-town-nv':('?', 'Looked: picture is one ruined facade (Wells Fargo building) in a whole ghost town; does not settle the place', '', ''),
 'mckinley-national-memorial':('?', "Looked: the article's first picture is the neighbouring presidential museum, not the memorial itself", '', ''),
 'michigan-central-station':('no', 'tower is a pale tan facing with no red; base is gray stone; cannot tell brick from stone or terracotta; https://en.wikipedia.org/wiki/Michigan_Central_Station', 'maybe', ''),
 'middle-mill-historic-district-new-york-mills':('?', 'Looked: photo shows red brick on an octagonal outbuilding that is one contributing property of the district, not Mill No. 2 itself', '', ''),
 'pascagoula-ln-depot':('some', 'white wooden clapboard depot; only the chimney is red brick; https://commons.wikimedia.org/wiki/File:Pascagoula_L%26N_Depot_Sept_2012_03.jpg', 'red', ''),
 'pompion-hill-chapel':('?', 'Looked: black-and-white photo shows brick walls with courses, but red cannot be told from other colours', '', ''),
}
