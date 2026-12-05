# December 5, 2026: a first try at writing up a row of row houses as one place, at the owner's word (he asked for the
# rows near his desk-scouted spots in West Hill, Albany, which have "some of the coolest architecture" and little online).
# The source is the National Register nomination for the Clinton Avenue Historic District (1988), as Living Places prints
# it, read through the web fetch tool. Not checked: anything on the ground, the colour of the brick, which houses still
# stand as built, and the terra cotta lettering's exact form.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'alb_rows_mpvt','label':'Albany: McPherson Terrace, a row written up as one place','added':'2026-12-05 21:53'}
CLLP=L('Living Places: Clinton Avenue Historic District (from the National Register nomination)','https://www.livingplaces.com/ny/albany_county/albany_city/clinton_avenue_historic_district.html')
PLACES=[
N('mcpherson-terrace-albany','McPherson Terrace: a row of seventeen houses, 1888 and 1891','Albany','alb','landmark','standing',42.66423,-73.76672,'site','view','walk','','1888-1891',
  'A row of seventeen brick houses along the north side of Clinton Avenue, from Hope Baptist Church east to Judson Street, built in two goes and named for the owner of a farm that had been on the site. The first nine, 7 to 15 McPherson Terrace, went up in 1888 in plain common brick, laid out evenly either side of a centre house; their fronts alternate between flat parapets and second-floor oriel windows under gabled parapets. In 1891 the row was carried east with six more houses of pressed brick, designed by the Albany architects Ogden and Wright, again with oriels, and with dormers that switch between plain gables and Jacobean-style gables. A few more houses at the west end fit in but belong to neither group. The row is part of the Clinton Avenue Historic District on the National Register; the nomination of 1988 describes it.',
  'Walk the north sidewalk of Clinton Avenue from the Baptist church at the west end to Judson Street. Look for the centre house of the 1888 group: "McPherson Terrace" is carved in terra cotta in its gabled parapet. Then watch the change from plain common brick to pressed brick, and from flat tops to oriels and Jacobean-style gables, where the 1891 houses begin.',
  'Seventeen houses built as one street front, with the row\'s own name in terra cotta on the middle roof.',
  'Private houses. See them from the public sidewalk of Clinton Avenue only; do not go onto steps or porches. Park on the street where the signs allow.',
  [CLLP,W('Clinton Avenue Historic District (Albany, New York)')],brick='?',arch='Ogden and Wright',archw='The Clinton Avenue Historic District nomination names Ogden and Wright as the designers of the 1891 houses; it names no architect for the 1888 group.'),
]
PIN_NOTES={
 'mcpherson-terrace-albany':'Set on the middle of the row on the leaf-off aerial, on the north side of Clinton Avenue between the Baptist church at its west end and Judson Street; the row runs about 120 m along the avenue.',
}
