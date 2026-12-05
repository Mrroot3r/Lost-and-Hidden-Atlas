# Architects run, December 5, 2026 (archs_zbqf)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of them had a name in the Atlas's own write-up, so every row comes from the place's own sources read with page.py, and from the Park Service's record through form.py where the place is a National Register listing.

- Got a name: 17.
  - An architect (13): fifth-street-school-las-vegas-nv (Orville L. Clark), mount-saviour-monastery (J. Sanford Shanley; Ronald E. Cassetti), beebe-windmill-bridgehampton (Pardon T. Tabor), west-charlton-scotch-church (Charles C. Nichols; Hall Bros.), sacred-heart-cathedral-newark-nj (Jeremiah O'Rourke; Isaac E. Ditmars), st-peter-cathedral-marquette (Henry G. Koch), fundy-park-headquarters-alma (H.S. Brenan), tacony-library-carnegie (Lindley Johnson), san-francisco-sunset-carnegie-library-ca (G. Albert Lansburgh), beth-shalom-synagogue-kc (Greenbaum, Hardy & Schumacher), englewood-theater-independence-mo (Luther Orville Willis), old-fort-niagara (Gaspard-Joseph Chaussegros de Léry), st-patricks-church-elmira (Pierce & Bickford; built by Huron O. Smith).
  - A builder only (4): cherry-rock-park-bridge (C. A. Grinde Company; John Ringdahl), delaware-river-parker-truss-bridge-perry-ks (Midland Bridge Company), paw-paw-tunnel (Lee Montgomery), fort-worth-union-depot-ashton (Quisle and Andrews).
- Recorded as looked, nobody named: 11 (gakona-roadhouse, john-ross-house-rossville, knoxville-iron-company-nail-factory-the-foundry, holy-ascension-cathedral-unalaska, lyric-theatre-birmingham, southern-pacific-depot-fresno, edgerton-grange-hall-ks, bellevue-underground-mine, st-peters-canal, old-st-james-church-winnipeg, macphail-homestead).
- Later, a page would not open: 2.
  - damm-garrison-dover: woodmanmuseum.org answered 403.
  - st-georges-masonic-temple-schenectady: the state's Register PDF at parks.ny.gov answered 404, and form.py found no Park Service record by name.

Places where I hesitated:
- holy-ascension-cathedral-unalaska: the Register record names Mooser & Piser and the Alaska Commercial Co., but the form puts them against the Bishop's House (1882), not the 1894-96 church. Recorded as looked, nobody named for the church.
- lyric-theatre-birmingham: the Encyclopedia of Alabama's "designed by Chicago architects Graven and Mayger" sentence is about a 1927 theatre, not the 1914 Lyric. Left out.
- st-patricks-church-elmira: the only Register listing (92001561) covers the 1880s parochial residence, convent and school, not the church. Pierce & Bickford are recorded as architects and Huron O. Smith as builder, because Wikipedia's Chemung County list calls them local architects and a local builder elsewhere. The record itself does not say who did what. The row says so.
- beebe-windmill-bridgehampton and west-charlton-scotch-church: the Register's single "architect/builder" field gives Pardon T. Tabor, and Charles C. Nichols with Hall Bros. Hall Bros. may well be the builders, but nothing read says so, so both stay as named.
- old-fort-niagara: Chaussegros de Léry is the French engineer of the 1726 Machicolated House only. The row says so.
- paw-paw-tunnel: Lee Montgomery held the 1836 contract and bored the tunnel through but did not finish it. The canal's engineer Charles B. Fisk argued for a tunnel and is not recorded as designer.
- southern-pacific-depot-fresno: the record names only "Southern Pacific", the owner, so it was recorded as looked.
- beth-shalom-synagogue-kc: the record names the firm and Samuel Greenbaum. Only the firm is recorded.
- englewood-theater-independence-mo: the name comes from Cinema Treasures, a site its users write, and from Northeast News ("Luther Orville"). Worth checking against the 2025 Register nomination when it is online.

Not checked: Wikipedia infoboxes were checked against the Park Service record where a number was found. The Englewood nomination and Sunset's own Register record were not read.

Tips for the next session: on Canada's Historic Places pages the Architect / Designer value is not in page.py's sentences. Grep the kept copy in research/pages/ (strip tags first): Fundy's said "H.S. Brenan" while Macphail and St. Peter's Canal said "n/a".
