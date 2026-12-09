# Architects run, December 9, 2026 (archs_neag)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of their write-ups named anybody, so every row comes from the place's own sources, read with page.py (Wikipedia, the Park Service's records and nominations, the Canadian federal heritage directory, HMdb, LighthouseFriends, Gribblenation, museum and park pages).

- Got a name: 5.
  - An architect (2): narrows-lock-blockhouse (John By; British Ordnance Department), merrill-fountain-palmer-park (Carrère and Hastings).
  - A builder only (3): greene-county-courthouse-ga (Atharates Atkinson; David Demarest), pooles-island-light (John Donahoo; Simon Frieze), tusten-stone-arch-bridge (William H. Hankins).
- Recorded as looked, nobody named: 19 (indian-mission-school-millsboro, wheel-of-fortune-leipsic, first-national-bank-breckenridge, bailey-house-brownville, black-mountain-fire-tower-dresden, camp-floyd-state-park-ut, dunkirk-free-library, gamble-plantation-mansion, grand-encampment-museum, hopewell-furnace-elverson, jefferson-college-ms, jerusalem-lutheran-church-ebenezer, ogdensburg-harbor-light, parkland-library-louisville, plains-high-school-depot, prison-brickyard-deer-lodge, stone-house-talcottville, wade-house-greenbush, whiteface-memorial-highway-castle).
- Later, a page would not open: 6.
  - cable-building-bay-roberts: historicplaces.ca (id 11970) reset the connection.
  - panna-maria-church: Handbook of Texas answered 403.
  - schoellkopf-power-station, tonopah-mining-park-nv, trinity-episcopal-potsdam: Wikipedia answered 429 (rate limit) for each.
  - st-roch-chapel-cemetery-new-orleans: New Orleans Historical reset the connection and the Clarion Herald page answered 403.

Places where I hesitated:
- narrows-lock-blockhouse: the federal directory marks both Colonel John By and the British Ordnance Department as architect, so both are recorded. Another Rideau entry (merrickville-blockhouse) has John By as builder, from Wikipedia's wording; a person may want the two to match.
- greene-county-courthouse-ga: Wikipedia gives "Built by" Atkinson and Demarest and calls Demarest "a master carpenter and practical architect"; HMdb lists both under "Architects/builders". I recorded them as builders, not architects.
- tusten-stone-arch-bridge: the Register record (via Wikipedia) puts "Hankins, William H. and co" in its architect field, but Gribblenation says he was the stone mason who built it, so he is recorded as builder.
- pooles-island-light: Simon Frieze comes from Wikipedia alone (joint contract with Donahoo); LighthouseFriends names Donahoo only.
- st-roch-chapel-cemetery-new-orleans: SAH Archipedia names Father Peter Thevis, who bought the land to build the chapel. He was the patron, not a designer, so he is not recorded.
- prison-brickyard-deer-lodge, gamble-plantation-mansion, jerusalem-lutheran-church-ebenezer, stone-house-talcottville: the sources say who did the work (convict labor under Warden Conley; enslaved laborers and artisans; the Salzburger congregation; the Talcott family, the owners) but name no architect or builder, so all four are recorded as looked.

Tips: Wikipedia rate-limited page.py (429) after about two dozen requests running in parallel. Next time, fetch fewer pages at once.
