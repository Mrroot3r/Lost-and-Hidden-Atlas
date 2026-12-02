# mt_rvbz: Montana: Billings and Yellowstone County
state: Montana
region: mt
date: 2026-12-02
places: 11
file: data_mt_rvbz.py

## What this batch is
Eleven places in Billings and the Yellowstone valley (Yellowstone County, 102 Atlas places in Montana before, 113 after): the Austin North "Castle", the Elks Club (Chamber of Commerce Building), the Masonic Temple, the Electric Building, Montana National Bank, the Communal Mausoleum, McMullen Hall, the Erb House in Laurel, the Huntley Project Office at Ballantine, and the Mossman Overpass and Huntley Bridge. Drawn with `choose.py --thinnest` (Montana). Facts come from National Register records and forms read with form.py (the Elks building, Austin North house, McMullen Hall, Huntley office, the two bridges), Historic Montana pages (Electric Building, Erb House, Montana National Bank), the 2019 draft form for the mausoleum, and Wikipedia (Masonic Building). Pins were checked on the aerial; the two bridge pins were moved onto the structures. Not checked: present use, hours or interiors of any building; brick colour for the Masonic Temple, Montana National Bank and McMullen-style stone trim was not settled (marked "?"). Brick answers for the Elks building, the Austin North house and McMullen Hall come from photographs opened in the session. The Elks building's dates differ inside its own form (1910 dedication, 1911 construction) and the Electric Building's dates differ (1914 Historic Montana, 1916 Park Service); both are given. The 1957 First Congregational church was left out as a mid-century building.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Carpenter Paper Company | Billings (45.78579, -108.49635) | Warehouse of 1917, later Carpenter Paper; a 1951 expansion; an event venue now (web search summary only) | Its state nomination PDF moved; no page opened |
| Crystal Ice & Fuel Company | Billings (45.78557, -108.49785) | Listed 2022 | No form or page read |
| Fratt-Link House and Kate Fratt Memorial Parochial School | Billings (45.77987, -108.52011) | Listed 2022 | No form or page read |
| Arnold Graf House | Billings (45.79716, -108.53256) | Listed 2015, built 1940 | Style not checked; may be modern |
| Dude Rancher Lodge | Billings (45.78453, -108.50939) | 1950 | Mid-century modern: not wanted |
| Laurel Downtown Historic District | Laurel (45.67153, -108.77217) | Listed 2010 | Form not read |

## Tips
- Montana's state nomination PDFs (mths.mt.gov/Shpo/docs/NRnoms) answered 404 for the 2022 listings; Historic Montana (historicmt.org/items/show/N) pages read fine with page.py --all and give a good paragraph and the architect.
- form.py finds nothing for listings numbered 1000xxxxx (2019 on): use a web search for the building's name plus "Historic Montana" or the town's agenda packet PDF.
- The Register points for the two bridges were 200 m off; check coordinates against Wikipedia.
