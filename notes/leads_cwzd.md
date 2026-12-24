# leads_cwzd: Leads: Macon, Fairfield, Lancaster, Gautier
state: Alabama, Mississippi, Pennsylvania
region: al, ms, pae
date: 2026-12-24
places: 4
file: data_leads_cwzd.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`, all 16 settled or deferred. Outcomes: 4 added, 2 on the map already, 1 gone, 1 dropped, 5 nosource, 3 later, 0 not reached.

Added: the Old Noxubee County Jail of 1907 at Macon, Mississippi, now the Noxubee County Library (Register form 79001333, HMdb marker 92667, two WCBI reports, a 2013 blog post; picture from Commons confirms red brick and the red tile roof); the Miles Memorial College Historic District at Fairfield, Alabama (form 93001031, Alabama News Center 2021 on the Williams Hall restoration grant); the Hamilton Club (Long mansion) at Lancaster, Pennsylvania (SAH Archipedia PA-02-LA19 only); Gautier School at Gautier, Mississippi (form 12000922, Wikipedia). Sources were read with `form.py`, `page.py`, `wiki_raw.py` and web search result lists; the web fetch tool was not used.

Not checked: opening hours for the Noxubee County Library (no page of the library's own was found, `hours='?'`); whether the 1907 jail closed in 1977 (WCBI) or 1978 (the form says the county built the new jail in 1978), so that entry is `conf='mixed'`; red brick for the Hamilton Club (SAH says worked stone, no picture found, `brick='?'`); Gautier School's walls (concrete by the form, white-painted in the 2012 Commons photographs, `bcol='maybe'`); Brown Hall's architect is "Tisdale, Stone & Pinson" in the form text and "Tisdale, Stone & Patton" in the Park Service record (the form text is used, both are in `archw`); Gautier's architect is McCleskey Sr. in the form and Jr. in Wikipedia. Pins: the Noxubee jail was moved about 30 m onto the red-tile-roofed building on the aerial; the Miles pin was moved off houses onto the old quadrangle; Gautier is the address lookup on the school complex (which wing is the 1940 building was not settled, `prec='site'`).

Closed: Fourtner Covered Bridge and Rosemont Cemetery (named in the Uniontown town entry) on the map; Great Northern Elevator gone (demolished 2022 to 2023); Southwestern Bell Administration Building dropped (Brutalist by its Register form); nosource for the Norway Township round barn (not seen on the aerial at the form's UTM point), Macluria log house (one line in the New Harmony NHL form), Wares Furnace (Encyclopedia of Alabama gives only "six miles south of Columbiana"), Eddyville D&H outlet (nothing describes remains) and the Demopolis breastworks (one line in the 2014 district form; aerial shows house lots). Later: the old Mackinac Island courthouse (courthouses.co came back empty), the Zimmer glove factory ruins (undark.org 403), the Blacksher House ruin (Brewton Standard article addresses return the front page).

Where I hesitated: Gautier School, a Streamline Moderne school of 1940. Moderne is allowed and it is before the 1945 line, but it is a plain working school; it went in as view-only. The Demopolis breastworks might be worth an entry if someone finds the owner and a photograph.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Noxubee County Library hours | Macon, MS | The 1907 jail is the library (added as old-noxubee-county-jail-1907-macon) | A page of the library system's own with opening hours |

## Tips
- Brewton Standard article addresses (`brewtonstandard.com/?p=N`) return the paper's front page to `page.py`, not the article.
- courthouses.co pages come back nearly empty to `page.py` (85 characters); uscountycourthouses.org reads but says little.
- Old Register forms give UTM references; with no pyproj in the workspace a few lines of Python convert them (zone, easting, northing to latitude and longitude). A tool for it would help.
- `leadq.py done ... dropped` refuses a reason containing the word "copy" (it reads it as a failed page): say "nomination PDF" instead.
