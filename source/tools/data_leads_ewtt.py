# December 23, 2026: a scheduled leads session (tools/leadq.py next 16). Three places from leads that stood up:
# the last great Studebaker factory building in South Bend, and two fishermen's houses kept as museums in
# Newfoundland. Facts come from pages opened in this session: Discover Indiana (the state's history site) and the
# Renaissance District's own page for Building 84; the Canadian Register of Historic Places and the Museum
# Association of Newfoundland and Labrador for the two houses. Red brick: '?' where no source or picture said.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_ewtt','label':'Leads finished: Studebaker Building 84, South Bend; two fishermen\'s houses in Newfoundland','added':'2026-12-23 01:54'}

DI84=L('Discover Indiana: Studebaker Assembly 84','https://discoverindianahistory.org/items/show/439')
RD=L('Renaissance District (the building\'s present owners)','https://renaissancedistrict.com')
CRC=L('Canadian Register of Historic Places: Jacob A. Crocker House','https://historicplaces.ca/en/rep-reg/place-lieu.aspx?id=2176')
MCR=L('Museums NL: Jacob A. Crocker House','https://museumsnl.ca/?p=9179')
CRP=L('Canadian Register of Historic Places: Porter House','https://historicplaces.ca/en/rep-reg/place-lieu.aspx?id=2042')
MPO=L('Museums NL: Fishermen\'s Museum and Porter House','https://museumsnl.ca/museum-directory/fishermens-museum-and-porter-house/')

PLACES=[
N('studebaker-building-84-south-bend','Studebaker Assembly Building 84','South Bend','in','industry','standing',41.66811,-86.25471,'site','view','walk','','1923',
  "The great assembly building of the Studebaker works, the wagon makers who turned to cars and were South Bend's biggest employer. It went up in 1923, to designs by the Detroit factory architect Albert Kahn: six storeys and about 800,000 square feet, framed in reinforced concrete, with enormous windows to light the shop floors. Studebaker closed its South Bend plant in 1963, and few other pieces of the old campus remain.",
  "The long six-storey block towering over the south side of downtown, with its walls of tall factory windows. It is being made over as the Renaissance District, with offices and businesses in parts of it and flats planned for the top floor. Interior not checked; the floors are let to tenants.",
  "The building where South Bend made Studebakers, still standing sixty years after the last car.",
  "635 South Lafayette Boulevard. Privately owned and being rebuilt for new tenants: look from Lafayette Boulevard and the streets round it. Parking was not checked; there are mapped lots on United Drive and West Sample Street, about 350 m south-west, whose owners were not checked.",
  [DI84,RD],brick='?',arch='Albert Kahn',archw='Discover Indiana: "designed by Detroit-based leading industrial architect, Albert Kahn"'),
N('jacob-crocker-house-trout-river','Jacob A. Crocker House','Trout River','nl','house','standing',49.48043,-58.12783,'site','open','walk','','about 1898',
  "A two-storey flat-roofed \"biscuit box\" house on the Trout River waterfront, built about 1898 by Jacob A. Crocker Sr., grandson of George Crocker of Dorsetshire, one of the first settlers in Trout River. It is a fisherman's home of the west coast at the turn of the century, a type few unaltered examples are left of, and was made a Registered Heritage Structure in 2003. The Town of Trout River runs a museum in it about the fishery.",
  "Narrow clapboard with corner boards, a flat roof, front windows and doors set off-centre, and its old chimney, close by the water (the Canadian Register's list of what makes it worth keeping). Inside is a museum of the fishery; the rooms were not checked.",
  "A fisherman's biscuit-box house on the water at Trout River, now the town's museum.",
  "245 to 247 Main Street. Run by the Town of Trout River as a museum; its telephone is 709 451-5376. No page read gives its season or hours, so ask before going. Parking was not checked.",
  [CRC,MCR],hours='?',brick='?'),
N('porter-house-hibbs-cove','Porter House and the Fishermen\'s Museum','Port de Grave (Hibb\'s Cove)','nl','house','standing',47.60065,-53.18387,'site','open','walk','','1904',
  "A two-storey timber-framed fisherman's house of 1904, set high on a steep hill above Hibb's Cove. Early on its gable roof was cut down into a gambrel, as many in Newfoundland were when better roofing came in. The artist George Noseworthy, who had a studio in it, started the Fishermen's Museum beside it in 1969 with people of the cove; the museum later bought and restored the house, and a one-room schoolhouse next door has been restored too. It became a Registered Heritage Structure in 1999.",
  "The house on its stone foundation, with its narrow clapboard and plain trim under the gambrel roof, kept furnished as a fisherman's home of its day, beside the museum's fishing gear, tools and boat models and the old schoolhouse (Canadian Register; Museums NL).",
  "A 1904 fisherman's house above Hibb's Cove, furnished as it was, with a fishery museum and a one-room school.",
  "Run by the Port de Grave Peninsula Heritage Society; telephone 709 786-3912. No page read gives its season or hours, so ask before going. The pin is the museum, as a map search places it; the house stands beside it. Parking was not checked.",
  [CRP,MPO],hours='?',brick='?'),
]

PIN_NOTES={
  'studebaker-building-84-south-bend':'An address lookup of 635 South Lafayette Boulevard, the address Discover Indiana gives. On the satellite picture it falls on the long factory block south of the railway; which roof is Building 84 itself was not told from above, so the pin marks the site.',
  'jacob-crocker-house-trout-river':'An address lookup of 245 Main Street, Trout River, the address Museums NL gives. On the satellite picture it falls on the waterfront road among the houses; the house itself was not picked out, so the pin marks the site.',
  'porter-house-hibbs-cove':'A map search for the Port de Grave Fishermen\'s Museum at Hibb\'s Cove; the Porter House stands beside the museum, so the pin marks the group of buildings. The satellite picture shows a cluster of small buildings on the hill there.',
}
