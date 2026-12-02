# ar_ctmv: Arkansas: Newton, Arkansas and Ashley counties
state: Arkansas
region: ar
date: 2026-12-02
places: 12
file: data_ar_ctmv.py

## What this batch is
Twelve places in three counties of Arkansas, the state with the fewest places on the map: Newton County (Villines Mill, the Newton County Jail, the Harp Creek Bridge, the Hudson Sanitarium farm buildings), Arkansas County (Old Gillett Jail, the Bohnert rice pump engine, Tichnor rice dryer, Standard Ice Company and Riceland Hotel in Stuttgart) and Ashley County (Hamburg Presbyterian Church, the Hamburg square, the Sumner-White dipping vat). Sources: Register records and forms (tools/form.py), Wikipedia (wiki_raw.py), and a web search result for the Park Service's Boxley Mill page. Not checked: anything on the ground, present use of the Stuttgart buildings, parking (no tools/parking.py run, so no trailhead points), whether the Hamburg church is open. Pins were looked at on the aerial; the Villines Mill pin sits on the pond edge with the mill hidden by trees, and the dipping vat is in woods at the Register point only. Brick was read from the forms, and from a Commons picture for the Hamburg square; Gillett jail and Hamburg-side buildings left '?' where nothing settled it.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Ashley County Courthouse (Register 100009391) | Hamburg, AR (33.22739, -91.79616) | Listed recently; Wikipedia says the old courthouse site on the square is now a park | No form or article read; unclear which building is listed |
| Crossett Experimental Forest Buildings 2, 6, 8 | Crossett, AR (33.0343, -91.9394) | CCC-built log-and-plank buildings, 1939, Forest Service land | The form's description text did not read; not written up |
| Crocketts Bluff Hunting Lodge | Crocketts Bluff, AR (34.4481, -91.2207) | 1956 lodge, Bradley Lumber Co. | Mid-century lodge, left out as possibly modernist; no source on access |
| Jasper Commercial Historic District, Newton County Courthouse | Jasper, AR (36.01, -93.187) | Listed 2009 and 1994 | Not read |

## Tips
- NPGallery form text for Arkansas often starts with pages of boilerplate: search for "SUMMARY" and "Criterion" rather than printing the start.
- pincheck --lidar on 12 pins ran past 10 minutes in the background; sheets are only written at the end.
