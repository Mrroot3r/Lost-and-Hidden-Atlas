# Architects run, December 7, 2026 (archs_ryvh)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of their write-ups named anybody, so every row comes from the place's own sources, read with page.py and form.py (Wikipedia, the Park Service's records and nominations, a National Historic Landmark nomination, the Carnegie Libraries in Iowa Project, town and society pages).

- Got a name: 10.
  - An architect (8): sigourney-carnegie-library-ia (Patton, Holmes & Flinn; builder R.H. Fisher Company), monticello-carnegie-library-ia (Patton & Miller; builder E.M. Loop), wolf-creek-inn (Henry McIntosh; Lewis Vaughn), lightship-overfalls-lewes (Rice Brothers Corporation, also builder), excelsior-library-guthrie (Nolen-Moore Architecture; builder Shamrock Construction Co.), st-lukes-methodist-dubuque (George W. Kramer), old-mill-north-little-rock (Frank Carmean; Dionicio Rodriguez), peabody-college-campus-nashville (Ludlow & Peabody; Edward Tilton; Henry Hibbs; McKim, Mead & White).
  - A builder only (2): jackson-house-portsmouth (Richard Jackson), munson-diner-liberty (Kullman Dining Car Company).
- Recorded as looked, nobody named: 17 (beallmore-wellsburg, national-clothespin-factory-montpelier, goldsborough-house-cambridge, grafton-lime-kilns, assateague-light, grist-mill-keremeos, elliott-carnegie-library-hickory, trinity-methodist-church-bridgeville, ogden-mill-cohoes, 475-loudon-road-farmhouse-loudonville, bushnell-hall-ohio-masonic-home-springfield, lees-summit-history-museum-mo, log-cabin-oak-park-heights, john-mcintire-library, port-washington-light-station, gridley-carnegie-library-ca, isinglass-foss-mill-site).
- Later (a page would not open): 3.
  - banc-de-peche-paspebiac: historicplaces.ca reset the connection from the shell.
  - mount-sterling-public-library-carnegie: the library's own pages answered HTTP 403.
  - abernathy-furniture-west-bottoms-flats-kc: its only source is Clio, which the shell cannot reach.
  - In all three the web fetch tool asked for an approval nobody could give in a scheduled run.

Places where I hesitated:
- jackson-house-portsmouth: Wikipedia says Richard Jackson, a woodworker, built the house himself; he was also its owner. Recorded as builder only, not architect (the Register record puts him in its architect field).
- munson-diner-liberty: the infobox gives Kullman Dining Car Co as architect; a diner maker is the builder of a factory-made diner, so it is recorded as builder.
- lightship-overfalls-lewes: Rice Brothers is the shipyard; the infobox gives it as both builder and architect, so both are kept.
- old-mill-north-little-rock: Dionicio Rodriguez was the sculptor of the faux bois concrete; the Register infobox lists him with Frank Carmean as architects. Justin Matthews, the developer, is left out as the owner.
- wolf-creek-inn: the Register field reads "Henry McIntosh, et al., Lewis Vaughn"; only the two named are recorded.
- st-lukes-methodist-dubuque: Tiffany Glass and Decorating Co. is in the Register's architect/builder field for the windows; not recorded.
- assateague-light: Wikipedia's "Built by Barbier & Fenestre" is the lens maker, so recorded as looked.
- grist-mill-keremeos: "constructed by Barrington Price", the entrepreneur who owned it; treated as the owner and recorded as looked.
- elliott-carnegie-library-hickory: the nomination says construction was "superintended by R. G. Henry, a former city manager"; not an architect or contractor, so recorded as looked.
- ogden-mill-cohoes: only the Spindle City brochure was read; the Albany County Register list on Wikipedia was not.

Facts recorded alongside (facts_vhee.py): style for national-clothespin-factory-montpelier ("Wood frame factory", the nomination's classification), 475-loudon-road-farmhouse-loudonville, log-cabin-oak-park-heights, port-washington-light-station and peabody-college-campus-nashville.
