# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'candler-building-atlanta':('no', 'Photo shows the tower faced in white/cream stone-like cladding with carved ornament, no brick; https://en.wikipedia.org/wiki/Candler_Building_(Atlanta)', 'none', ''),
 'ebenezer-mill-knoxville':('no', 'Photo of the mill: weathered wood clapboard walls on a stone foundation, no brick; https://en.wikipedia.org/wiki/Ebenezer_Mill', 'none', ''),
 'hotel-quincy':('?', 'Looked: Article is the district; its pictures show other buildings (State Savings Loan & Trust, Gardner Museum), not the hotel', '', ''),
 'marshall-historic-district':('?', 'Looked: A whole village historic district; its one picture is a street view of many buildings, which does not settle brick for the place', '', ''),
 'old-colony-house-newport':('yes', 'Photo of the front elevation: walls of red brick with stone base and white trim; https://en.wikipedia.org/wiki/Old_Colony_House', 'red', ''),
 'pantages-playhouse-theatre-winnipeg':('no', 'Photo with PANTAGES lettering: walls of pale buff/tan brick with white terra-cotta trim, no red brick; https://en.wikipedia.org/wiki/Pantages_Playhouse_Theatre', 'buff', ''),
 'saragossa-natchez':('?', 'Looked: Only picture is an old black-and-white photograph: wood-sided house on stuccoed/brick piers and chimneys, red cannot be judged', '', ''),
 'spadina-museum-toronto':('no', 'Photo of the house: smooth cream-coloured walls with no courses visible, could be pale brick or render; no red brick shows; https://en.wikipedia.org/wiki/Spadina_House', 'maybe', ''),
 'strand-theater-deanwood-dc':('some', 'Photo with STRAND sign: upper walls pale grey-white brick, red brick in the lower bays and in the neighbouring building; https://en.wikipedia.org/wiki/Strand_Theater_(Washington,_D.C.)', 'mixed', ''),
 'weston-historical-museum-mo':('?', 'Looked: Only picture is the St. George Hotel, a different building in the district', '', ''),
}
