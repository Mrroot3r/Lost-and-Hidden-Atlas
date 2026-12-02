# ga_zkqv: Georgia: Thomasville and Bartow County
state: Georgia
region: ga
date: 2026-12-01
places: 11
file: data_ga_zkqv.py

## What this batch is
Eleven places in two Georgia counties, to start a scatter in a thin state: Thomasville (Thomas County: courthouse, depot, synagogue, two churches, the Martha Poe dogtrot house) and Bartow County (Old Courthouse/museum, Grand Theatre, Noble Hill School, Corra Harris house, Pine Log campground). Facts come from National Register records and forms (tools/form.py), Wikipedia (wiki_raw.py) and, for hours, web-search text quoting the museums' own pages; none of the managing bodies' pages was opened directly. Many 1980s forms are photo captions only, so descriptions are thin and brick is '?' wherever no picture or source showed it; the depot, synagogue and old courthouse brick come from Commons pictures looked at. Pins are Park Service points looked at on the aerial; the Poe house, Corra Harris house and Pine Log camp are `area`. Not checked: who owns the Harris house, Pine Log camp, Grand Theatre use, depot use; service times; interiors.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Rebecca Latimer Felton House | Cartersville, GA (34.20615, -84.79827) | Register 79000697: 1853-1905 plain-style frame house of the first woman U.S. senator | The Park Service point falls on a new apartment complex on the aerial; whether the house survives or was moved |
| Millpond Plantation | Thomasville, GA (30.80177, -83.97172) | Register 76000651; house 1903-05 by Hubbell & Benes, Warren Manning grounds | Private estate; no public access source read |
| Hollywood, Birdwood, Greenwood, Pebble Hill and other Thomas County plantations | Thomasville, GA | On the Register list (tools/gaps.py ga Thomas) | Sources and public access; 29 other Thomas County listings still unwritten |
| Cartersville Roselawn, Sam Jones church, ATCO-Goodyear mill village | Cartersville, GA | Register listings (tools/gaps.py ga Bartow) | Not read |

## Tips
- Georgia's older Register forms are mostly photograph captions with no text; Wikipedia gives a paragraph. Georgia State Archives or local historical-society pages would give more.
- exploregeorgia.org and the museums' own pages could not be opened by the shell; WebSearch result text did quote hours.
- publish.sh names the branch after its argument; this session was told to push to a fixed branch name, so the local branch was renamed before pushing.
