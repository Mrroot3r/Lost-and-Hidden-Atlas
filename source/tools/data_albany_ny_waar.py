# December 29, 2026: Albany, New York. Two places from photographs the owner sent on December 7, 2026 from pins of his own, that had
# waited because the Atlas had no entry for them. The Madison Avenue house is named from the Washington Park Historic District's
# National Register form, read this day; the tiles rest on the photograph alone and are marked a lead.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'albany_ny_waar','label':'New York: Albany','added':'2026-12-29 03:36'}
PLACES=[
N('714-madison-avenue-albany','714 Madison Avenue (towered brick house)','Albany','alb',
  'house','standing',42.65790,-73.77783,'exact',
  'view','walk','','about 1890',
  'A detached Queen Anne house of brick at the corner of Madison Avenue and South Lake Avenue, across from the edge of Washington Park. The National Register form for the Washington Park Historic District dates it to about 1890.',
  'Three stories of red brick with a turret on the angled corner, a second tower beside it, and steps up to an arched doorway. The Register form describes the cupola with an S-curved roof and finial, a two-story oriel and a hipped slate roof. Interior not checked.',
  'A tall brick house with towers on the corner by the park.',
  'A building to look at from the public sidewalk. Park on the street where the signs allow.',
  [L('National Register of Historic Places: Washington Park Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/72000818')],
  stars=3,brick='yes',bcol='red',tip='2026-12-07'),
N('red-tiles-under-asphalt-washington-park-albany','Red tiles under the asphalt, Washington Park','Albany','alb',
  'curio','traces',42.658412,-73.775267,'exact',
  'public','walk','','',
  'Small square red tiles show through a break in the asphalt in Washington Park. A reader photographed them on December 7, 2026. No source about them has been read, so when they were laid and what they were part of is not known.',
  'A few bright red squares set edge to edge where a piece of the paving has broken away. They may be covered again by repairs. Leave them as they lie.',
  'Old-looking red tile work peeking out from under the pavement.',
  'A public city park. Walk in, and park on the street where the signs allow. Park hours were not checked.',
  [W('Washington Park Historic District (Albany, New York)')],
  stars=1,brick='no',conf='lead',tip='2026-12-07'),
]
PIN_NOTES={
 '714-madison-avenue-albany':'The address point for 714 Madison Avenue beside the point the photograph was sent from, checked on the aerial.',
 'red-tiles-under-asphalt-washington-park-albany':"The reader's own position when the photograph was sent: 42.658412, -73.775267. The tiles cannot be seen from the air.",
}
