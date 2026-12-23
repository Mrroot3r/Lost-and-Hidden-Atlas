# December 23, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session.
# Sources opened: the National Register record for the Byrdcliffe Historic District (79001643; its form is not
# digitized); Wikipedia, Byrdcliffe Colony; Ulster County Tourism's page for the Woodstock Byrdcliffe Guild;
# Hudson Valley One on the guild's house tours. The guild's own site (woodstockguild.org) could not be opened.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_rraa','label':'Leads settled: Byrdcliffe arts colony, Woodstock','added':'2026-12-23 00:56'}

PLACES=[
N('byrdcliffe-colony-woodstock','Byrdcliffe Arts Colony (Byrdcliffe Historic District)','Woodstock','cat','town','standing',42.05473,-74.14544,'area','open','walk','','1902–',
  'An Arts and Crafts colony on the south slope of Mount Guardian above Woodstock, founded in 1902 by Ralph Radcliffe Whitehead and his wife Jane Byrd McCall Whitehead (the name joins their middle names), with the painter Bolton Brown, who chose the site, and the writer Hervey White. It was meant as a utopian community where painting, music, weaving, pottery, metalwork and furniture-making would all be practised together, with studios, cottages with sleeping porches, a library and the Whiteheads\' own house, White Pines. It never paid its way, but it ran under Whitehead until his death in 1929; his widow and son kept the heart of it after selling much of the land, and in 1975 the son left it to the Woodstock Guild of Craftsmen, now the Woodstock Byrdcliffe Guild, which still runs it. It was listed on the National Register in 1979 and is called the oldest operating arts and crafts colony in America.',
  look='About 300 acres of woods with some 35 of the original buildings, all in the Arts and Crafts manner (the Register record calls the style Stick/Eastlake), strung along Upper Byrdcliffe Road. White Pines, the Whiteheads\' house of 1902 with a skylit weaving room looking over the valley, is at 454 Upper Byrdcliffe Road and is shown on the guild\'s tours; the Byrdcliffe Theater and the Barn are used for performances. A path climbs from the colony toward the top of the mountain. Many cottages are let to working artists and summer residents: look from the road and the paths. Interiors other than White Pines not checked.',
  hook='A 1902 utopia in the woods above Woodstock, still full of artists.',
  accn='Owned and run by the Woodstock Byrdcliffe Guild, a nonprofit (Wikipedia). Ulster County Tourism\'s page for the guild says free self-guided walking tours of the colony, White Pines among them, are offered seasonally; the guild\'s own site could not be opened when this was written, so the season, hours and rules are not checked there. A local paper gave White Pines\' gallery hours as weekend afternoons, at a date not given: check before going. The cottages are lived in, so keep to the road and the marked paths. Parking not checked: a spot OpenStreetMap marks as a lot half a mile east down the road sits beside houses on the aerial, so it is not given here.',
  links=[W('Byrdcliffe Colony'),L('National Register record (79001643)','https://npgallery.nps.gov/AssetDetail/NRIS/79001643'),L('Ulster County Tourism: Woodstock Byrdcliffe Guild','https://visitulstercountyny.com/?p=3351'),L('Hudson Valley One: the guild\'s house tour and White Pines','https://hudsonvalleyone.com/?p=11984'),L('Woodstock Byrdcliffe Guild','https://www.woodstockguild.org/')],
  brick='?',hours='?',arch='Ralph Radcliffe Whitehead',archw='National Register record 79001643 names "Whitehead, Ralph Radcliffe et al." as architect; Wikipedia\'s infobox gives the same'),
]

PIN_NOTES={
 'byrdcliffe-colony-woodstock':'Address point for White Pines, 454 Upper Byrdcliffe Road (ArcGIS geocoder), as the heart of the colony; the Register list point is about 600 m east. The colony is spread through woods along the road, so the pin marks the area. On the aerial it falls on a large house in the woods above the road.',
}
