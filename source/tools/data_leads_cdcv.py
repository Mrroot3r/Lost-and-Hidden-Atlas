# December 9, 2026: places added while settling leads from the queue (tools/leadq.py), one scheduled session.
# Sources opened: the Canadian Register of Historic Places statement for the Royal Battery (historicplaces.ca, id 13393)
# and Parks Canada's pages for the Royal Battery and for the Fortress of Louisbourg's walking trails.
from data_b import N
from data_ma import W

def L(t, u): return [t, u]

BATCH = {'key': 'leads_cdcv', 'label': 'Leads settled, December 9', 'added': '2026-12-09 01:52'}

PLACES = [
N('royal-battery-louisbourg','Royal Battery (Grande Batterie), Louisbourg','Louisbourg','ns','fort','traces',45.90927,-59.9801,'site','public','walk','forts','1724–1760',
  "The largest of Louisbourg's harbour batteries, built by the French from 1724 on the north shore of the harbour, opposite its narrow mouth; it was nearly done by 1728 and took its final form by 1732. Two faces met at a wide angle, each with 15 openings for cannon, with barracks behind, a ditch, a covered way and a glacis, and a tower at each flank. The French abandoned it to the colonial and British force in 1745, which turned some of its guns on the town; it was French again from 1749, disabled before it was given up in 1758, and destroyed by the British in 1760. Townspeople later took its stone for building. It is a national historic site in its own right (1952), inside the Fortress of Louisbourg national historic site.",
  'A low grassy ridge: the outline of the ditch and glacis can still be made out, and mounds mark the two flanking towers. On the shore, two long straight platforms with railings follow the line of the battery\'s faces (seen on the aerial and in photographs; not checked on the ground). A short looped path of 678 m (0.42 mile) skirts the outline, with interpretive panels and a view across the harbour to the rebuilt fortress and the lighthouse.',
  '',
  'Part of the Fortress of Louisbourg National Historic Site, run by Parks Canada. The Royal Battery Trail is on Route 22 just past the entrance to the Parks Canada visitor centre; Parks Canada says there is no proper trailhead, that parking is available, and that the trail is open daily all year, used at your own risk. Nothing stands above ground; it is an archaeological site, so keep to the path.',
  [L('Canadian Register: Royal Battery National Historic Site','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=13393'),
   L('Parks Canada: Royal Battery','https://parks.canada.ca/lhn-nhs/ns/louisbourg/decouvrir-discover/royalbattery'),
   L('Parks Canada: Louisbourg walking trails','https://www.parks.canada.ca/lhn-nhs/ns/louisbourg/activ/sentiers-trails'),
   W('Fortress of Louisbourg')],
  brick='?', hours='Trail open daily, all year'),
]

PIN_NOTES = {
  'royal-battery-louisbourg': "The point the Canadian Register of Historic Places gives for the site (45.90927, -59.9801), on the north shore of Louisbourg Harbour. On the aerial it falls on the shore at the angle where two long straight faces meet, with a path along them and the road inland; not checked on the ground.",
}
