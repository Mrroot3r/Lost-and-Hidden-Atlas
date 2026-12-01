# Architects run, December 1, 2026 (archs_pxve)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of the 30 write-ups named anybody, so every row comes from the place's own sources, read with page.py and form.py (Wikipedia, National Register records and nominations, the Wisconsin Historical Society, Clio, the Maine Historic Preservation Commission, the Canadian Register).

- Got a name: 9.
  - An architect (5): whitehall-fire-station (S.O. Burdick; built by J. Fred Acker, contractor), medford-carnegie-library (Hans T. Liebert; built by H. A. Giles), milwaukee-city-hall (Henry C. Koch), binghamton-carnegie-library (Sanford and H.A. Lacey), willmering-tourist-cabins-silver-hill (Harry Willmering; built by Harry Willmering and Homer Smith).
  - A builder only (4): sterling-forest-fire-tower (Aermotor Corporation), lyons-dry-dock-dredge (Bucyrus Co.), old-grist-mill-lebanon (Joseph Hardison), hubbard-house-champion (Asa Eggleston).
- Recorded as looked, nobody named: 21 (antelope-stage-station-broadview, knight-house-hyde-park-kc, egglinton-hall-milford, frisco-charcoal-kilns, rock-church-auburn-wy, champion-mill, william-sidney-mount-house-stony-brook, howard-schoolhouse-independence-mo, bartlett-house-ghent, black-river-canal-warehouse-boonville, old-state-bank-decatur, brookville-carnegie-library, boultenhouse-heritage-centre, fort-quappelle-hbc, nuttallburg, wolfe-ranch-arches, tivoli-building-cheyenne, ringlingville-baraboo, east-line-meeting-house, plaza-hotel-las-vegas-nm, st-marys-springfield-center).

Places where I hesitated:
- milwaukee-city-hall: the Wisconsin record says the plans of "H. C. Koch & Co." were chosen and, in the same entry, "Architect Henry C. Koch"; Wikipedia says Henry C. Koch. Recorded as the person, which is how Wikipedia (and so Wikidata) spells him; the firm rule could argue for "H. C. Koch & Co.".
- binghamton-carnegie-library: Clio says "Sanford and H.A. Lacey" designed it, with Isaac G. Perry as design consultant. Recorded in Clio's words; it is not clear whether "Sanford" is a first name (Sanford Lacey) or a separate person. Perry is left out because he was a consultant. Trinity Memorial Church in Binghamton carries "Lacey & Bartoo"; a person tidying spellings may want to look.
- willmering-tourist-cabins-silver-hill: Harry Willmering owned the cabins, but the nomination calls him their designer and builder and lists him as Architect/Builder, so he is kept.
- Owners left out (recorded as looked): champion-mill (Thomas Scott built and rebuilt the mill for himself; the townsite company is the developer), william-sidney-mount-house-stony-brook (Eleazer Hawkins built it as his own tavern; Wikipedia's side box calls him architect), howard-schoolhouse-independence-mo (built by William Bullitt Howard, whose school it was), frisco-charcoal-kilns (the Frisco Smelting Company, which used them, sits in the nomination's Builder/Architect blank).
- lyons-dry-dock-dredge and old-grist-mill-lebanon: the builder named is for the dredge and the mill only; nobody is named for the dry dock or the bridge.
- sterling-forest-fire-tower: Aermotor made the prefabricated tower (Wikipedia's side box calls it architect); recorded as builder.

Not checked: east-line-meeting-house's Saratoga County History Center post answered 404; the Hiram Hubbard and Bartlett House Register forms are not online (record only), and Wolfe Ranch's nomination scan gave no readable text.

Tips for the next session: the Park Service's AssetDetail page has no architect field; `form.py <number>` prints an "Architects:" line from the record and keeps the form's text in research/forms/, where `tr '\n' ' '` before grep finds the "Architect/Builder" blank across line breaks. A Wikipedia page's cached copy in research/pages/ holds the infobox's "ref_num", "architect" and "builder" values for form.py.
