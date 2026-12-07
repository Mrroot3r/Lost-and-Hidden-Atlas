# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'bishop-arcade-bridgeport':('?', 'Looked: Only picture is the arcade interior (glass roof, painted walls); no exterior walls shown.', '', ''),
 'carbon-ghost-town-wy':('?', 'Looked: Only picture is the cemetery; no town buildings shown.', '', ''),
 'dayton-historic-district':('?', 'Looked: Picture is a street view of a historic district with mixed buildings; no single answer for the place.', '', ''),
 'east-broad-top-rockhill':('?', 'Looked: Article pictures are of the train; no building walls shown.', '', ''),
 'first-parish-church-site-dover-point':('?', 'Looked: Picture is a roadside sign in woods; no building or ruin to see.', '', ''),
 'fort-rock-homestead-village':('?', 'Looked: Village of several relocated buildings; the one picture is a single frame house, which does not settle the village.', '', ''),
 'glore-psychiatric-museum-mo':('?', 'Looked: Article pictures are all museum exhibits (interior); no exterior walls.', '', ''),
 'greenport-station-railroad-museum':('?', 'Looked: Only picture is the platform canopy and tracks; no station building walls shown.', '', ''),
 'guild-park-and-gardens-scarborough':('?', "Looked: Article pictures are a 1956 inn photo and a wedding at the Greek Stage; the rescued facades' walls are not shown clearly.", '', ''),
 'hale-pai-lahainaluna':('no', 'Thick white plastered walls, shingle roof; no brick courses to be seen; https://commons.wikimedia.org/wiki/File:Maui-Lahaina-Halepai-corner.JPG', 'maybe', ''),
 'harriman-reservoir':('?', 'Looked: Article names no picture; none looked at.', '', ''),
 'isaac-haswell-house-colonie':('?', 'Looked: Article names no picture; none looked at.', '', ''),
 'jarrell-plantation':('no', 'Plank-sided mill complex, weathered wood, no brick visible; https://en.wikipedia.org/wiki/Jarrell_Plantation', 'none', ''),
 'johnstown-colonial-cemetery-drumm-house':('?', "Looked: Picture is the cemetery's stone gate; the Drumm House is not shown.", '', ''),
 'jordan-hall-boston':('no', 'Pale tan classical facade with stone trim; could be buff brick or stone, no red brick shows; https://commons.wikimedia.org/wiki/File:Huntington_Ave_Boston.jpg', 'maybe', ''),
 'old-warren-county-courthouse-vicksburg':('?', 'Looked: Only exterior picture is a 1940 black-and-white photo; the other is the interior.', '', ''),
 'paine-house-coventry':('some', 'Cedar-shingled walls over a plastered/block basement; red brick chimney; https://en.wikipedia.org/wiki/Paine_House_(Coventry,_Rhode_Island)', 'red', ''),
 'silver-islet-ontario':('?', "Looked: Article pictures are an aerial of the whole community, a 1911 view and a silver specimen; no single building's walls.", '', ''),
 'takoma-park-library-dc-carnegie':('yes', 'Red brick walls with white stone trim and a slate roof; https://en.wikipedia.org/wiki/Takoma_Park_Neighborhood_Library', 'red', ''),
 'washington-methodist-church-ms':('?', 'Looked: Black-and-white photo and the NRHP form both show brick walls (Flemish bond), but neither gives the colour.', '', ''),
 'weston-brewing-cellars-mo':('?', 'Looked: Only picture found is the St. George Hotel in Weston, a different building from the brewery.', '', ''),
}
