# Architects run, December 1, 2026 (archs_zbxt)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. Only one write-up spoke of a builder (Marble Springs), so every place was settled from its own sources, read with page.py (Wikipedia, the Canadian Register, the Kansas Historical Society, the Denver Public Library's history, the Diocese of Fall River) and form.py for the National Register listings.

- Got a name: 9.
  - An architect (7): denver-decker-carnegie-library-co (Marean and Norton), lafayette-county-courthouse-lexington-mo (William Daugherty), springer-opera-house (Daniel Matthew Foley), grace-church-utica (Richard Upjohn), st-marys-cathedral-fall-river (Patrick Keely, given the map's spelling Patrick Charles Keely), fort-baldwin (United States Army Corps of Engineers, also builder), quincy-quarries (Gridley Bryant).
  - A builder only (2): ss-sicamous-penticton (Western Dry Dock and Shipbuilding Company), ss-moyie-kaslo (Bertram Engine Works).
- Recorded as looked, nobody named: 21.

Places where I hesitated:
- lafayette-county-courthouse-lexington-mo: the nomination and the Park Service record spell him Daugherty; Wikipedia's text spells him Dougherty. Recorded as Daugherty, with the other spelling in the row.
- grace-church-utica: the Park Service record says only "multiple"; Wikipedia's side box says "multiple; Richard Upjohn". Only Upjohn is recorded; his part may have been the first design only.
- quincy-quarries: Gridley Bryant designed and built the Granite Railway, which is half of this place; nobody is named for the quarries. He is not the architect Gridley James Fox Bryant (his son), already on the map once; keep the two apart.
- ss-moyie-kaslo: the Canadian Register says Bertram Engine Works; the Kootenay Lake Historical Society says the hull was by Bertram Iron Works, Toronto. Recorded with the Register's name, the other in the row.
- fort-independence-castle-island: Wikipedia says the present fort was begun under the supervision of Sylvanus Thayer; supervising is not designing, so recorded as looked.
- marble-springs-sevier-home-knox-county-tn: Wikipedia names George Kirby only as the cabin's "likely builder"; hedged, so recorded as looked.
- wright-tavern-concord, hubbell-house-bloods-forge-ballston, abbotts-hall-de-soto-ks, bailey-theatre-camrose: only the owner who had it built is named, so recorded as looked.
- springer-opera-house: Foley is the 1871 architect; the later redesign by J. B. McElfatrick is not recorded.

Not checked: History Nebraska (Norris House), the DCR page for Castle Island and the Cattaraugus NYGenWeb page for the Blount Library refused the fetch (403).

Tips for the next session: on the Canadian Register the values follow the words "Architect / Designer." and "Builder." on the page; `page.py --all <address> | grep -o "Architect / Designer[^#]\{0,200\}"` prints them. The Kansas Historical Society's county list holds many listings on one page: read the block under the place's own name, not the "Architect:" lines of its neighbours.
