# Architects job, archs_qsej (December 10, 2026)

30 places from `archs.py next 30`, in `source/tools/archs_qsej.py`; a few styles, materials and uses read on the way in `source/tools/facts_fnft.py`.

- **Named: 11** (8 with an architect, 3 with a builder only). Allegheny County Courthouse (H. H. Richardson, built by the Norcross Brothers), Old Colony House (Richard Munday), Tiffany Castle (Clifton C. Sloan), Hawaii State Capitol (Belt, Lemmon & Lo; John Carl Warnecke & Associates), Montezuma Carnegie Library (Frank E. Wetherell), Grace Episcopal, Middletown (Welch and Talmadge, from the National Register record), Villa Zorayda (Franklin W. Smith), South Park Presbyterian, Newark (John Welch). Builder only: Arney's Mount Meetinghouse (Samuel Smith), Lamar House and Bijou Theatre (Thomas and Turner, for the 1909 theatre wing), Welty's General Store (Francis A. Welty).
- **Looked, nobody named: 12.** Springhill coal mining site, McCarthy House at Edgerton (its form says UNKNOWN), Tubercular Cabin, Atlantic City Fire Station 4, Bank of Sumpter vault, First Methodist Shreveport, Hope Funeral Home, Cape Lookout Lighthouse, Willowbrook Park chimney, Hoag Gristmill, Deutschheim, Parkin.
- **Later: 7.** Wikipedia answered HTTP 429 again and again this run. Glen Gardner sanatorium (deptest.nj.gov would not connect), Denver Woodbury branch (the Wikipedia Colorado Carnegie list gave 429), Modern Woodmen Sanatorium (Wikipedia 429), Lincoln Carnegie Library, California (the Wikipedia list gave 429), Logansport State Hospital (Wikipedia 429, Discover Indiana reset the connection, Washington Times 403), Southwick Hall, Lowell (theclio.com can't be reached from the shell), Pana Carnegie library (the city page gave 404).

## Where I hesitated

- **Welty's General Store:** the only name is the Register's architect/builder line as Wikipedia gives it ("Welty, Francis A., I; et al"). He may be the owner who had it built rather than the man who built it, so I recorded him as builder and not as architect. Worth a second look.
- **Lamar House and Bijou Theatre:** Wikipedia's infobox gives the 1909 theatre's architect only as "Oakley of Montgomery", which is too little to stand as a name, so I left it out. Its general contractors, Thomas and Turner, are recorded as builder. They built the theatre wing only, not the 1817 hotel.
- **Arney's Mount:** Wikipedia says the builder was Samuel Smith, whose name is cut over the door, but goes on to say that "I. Coate" on the other side means Smith may not have built it alone. I recorded Smith as builder and kept that doubt in the row.
- **Logansport:** Asylum Projects says Medical Superintendent Joseph G. Rogers designed the ward buildings and their layout. He was a physician, not an architect, and there was no second source, so nothing is recorded yet.
- **Modern Woodmen Sanatorium:** Charles Fox Gardiner designed the "Gardiner Sanitary Tent" huts, but no source read says who designed the sanatorium itself, so no name is recorded.
- **Hawaii State Capitol:** it is modernist, which the Atlas doesn't want, but it is on the map, so the name is recorded. Its Wikipedia text spells the firm both "Lemmon" and "Lemon". I used the infobox's "Lemmon".

## Tips

- `tools/form.py <number>` is the quickest road when Wikipedia throttles: the Park Service record's "Architects" line named Grace Episcopal's architects when nothing else did.
- Space Wikipedia requests out by 10 to 15 seconds or more. Several in a row get HTTP 429.
