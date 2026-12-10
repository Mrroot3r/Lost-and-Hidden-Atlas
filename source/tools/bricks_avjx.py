# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'brandywine-battlefield-park':('?', 'Looked: Picture is a roadside historical marker; no building shown.', '', ''),
 'lucy-hobbs-taylor-house-lawrence-ks':('?', 'Looked: Picture is a portrait of Lucy Hobbs Taylor, not the house.', '', ''),
 'mariaville-hamlet':('?', 'Looked: Picture shows one white clapboard house in a hamlet; one house does not settle the hamlet.', '', ''),
 'mutual-ice-company-building-westport-kc':('some', 'Rubble limestone walls with a stuccoed section; only a red brick chimney shows; https://en.wikipedia.org/wiki/Mutual_Ice_Company_Building', 'red', ''),
 'philipsburg-historic-district':('?', 'Looked: Picture shows two red brick buildings (Stephens Hotel, Kaiser House) within a whole historic district; two buildings do not settle the district.', '', ''),
 'plymouth-pillars-park-seattle':('no', 'Four fluted stone columns standing in a park, no brick visible; https://en.wikipedia.org/wiki/Plymouth_Pillars_Park', 'none', ''),
 'port-oneida-rural-historic-district':('?', 'Looked: Only picture is farm equipment, not the buildings.', '', ''),
 'waterloo-village-nj':('?', 'Looked: Picture shows one clapboard building (Canal Museum) with red brick chimneys; the place is a whole village and canal plane, so one building does not settle it.', '', ''),
}
