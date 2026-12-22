# lpnhl_nycd: National Historic Landmarks, New York City (part 4)
state: New York
region: nyc
date: 2026-12-22
places: 18
file: data_lpnhl_nycd.py

## What this batch is
Eighteen National Historic Landmarks in New York City (part 4 of 4), taken from Wikipedia's list: fourteen in Manhattan (the SoHo cast-iron district, the A. T. Stewart store, the Stonewall Inn, St. Bartholomew's, 97 Orchard Street, the Tiffany building, the Al Smith and Tilden houses, The Town Hall, the Triangle factory, Union Square, the United Charities Building, the Custom House, the Woolworth Building), two in the Bronx (the United Workers Cooperatives, the University Heights campus) and two in Brooklyn (the Wyckoff House, the Wyckoff-Bennett Homestead). Read: the Wikipedia articles; the National Register records or Landmark forms for nine of them (Smith, SoHo, 97 Orchard Street, Tiffany, Tilden, Triangle, United Charities, both Wyckoff houses), and the record alone for the Coops and Union Square; the city's landmark report on the Coops; the pages of the Tenement Museum, the Wyckoff House Museum, the Historic House Trust, St. Bartholomew's, The Town Hall, the Stonewall visitor center, the Park Service, the Smithsonian and Bronx Community College. Every pin was looked at on the state's leaf-off aerial. NOT checked: the National Arts Club's gallery hours; Union Square's closing time; the bar at Stonewall; whether the Gould library and the Hall of Fame can be visited now (the Conservancy says daily, undated; the college page said the Hall was closed for construction); what the city decided in March 2026 about the Wyckoff-Bennett house; the colour of the brick on the places marked not checked. The Town Hall, the Tilden House and St. Bartholomew's stand in deep shadow on the aerial, so their pins rest on the mapped building outlines.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Surrogate's Courthouse (Hall of Records) | Manhattan, NY | National Historic Landmark 72000888, near 40.71351, -74.00459, across from City Hall | Left for the courthouse list; not on the map on December 22, 2026 |

## Tips
- Row houses and city blocks: take the middle of the building outline, not the corner osmnear.py prints. In Manhattan the corner is often the next house, and the aerial leans tall buildings by several metres.
- The city's landmark reports open with the web fetch tool at s-media.nyc.gov/agencies/lpc/lp/<number>.pdf and give brick, stone and dates in detail.
- form.py answered 504 for three of eleven records and gave them a few minutes later: ask again before calling a form missing.
