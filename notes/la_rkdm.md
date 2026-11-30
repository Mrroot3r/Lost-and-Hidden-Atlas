# la_rkdm: St. Landry Parish: Creole houses, a steamboat port and a Cajun theatre
state: Louisiana
region: la
date: 2026-11-30
places: 9
file: data_la_rkdm.py

## What this batch is
Nine places in St. Landry Parish, Louisiana, the thinnest state when drawn (88 places before, 97 after): the Liberty Theatre in Eunice, Le Vieux Village and the Venus House and St. Landry Catholic Church in Opelousas, Chretien Point Plantation in Sunset, the Academy of the Sacred Heart, Frozard and Burleigh houses in Grand Coteau, and Arlington and the Washington Historic District near Washington. Sources: National Register nomination forms (tools/form.py), Wikipedia (wiki_raw.py), 64 Parishes, the City of Opelousas page. Pins were looked at on the Esri aerial only. Not checked: hours and tours for every place (the Opelousas village's hours, church Mass times, whether Chretien Point still takes visitors, Sacred Heart tours), which house can be seen from a public road, and the Sacred Heart and Washington interiors. Four pictures were chosen from Commons; Washington, Arlington, Frozard and Burleigh have none. Burleigh's pin is area-only (the house is not picked out among trees).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Federal Building (Opelousas) | 162 S. Court St., Opelousas (30.53298, -92.08281) | Register record: architect Jeremiah O'Rourke, 1893, Romanesque; the form is only photographs | A text source on its history and present use |
| Midland Branch Railroad Depot | 1st and North Sts., Eunice (30.49384, -92.41505) | Register record: built 1894 by the Midland Branch Railroad Co.; form is only photographs | Any text source, and whether it still stands |
| Michel Prudhomme House | 1152 Prudhomme Circle, Opelousas (30.54444, -92.07644) | Register 1977; form has a pigeonnier but its description text did not read | A readable description and access |
| Opelousas Historic District and City Hall | Court and Landry Sts., Opelousas | Wikipedia: 18 buildings, 1840 to 1939; City Hall of 1932 | Hours/access; a site visit source |
| Moundville, Homeplace, Starvation Point, MacLand | near Washington (30.64, -92.07) | Listed plantation houses, no coordinates for some | Forms were not read |

## Tips
- Running setup.sh a second time moves the workspace's own new files to workspace/mine/ and stray/; copy them back before building.
- publish.sh staged changed sources into the clone when main was behind; a hard reset of the clone and a fresh setup.sh fixed it.
- Many Register forms for Louisiana are photo pages only; the Park Service's own record is then the only source.
