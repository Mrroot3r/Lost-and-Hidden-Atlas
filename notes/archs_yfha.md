# Architects run, December 3, 2026 (archs_yfha)

Scheduled architects job (job 11). `archs.py next 30` handed out 30 places; 29 were recorded and one was left alone (below). None of the write-ups named anybody, so every row comes from the place's own sources: Wikipedia, the National Register records and forms (`form.py`), the Canadian Register, HMdb, Clio and the sites of whoever runs each place.

- Got a name: 6.
  - An architect (4): texarkana-union-station (E. M. Tucker; A. B. Butterworth), waupun-carnegie-library-museum (H. A. Foeller), st-thomas-aquinas-zanesville (Patrick Charles Keely; William Grinsley), vieux-presbytere-batiscan (Albert-Roch Décary; built by Pierre Marcot).
  - A builder only (2): hadley-bow-bridge (Berlin Iron Bridge Company), coronado-heights-castle (Works Progress Administration).
- Recorded as looked, nobody named: 23.

Places where I hesitated:
- loch-sheldrake-synagogue: NOT recorded. The Park Service record's architect/builder field says "Okun, Mr.; Bullock, John"; the form is not digitized and Wikipedia does not say who they were or what each did. "Mr. Okun" is not a full name, and whether either designed or only built it is unknown. Left for someone who can read the nomination.
- vieux-presbytere-batiscan: the Canadian Register gives Albert-Roch Décary as architect/designer and Pierre Marcot as builder of a house built in 1816; it does not say whether Décary's part was the building or a later restoration. Recorded as the source gives it; worth a check.
- waupun-carnegie-library-museum: the Atlas already has this architect as "H. A. Foeller", "Henry A. Foeller" and "Henry Foeller" on different places. They are one man (the Green Bay architect); a line in `SAME` in `archrule.py` would join them. Not done here because this job's pull request holds only the archs file and this note.
- st-thomas-aquinas-zanesville: the Register record names Keely and Grinsley for the 1842 church; spelled with the map's commonest form, Patrick Charles Keely.
- texarkana-union-station: Wikipedia's infobox names both men; its text says Tucker designed it. Butterworth's part is not stated.
- schoolcraft-house-guilderland: the Altamont Enterprise article quotes "R.E. Zeh, mason, 1860" from the Cobblestone Schoolhouse, a different building; not used.

Not checked: nothing outside the pages named in each row.

Tips for the next session: the Canadian Register's Architect / Designer and Builder fields show with `page.py --all <address> | grep -o "Architect / Designer.\{0,140\}"`; three of four here were n/a, Batiscan's was filled.
