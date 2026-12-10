# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'alpine-tunnel-station':('?', "Looked: Only picture is titled as the tunnel's east portal, not the station", '', ''),
 'blackhand-gorge-canal-lock':('?', 'Looked: Picture shows a natural sandstone gorge cliff, not the canal locks', '', ''),
 'fort-pitt-sk':('?', 'Looked: Pictures are a battle drawing, a bison and a historic portrait; no photo of the site', '', ''),
 'fort-steele':('some', 'Wood-clad false-front buildings; only red brick chimneys show; https://en.wikipedia.org/wiki/Fort_Steele,_British_Columbia', 'red', ''),
 'hanton-city':('no', 'Photo of a dry-laid fieldstone foundation in woods; no brick; https://en.wikipedia.org/wiki/Hanton_City,_Rhode_Island', 'none', ''),
 'helvetia-swiss-village':('?', 'Looked: Only picture is a village sign; no building shown', '', ''),
 'inglis-falls-mill-ruins':('?', 'Looked: Pictures show the waterfall only, not the mill ruins', '', ''),
 'jewish-consumptives-relief-society-lakewood-co':('some', "Photo of the JCRS synagogue: red brick walls with stucco upper walls and dome; one building of the campus; https://en.wikipedia.org/wiki/Jewish_Consumptives'_Relief_Society", 'red', ''),
 'latourette-mill-long-valley':('?', 'Looked: Only picture is Zion Lutheran Church, a different building in the district', '', ''),
 'no-scum-allowed-saloon-white-oaks-nm':('?', 'Looked: Only picture is an unnamed old commercial building (sandstone) in White Oaks; cannot tell it is the saloon', '', ''),
 'oneonta-roundhouse':('?', 'Looked: Article is about the town; its pictures show City Hall, maps and streets, not the roundhouse site', '', ''),
 'riverside-cemetery-lowman':('no', 'Photo shows the iron-fenced cemetery gate, a boulder marker and gravestones on lawn; no brick structure visible; https://en.wikipedia.org/wiki/Riverside_Cemetery_(Lowman,_New_York)', 'none', ''),
 'woodlawn-cemetery-dc':('?', 'Looked: Picture shows only lawn, path and a few gravestones; no building or wall to judge', '', ''),
}
