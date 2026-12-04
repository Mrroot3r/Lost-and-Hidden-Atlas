# Architects run, December 4, 2026 (archs_bvaw)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. Every row comes from the place's own sources, read with page.py and form.py (Wikipedia, SAH Archipedia, Lighthousefriends.com, the Park Service's records and nominations, the Canadian Register, HMdb, local historical society and park pages).

- Got a name: 7.
  - An architect (6): christ-church-church-hill (J. Edward Smith, built by Nathaniel L. Carpenter), christ-episcopal-church-tarrytown (James Bird, built by Seth Bird), menands-manor (William M. Woollett; Richard Wickam), sacred-heart-church-tombstone (Terry Atkinson), bishops-residence-gravelbourg (J.-E. Fortin), first-national-bank-port-jefferson (Loper Bros.).
  - A builder only (1): liston-range-rear-light (Kellogg Bridge Company).
- Recorded as looked, nobody named: 21 (black-river-canal-lock-95-port-leyden, missouri-city-savings-bank-mo, st-pauls-lutheran-church-liberty, clark-dearstyne-miller-inn, lexington-historical-museum-mo, white-elephant-saloon-albany, krumm-building-lenexa-ks, the-bells-brenton-point, eagle-mill-craneville, moulin-legare, fort-mcclary, fort-george-ruins-lake-george, hallockville-museum-farm-northville, windswept-carriage-house-black-point, thompsons-opera-house-nv, alasa-farms-sodus-shakers, commercial-hotel-wapella, grosse-ile-irish-memorial, haili-church-hilo, dunlawton-sugar-mill-ruins, gesu-church-miami).
- Later: 2.
  - historic-speedwell: the Morris County Park Commission page answered HTTP 403 (no reachable archived copy); Wikipedia names only Stephen Vail, the owner.
  - madison-carnegie-library-oh: both Madison Historical Society pages (?p=46, ?p=696) answered HTTP 403; the Wikipedia list of Ohio Carnegie libraries names no architect for Madison.

Places where I hesitated:
- christ-episcopal-church-tarrytown: James and Seth Bird were hired in 1868 to rebuild and improve the 1837 church; the 1837 designer is not named. Recorded because Wikipedia's side box gives them as the architects; the row says it was the 1868 work.
- christ-church-church-hill: Wikipedia spells the architect J. Edward Smith, SAH Archipedia J. Edwards Smith; Wikipedia's spelling kept.
- bishops-residence-gravelbourg: the Canadian Register gives "Fortin, Joseph Ernest"; recorded as J.-E. Fortin, the spelling already on the Gravelbourg co-cathedral, as the same Gravelbourg architect. A maintainer may want a `SAME` line in archrule.py if the full name is preferred.
- menands-manor: the names come only from Wikipedia's side box (from the Register); the 1877 additions are likely their work, the pre-1840 house is not attributed.
- first-national-bank-port-jefferson: only the Park Service record names "Loper Bros." in its architect field; they may have been builders, but nothing read says so, so it is recorded as the architect, as the record has it.
- liston-range-rear-light: Wikipedia's side box gives the "Lighthouse Establishment" (a government body) as architect; not recorded as a name. The builder comes from Lighthousefriends.com.
- thompsons-opera-house-nv: the nomination's Builder/Architect field says Aleck Brown, but its text says he owned and erected Brown's Hall; treated as the owner and recorded as looked.
- moulin-legare: the Canadian Register's Builder field gives François Maisonneuve, but its text says he was granted the land on condition he build the mill, i.e. the owner; recorded as looked.
