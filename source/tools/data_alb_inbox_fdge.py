# December 7, 2026: one place from the owner's own phone. He marked a spot on State Street in Albany and sent it through the form
# (tools/inbox.py: "SIGNED by the owner's phone", ref form-b5b2f37c9a), then sent five photographs of it with "Add your photo"
# (tools/photo_inbox.py: each "SIGNED by the owner's phone"). One of them shows the address cut in the marble base, 465 STATE
# STREET, which is the Benjamin Walworth Arnold House on the National Register (82003342). That it stands, and what the photographs
# show (brick, ironwork, the pegs under the cornice), is taken from them; its history is from the Park Service's record
# (tools/form.py) and Wikipedia's article (tools/page.py). The New York State Catholic Conference's own contact page (web fetch
# tool) gives another address than this house, so Wikipedia's "currently the offices of" is not repeated as a fact. Not checked:
# who uses the house today, the carriage house on Washington Avenue (not seen, no pin), the Register nomination itself (the Park
# Service has only a placeholder), and build dates closer than the record's two years.
from data_b import N
def L(t,u): return [t,u]
BATCH={'key':'alb_inbox_fdge','label':'Albany: a house the owner photographed','added':'2026-12-07 19:26'}
NPS=L('National Register record: Arnold, Benjamin Walworth, House and Carriage House (82003342)','https://npgallery.nps.gov/AssetDetail/NRIS/82003342')
WIKI=L('Wikipedia: Benjamin Walworth Arnold House and Carriage House','https://en.wikipedia.org/wiki/Benjamin_Walworth_Arnold_House_and_Carriage_House')
NYSCC=L('New York State Catholic Conference: Contact Us (its address today)','https://www.nyscatholic.org/contact/')
PLACES=[
N('benjamin-walworth-arnold-house-albany','Benjamin Walworth Arnold House','Albany','alb','landmark','standing',42.65859,-73.76836,'exact','view','drive','','1902-1904',
  'A three-storey red-brick town house at 465 State Street, at the corner of Sprague Place across from Washington Park, designed by Stanford White for Benjamin Walworth Arnold. Arnold had taken over his father\'s Albany lumber business in 1891 and, as that trade moved west, turned to banking and to giving money away. The National Register record names Stanford White as the architect, calls the style Colonial Revival and gives the years 1902 and 1904; Wikipedia says Arnold commissioned White in 1904, that an old chapel was pulled down to make room, and that a carriage house went up with it a block away on Washington Avenue. White did not stay in Albany to see it built, Wikipedia adds, and was murdered two years later, which left Arnold\'s two buildings as his only work in the city; the house was so unlike its neighbours that the local papers wrote about it at length. Arnold died in 1932 and his widow lived here until her death in 1945. In 1956 the Roman Catholic Diocese of Albany bought the house and made offices of its second floor. Wikipedia says the New York State Catholic Conference has its offices here, but the Conference\'s own contact page now gives an address elsewhere in Albany, so who uses the house today was not checked. It is part of the Washington Park Historic District and has been on the National Register in its own right since July 26, 1982. A reader sent it in, with photographs, on December 7, 2026.',
  'From the sidewalk: red brick laid in Flemish bond with darker headers, on a white marble base, with marble trim round the windows. The front swells in shallow bows under a white cornice and a balustrade. Marble steps climb to a porch of paired fluted Ionic columns with an iron balcony over it, and the tall first-floor windows have iron balcony railings, each with a ring-and-star panel in the middle. Look up under the cornice: below the egg-and-dart band are small blocks, each with a row of six pegs. The address, 465 STATE STREET, is cut into the marble base at the corner. Interior not checked.',
  'A red-brick town house by Stanford White, facing Washington Park.',
  'A private building: see it from the public sidewalk on State Street and Sprague Place, or from Washington Park across the street, and stay outside the iron fence. Park on State Street or the park roads where the signs allow; the parking lot north of the house belongs to it.',
  [NPS,WIKI,NYSCC],brick='yes',bcol='red',tip='2026-12-07',
  arch='Stanford White',archw='The National Register record: "Architects: White, Stanford". Wikipedia says Arnold commissioned Stanford White in 1904.',
  lego='pegs',trig='no',legow='Wikipedia, of the roofline: "a classically inspired cornice with modillion blocks and guttae". A close photograph taken from the street in December 2026 shows small blocks under the cornice, each with one row of six pegs, on a plain band with no grooved blocks.'),
]
PIN_NOTES={
 'benjamin-walworth-arnold-house-albany':'OpenStreetMap\'s building between 461 and 471 State Street (42.65859, -73.76836), at the corner of Sprague Place; the sender\'s point is about 20 m from it. On the aerial the pin is on the large flat-roofed house at the corner, across State Street from the park, with its parking lot on the north side.',
}
