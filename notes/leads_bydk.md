# leads_bydk: Leads settled: Taos Pueblo, St. Roch, St. Hedwig and six more
state: Colorado, Indiana, Louisiana, Michigan, New Mexico, New York
region: adk, cny, co, in, la, mi, nm, wny
date: 2026-12-08
places: 9
file: data_leads_bydk.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`. Outcomes: 9 added, 2 on the map already (Maison Gabrielle-Roy is gabrielle-roy-house-winnipeg; the Yellow Meeting House lead is yellow-meeting-house-cemetery-stillwater), 1 gone (Hotel Westminster, Boston: demolished in the late 1960s for the Hancock Tower, Lost New England), 1 dropped (Roberts-Luther-Mitchell House, Lawrence: the 2022 nomination, read from the Kansas Historical Society's copy, describes a modest 1870 frame folk house, an ordinary private home), 2 nosource (Sacramento County Hall of Records: its end is not given by any page read; "South Methodist Church", Parkersburg: no page says which building), 1 later (Walla Walla High School old building: the school district's Lincoln High School pages answered 403). None left untouched.
Added: Taos Pueblo (the Pueblo's own visiting and hours pages invite visitors; its rules are in the entry); St. Roch Chapel and Cemetery, New Orleans (SAH Archipedia, New Orleans Historical, the Clarion Herald's reopening article; the two give 1867 and 1868 for the epidemic, so conf mixed); St. Hedwig Church, South Bend (Notre Dame's Building South Bend survey, the parish's Mass times); McClelland Orphanage, Pueblo (the 1992 Register form, read from npgallery's pdfhost copy); Holley Railway Depot museum (county tourism page, HMdb marker, Orleans Hub); the Baldwin Branch plate girder bridge on the La Chute River Walk, Ticonderoga (HMdb 158379 and OpenStreetMap's footbridge); the University of Michigan Intramural Sports Building (two University Record articles); the Center of Progress Building at the New York State Fairgrounds (HMdb 176079, Wikipedia, the fairgrounds' page); North High School, Denver (Wikipedia, Denver Public Library).
Not checked: anything on the ground; the cemetery gate hours at St. Roch (its owner's pages are on ecatholic.com and answer 403); the Holley depot's own hours (the county page says only "open Sundays"); the State Fair's and the Intramural Sports Building's hours and who may go in (recreation.umich.edu answers 403); parking at Ticonderoga's bridge. The Healing Mass time at St. Roch is from an article of about 2022. McClelland's build (July 1934 to an open house on February 17, 1935) is marked "seems impossible" by the rule; both dates are the 1935 building's, from the form. Pins: St. Hedwig moved 40 m from the address point onto the church; the rest sat on their buildings on the aerial; Taos Pueblo's pin is the plaza between the house blocks, with the visitor lot as its trailhead.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Paul's Methodist Church (the Southern Methodist congregation) | Eleventh and Market, Parkersburg, WV | electricearl.com: the Southern Methodist church "eventually became St. Paul's at Eleventh and Market"; photographed 1907 | Whether it stands, and a second source |

## Tips
- npgallery's `GetAsset` copy of the McClelland Orphanage form had no usable text layer, but `npgallery.nps.gov/pdfhost/docs/NRHP/Text/<number>.pdf` (found by web search) read in full with `page.py`.
- The Kansas Historical Society's county register pages link each recent nomination PDF (`kansashistory.gov/resource/national_register/nominationsNRDB/...`), which `page.py` reads; `form.py` has no road to Kansas copies yet.
- ecatholic.com parish and cemetery sites, record.umich.edu, recreation.umich.edu and wwps.org answer 403 to `page.py`; the web fetch tool read record.umich.edu and the Clarion Herald (22596.sites.ecatholic.com) pages.
