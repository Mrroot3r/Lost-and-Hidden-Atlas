# leads_qevy: Leads: Eastville, Sweetwater Dam, Old Princetown Road, Williams Depot
state: Arizona, California, Prince Edward Island, Virginia
region: az, ca, pe, va
date: 2026-12-06
places: 4
file: data_leads_qevy.py

## What this batch is
A leads session (PROMPTS.md job 3): twelve leads from `leadq.py next 12`. Outcomes: 4 added, 0 onmap, 0 gone, 1 dropped, 4 nosource, 3 later.

Added: Pear Valley near Eastville, Virginia (Wikipedia, Virginia DHR register page, the Northampton Historic Preservation Society's history page); Sweetwater Dam near Bonita, California (Wikipedia, the ASCE landmark page, San Diego County Parks' Sweetwater Summit page); a designated stretch of the Old Princetown Road, PEI (Canadian Register of Historic Places, which opened this time); the Williams Depot with the Fray Marcos Harvey House in Williams, Arizona (Wikipedia). Not checked: nothing on the ground; Pear Valley's pin marks the area only (which building on the aerial is the cottage was not settled), its visiting is "by appointment" from Wikipedia alone, and its brick colour was not checked (`?`); no viewing place for Sweetwater Dam was confirmed (a trail is mapped about 250 m south); the Williams Depot's opening times were not read (`hours='?'`); the Old Princetown Road's unpaved state and its pin are from the aerial and the register text only.

Dropped: Loretta (Edmonium), Warrenton, Virginia: a lived-in private house at the end of a long drive, about 400 m from US 17 on the aerial, with no public access named.
Nosource: Homestake Hydroelectric Plant No. 2 (Register gives only "US 14A, Spearfish vicinity"; the lead's point is 1.9 km from US 14A); Exchange Bank, Richmond (an 1865 newspaper item only; the 2025 banking district nomination does not mention it); White Block, Jackson, Michigan (no building of that name found); First Baptist Church, Fort Wayne (the video says only "Baptist Church").
Later (pages failed): Original St. Patrick's, Watervliet (troyirish.org 403); Orphelinat Franco-Américain, Lowell (richardhowe.com 403); Walla Walla City Hall (wallawallawa.gov 403; only one line of the 2015 downtown walking tour was read).

Where I hesitated: Loretta (dropped rather than written as view-only, because it is barely visible from the highway and is somebody's home); Homestake No. 2 (a 1917 plant that would be wanted, but no position could be read); Walla Walla City Hall (the tool rightly refused "nosource" for a lead whose city page failed).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The Canadian Register of Historic Places (`historicplaces.ca/en/rep-reg/place-lieu.aspx?id=<n>`) read in full with page.py; an earlier session's note said it never opened.
- The leadq, built, facts and pics tools each take their own four letters for their file, which differ from the data file's; pick the data file's letters after the first `leadq.py done` so at least that file and the lead file match.
