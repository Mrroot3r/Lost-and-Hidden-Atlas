# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'bleecker-reservoir':('?', 'Looked: First picture is the grassed stadium field with a modern tower beyond; no historic wall or brick shown', '', ''),
 'carter-woodson-home-dc':('no', 'Photo captioned Carter G. Woodson House (left), sign reads Carter G. Woodson Home: the house front (no. 1540) is smooth cream-painted with no brick courses visible, so it may be covered brick but no red brick shows (red brick next door is another house); https://en.wikipedia.org/wiki/Carter_G._Woodson_Home_National_Historic_Site', 'maybe', ''),
 'edmonds-carnegie-library':('yes', 'Photo captioned as the Edmonds Historical Museum building: walls are red brick with cream stone quoins and arch surrounds on a grey base; MUSEUM over the door; https://en.wikipedia.org/wiki/Andrew_Carnegie_Library_(Edmonds,_Washington)', 'red', ''),
 'ellendale-opera-house-block':('yes', 'Early colour postcard captioned Opera Block, Ellendale: three-storey building with red brick walls and pale stone banding; https://en.wikipedia.org/wiki/Ellendale_Opera_House_Block', 'red', ''),
 'fort-san-sanatorium':('?', 'Looked: Only picture is a distant 1920s black-and-white postcard of the whole sanatorium grounds in the valley; wall material cannot be seen', '', ''),
 'galveston-causeway-1912':('no', 'Photo captioned the old 1912 Galveston Causeway: long row of pale arches and a steel lift-span tower; no brick visible; https://en.wikipedia.org/wiki/Galveston_Causeway', 'none', ''),
 'hunterdon-county-courthouse':('no', 'Photo of the portico front, plate reads Hunterdon Court House: walls are smooth white-painted or rendered with no courses visible and a white wood pediment, so no red brick shows; https://en.wikipedia.org/wiki/Hunterdon_County_Courthouse', 'maybe', ''),
 'larkin-administration-building':('?', 'Looked: First picture is a 1906 black-and-white photo of the demolished building; colour cannot be told and only the site remains', '', ''),
 'larkin-covered-bridge':('no', 'Black-and-white photo of the bridge: board-sided wooden covered bridge on rough stone abutments; no brick anywhere in view; https://en.wikipedia.org/wiki/Larkin_Covered_Bridge_(Chester_Springs,_Pennsylvania)', 'none', ''),
 'million-dollar-courthouse-nv':('?', 'Looked: Article is the town of Pioche; its first picture is a distant view of the whole town, not the courthouse', '', ''),
 'prescott-church-swift-river-museum':('?', "Looked: Article's first picture is captioned Old Prescott Town Hall, a different building from the Methodist church", '', ''),
 'redstone-coke-ovens':('some', 'Photo captioned remaining ovens at Redstone: row of beehive ovens whose arched fronts and fallen sections show orange-red brick courses, the domes themselves earth- and soot-covered; https://en.wikipedia.org/wiki/Redstone_Coke_Oven_Historic_District', 'red', ''),
 'rocky-point-park':('?', "Looked: First picture is a colour postcard of the Ferris wheel with a pale wooden hotel behind; no brick walls shown and the park's own buildings are not pictured", '', ''),
 'rose-blumkin-performing-arts-center':('no', '2021 photo, sign reads The Rose Blumkin Performing Arts Center: walls are tan-buff brick laid in a diamond (diaper) pattern with cream terracotta trim; no red; https://en.wikipedia.org/wiki/Rose_Blumkin_Performing_Arts_Center', 'buff', ''),
 'santa-fe-depot-ponca-city':('no', '1985 photo of the depot with Ponca City sign: low walls smooth and white-painted with no courses visible; no red brick shows; https://en.wikipedia.org/wiki/Ponca_City_station', 'maybe', ''),
 'st-john-berchmans-cathedral-shreveport':('yes', 'Photo of the front: Gothic church with red brick walls and pale stone tracery and trim; base sign reads The Cathedral of St. John Berchmans; https://en.wikipedia.org/wiki/Cathedral_of_St._John_Berchmans_(Shreveport,_Louisiana)', 'red', ''),
 'tannehill-ironworks-al':('?', "Looked: First picture is captioned John Wesley Hall Grist Mill, a different structure from the ironworks' furnace ruins", '', ''),
 'tannersville-main-street':('?', 'Looked: A whole painted village street, many buildings; no single building to judge', '', ''),
 'the-magnolias-new-iberia':('?', 'Looked: Night photo under coloured light, mostly hidden by trees; the house looks board-sided but the cast makes wall material uncertain', '', ''),
 'weir-row-clinton-avenue-albany':('?', "Looked: Article is the whole Clinton Avenue district; its first picture is of nos. 52-60 and cannot be tied to Weir's stone-fronted row", '', ''),
 'western-branch-library-louisville':('some', 'Photo of the front, frieze reads Louisville Free Public Library: pale stone walls with red brick piers between the windows and a low red brick wall at the street; https://en.wikipedia.org/wiki/Louisville_Free_Public_Library,_Western_Branch', 'mixed', ''),
}
