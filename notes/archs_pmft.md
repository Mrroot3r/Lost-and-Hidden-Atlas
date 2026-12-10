# Architects run, December 10, 2026 (archs_pmft)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of their write-ups named anybody except New Haven City Hall's, so the rows come from the places' own sources, read with page.py and form.py (Wikipedia, the Park Service's records and nominations, the Canadian Register, state park and museum pages).

- Got a name: 8.
  - An architect (3): new-haven-city-hall (Henry Austin; David R. Brown), st-elizabeths-center-building-dc (Thomas U. Walter), edgewood-montgomery (Zachariah T. Watkins).
  - A builder only (5): elgin-schoolhouse-nv (Rueben Bradshaw), st-peters-presbyterian-spencertown (William Babcock; Philo Beebe), victoria-beach-lighthouse (John Roney), oleary-railway-station (Mr. Kennedy), rapidan-camp (United States Marine Corps).
- Recorded as looked, nobody named: 21 (adam-stephen-house-martinsburg, arcola-presbyterian-church-tangipahoa, baldwin-hotel-klamath-falls, collinsville-carnegie-library-ok, conestee-mill-greenville, ep-sw-depot-douglas, fort-kent-blockhouse, fort-sherman-coeur-dalene, hmcs-churchill-naval-station, hotel-honokaa-club, jeremiah-lee-mansion, livingstonville-community-church, manoir-de-charleville-boischatel, moulin-a-vent-trois-rivieres, mission-san-antonio-de-padua, old-schoolhouse-mount-holly, powhatan-courthouse, robert-sanders-house-schenectady, santa-fe-trail-marker-olathe-courthouse-plaza-ks, schuch-hotel-saginaw, slaughter-house-covered-bridge).
- Later: 1. waggoner-gates-mill-independence-mo: the MillPictures page answered HTTP 409 twice.
- Styles recorded alongside (tools/facts_keyh.py): New Haven City Hall (High Victorian Gothic), Edgewood (Federal), Arcola Presbyterian (Greek Revival), El Paso and Southwestern depot (Beaux Arts).

Pages that failed on the first try: several Wikipedia pages answered HTTP 429 when fetched eight at a time; fetched again one at a time with pauses they opened, and the rows rest on the second reading. Tip: do not fetch Wikipedia in parallel.

Places where I hesitated:
- edgewood-montgomery: the Park Service record's architect field and Wikipedia name Zachariah T. Watkins, and the form says the house was "built in 1821 by" him. Nothing read says whether he was also the first owner; if he was, he belongs out under the rule about owners.
- oleary-railway-station: the Canadian Register gives the builder only as "Mr. Kennedy". Recorded as written; a fuller name would be better.
- ep-sw-depot-douglas: the form says the architect is unknown but that the drawings were signed by J. J. Campbell, the railroad's Engineer of Maintenance of Way. Not recorded as the architect.
- fort-sherman-coeur-dalene: the form says the chapel was "designed in the War Department" in 1879; an office, not a person, and it covers one of the buildings only, so recorded as looked.
- rapidan-camp: Wikipedia's side box gives "Lou Henry Hoover, US Marine Corps" as architects. Mrs. Hoover was the owner who oversaw the work, so left out; the article says she hired an architect who had built Girl Scout camps but does not name him.
- st-peters-presbyterian-spencertown: William Babcock built the church in 1771; Philo Beebe, a contractor, later moved and enlarged it. Both are recorded as builders.
- new-haven-city-hall: David R. Brown designed the county courthouse beside City Hall (1871-1873), whose front is part of the place; Henry Austin designed City Hall.
