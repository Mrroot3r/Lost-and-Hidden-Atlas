# Architects run, December 1, 2026 (archs_mjzg)

Scheduled architects job (job 11). `archs.py next 30` handed out 30 places, all looked at. Where the Atlas's own write-up names the person or firm, that is the source and the row quotes it; for the others the place's own sources were read with page.py (Wikipedia, the Canadian Register of Historic Places, National Register forms, HMdb, the Juneau Historic Structures Database).

- Got a name: 21.
  - An architect (14): gould-memorial-church-roxbury, principia-college-maybeck, dome-building-chattanooga, washington-county-historic-courthouse, lusk-carnegie-library-wy (with a builder), south-san-francisco-carnegie-library-ca, st-pauls-episcopal-lees-summit-mo, colusa-carnegie-library-ca, maurice-bathhouse-hot-springs, ymca-building-shreveport, burt-house-leavenworth-ks, reformed-dutch-church-latham, baker-county-courthouse-or, municipal-auditorium-kansas-city-mo.
  - A builder only (7): beecher-bible-rifle-church, poke-o-moonshine-fire-tower, glenaladale-house, old-cobblestone-church-cortland, wood-islands-lighthouse, point-clark-lighthouse, wadeson-cabin-kathryn.
- Recorded as looked, nobody named: 9 (confederate-avenue-brick-arch-bridge-vicksburg, inverness-railway-station-miners-museum, brooks-aqueduct, limberlost-cabin-geneva, sierra-buttes-inn-sierra-city, bergmann-hotel-juneau, masonic-temple-spokane, alaskan-hotel-juneau, larson-mill-old-mill-state-park).

Places where I hesitated:
- dome-building-chattanooga: the Register form spells the firm "Delomos and Cordes"; recorded as the form spells it. If another source spells the New York firm differently, a line in `SAME` would join them (not done here).
- lusk-carnegie-library-wy: the design rests on one source, a 2019 thesis quoted by the write-up; the contractor Elmer H. Ranck is the builder. The build gives the name as "William Dubois" (the map's spelling rule).
- glenaladale-house: the Canadian Register says the house was "very likely" designed by Alexander Cowper Hutchinson (its Architect field states him plainly); because the text hedges, only the contractor James Hodgson is recorded.
- reformed-dutch-church-latham: Henry H. Runkle comes only from the Wikipedia infobox (National Register data); the article text names nobody.
- south-san-francisco-carnegie-library-ca: the 1990 state survey names William H. Weeks as architect; Wikipedia's list credits him with a 1916 addition. Recorded as the survey gives it.
- poke-o-moonshine-fire-tower: the prefabricated tower's maker, the Aermotor Windmill Company, is recorded as builder (Wikipedia's infobox calls it architect). The cabin "possibly" built by the CCC is left out.
- wood-islands-lighthouse: two builders: Archibald MacKay took the contract and made little progress, Donald MacMillan finished it. The register's designer, the Department of Transport, is a government department and is not recorded.
- wadeson-cabin-kathryn: the settlers who built the cabin with their own hands (Carl Jenson and Jon Bjerke) are recorded as builders, from the write-up only.
- sierra-buttes-inn, bergmann-hotel, brooks-aqueduct: "built by" names the owner (John G. Rose Sr., Marie E. Bergmann, the Canadian Pacific Railway), so they were recorded as looked.

A tool quirk for whoever keeps the tools: `archrule._GUESS` matches `\bmaybe` with no closing word boundary, so a `how` that contains "Maybeck" is refused as a guess. The Principia row was worded without the name to get round it.

Not checked: rows that quote the Atlas's write-up were not read again against the original sources.
