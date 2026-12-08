# sanat_plns2_rwqk: Tuberculosis sanatoriums, Iowa, Missouri, Kansas and South Dakota
state: Iowa, Kansas, Missouri, South Dakota
region: ia, ks, mo, sd
date: 2026-12-08
places: 4
file: data_sanat_plns2_rwqk.py

## What this batch is

Four places for the state and county tuberculosis sanatoria of the plains, a second try after the Nebraska-only batch: the Missouri State Sanatorium at Mount Vernon (later the Missouri Rehabilitation Center, empty since 2014); the Kansas State Tuberculosis Sanatorium east of Norton (Norton Correctional Facility since 1987); Dubuque County's Sunnycrest Sanatorium (Sunnycrest Manor, a county nursing home); and the cemetery the state kept when it sold South Dakota's state sanatorium near Custer (Custer State Hospital and STAR Academy; buildings brought down in 2022). Sources read: Asylum Projects for the three state sanatoria; Urban Review STL (2008), KBIA (2014) and the Lawrence County Record (2025) for Mount Vernon; the Kansas Department of Corrections' history page; the Encyclopedia Dubuque's two Sunnycrest pages and Julien's Journal (2022); the Custer County Chronicle (2021, 2025), the Hill City Prevailer News (2022) and Wikipedia's Sanator article. North Dakota has no entry: San Haven is on the Turtle Mountain Band's land and no page of theirs read here invites visitors. Not checked: which Mount Vernon buildings still stand today (the 2008 list is the latest read) and who owns them; which Norton prison buildings date from the sanatorium, and the cornerstone itself (its words come from Asylum Projects through a page summary, so they are in the story and not recorded as the words on the building); how much of the 1921 Sunnycrest building is inside the nursing home; the exact spot of the Custer cemetery (the pin is the street's geocoded point, area precision) and whether its gravel road is public; brick on all four.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Iowa State Sanatorium (Oakdale Hall) | Oakdale campus, Coralville, Iowa | Asylum Projects and Our Iowa Heritage: opened 1908 (first two patients February 1, 1908) with an administration building and two cottages with long open-air porches; closed 1981; Oakdale Hall torn down in 2011; the land is the University of Iowa's Oakdale research campus | Anything left to visit (a cemetery, marker or old outbuilding) |
| San Haven (North Dakota Tuberculosis Sanitarium) | Near Dunseith, North Dakota | Wikipedia and the State Historical Society: opened November 1912, closed December 1987; Turtle Mountain Band bought it in 1992; main hospital demolished 2024–25; heritage park planned | Whether the Tribe invites visitors; what stands after the cleanup |
| Robert Koch Hospital and its cemetery | Koch Road, Oakville, St. Louis County, Missouri | Dave Farquhar's history and St. Louis Patina: city quarantine hospital, renamed for Koch in 1910 and turned to tuberculosis; nursing home from 1961, closed 1983, demolished 1989; about 70 marked graves and many thousands unmarked; land sold to Bussen Quarries in 1985 | No public access: private land with no-trespassing signs |
| Leeds Tuberculosis Hospital | Leeds, Kansas City, Missouri | Kansas City Public Library: opened December 25, 1915 on Municipal Farm land; last patients left June 1964; demolished 1971 | Nothing left (a police helicopter base took the site) |
| Jasper County Tuberculosis Hospital (Elmhurst) | Webb City, Missouri | webbcity.net: brick and stone, semicircular, 125 beds, sleeping porches (1916 or 1937, the page gives both); later Elmhurst Nursing Home; the site is now a nursing home's parking lot | Nothing left |
| Kansas City Tuberculosis Hospital No. 2 | Kansas City, Missouri | Only a photograph caption (Pendergast KC collection) seen in search results | Location, dates and what survives |

## Tips

- Asylum Projects cannot be reached from the shell (tools/page.py: connection refused, no archived copy); the web fetch tool reads it at the exact page address, but declines to give a page's text word for word, so exact quotations (cornerstone words) cannot be taken from it.
- tools/geo.py (the ArcGIS geocoder) found new subdivision streets near Custer ("South Star Drive") that OpenStreetMap and Nominatim do not have yet.
- The Custer County Chronicle's site is readable with the web fetch tool; its pages show today's date at the top, so read the article's own date in the text.
- The Maple View Sanitarium (West Union, Iowa, 98000866), the Hariman Sanatorium (Grand Forks, 13000633), the Fresh Air Baby Camp (Wichita, 07001229) and the Fargo Sanitarium are not tuberculosis places (their forms and Prairie Public's piece say what they treated): no need to look again for this pass. Mount St. Rose in St. Louis (9101 South Broadway) is now a school with a concrete Brutalist-looking tower and was left out.
