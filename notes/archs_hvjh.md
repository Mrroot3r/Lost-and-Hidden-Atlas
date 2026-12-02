# Architects run, December 1, 2026 (archs_hvjh)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of their write-ups named anybody, so every row comes from the place's own sources, read with page.py, and from the Park Service's record or form read with form.py.

- Got a name: 10.
  - An architect (8): herington-carnegie-library-ks (Crowell and Van Meter; built by Sharp Brothers), bronx-borough-courthouse (Michael J. Garvin; Oscar Bluemner), riley-county-courthouse-manhattan (Holland and Squires), old-lynn-high-school (Gridley J. F. Bryant, 1850; George A. Cornet, 1924), nypl-st-george-library-center (Carrère and Hastings; built by J.C. Vreeland Building Company), green-river-carnegie-library-wy (William Dubois), santa-cruz-garfield-park-carnegie-library-ca (W. H. Weeks), galveston-orphans-home-bryan-museum (Alfred Muller).
  - A builder only (2): prevost-manor-house-greenville (Fitch Lamphere, contractor), pig-tail-bridge-wind-cave (South Dakota Highway Department).
- Recorded as looked, nobody named: 20.

Places where I hesitated:
- bronx-borough-courthouse: Wikipedia says the design is attributed to both Garvin and Bluemner and that accounts differ on who really designed it; both are recorded and the row says so.
- prevost-manor-house-greenville: the Greene County Historical Journal calls Fitch Lamphere the contractor who signed to build the house in 1793; Wikipedia's side box lists him as architect, spelled "Lanpher, Fitch". Recorded as builder, with the journal's spelling.
- pig-tail-bridge-wind-cave: the Register form's Architect/Builder field says South Dakota Highway Department; the form's text also speaks of rustic design applied by Park Service engineers, unnamed. Recorded as builder.
- galveston-orphans-home-bryan-museum: only the Register record (significant year 1902) names Alfred Muller; Wikipedia names nobody, and the form itself is not digitized.
- limon-depot-co: the Register's Architect/Builder is the Chicago, Rock Island & Pacific Railroad, which owned the depot. Following the earlier run's treatment of a railroad's own engineering department as the owner, recorded as looked, not as a name.
- menokin-warsaw: the Register record lists John Ariss, but the form says only "possibly John Ariss"; a hedge, so recorded as looked.
- cayuga-museum-case-lab-auburn: the Register record lists Louis Comfort Tiffany, but that is the Tiffany Glass and Decorating Company window of the 1890s, not the house; recorded as looked.
- burnham-tavern-machias and mccarty-stone-cottage-coeymans: the only name is the owner who built it (Job Burnham; David McCarty); recorded as looked.

Not checked: the township historical society page for the Old Stone Union Church and History Nebraska's Fort Robinson page refused the fetch.

Tips for the next session: `form.py <state> "<part of the name>"` finds a listing's record without its number, and the record's "Architects:" line settles many places in one call. "Unknown" there, and an empty Builder/Architect box on an old form, are good grounds for a "looked" row.
