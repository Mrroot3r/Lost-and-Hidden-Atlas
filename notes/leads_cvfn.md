# leads_cvfn: Leads: two Bucknam houses, a Guard post, a fur-trade site, a Jackson church and Laurel
state: Alberta, Maine, Michigan, Montana, Pennsylvania
region: ab, men, mi, mt, pac
date: 2026-12-12
places: 6
file: data_leads_cvfn.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`. Outcomes: 5 added (6 places, since the Bucknam lead gave two houses), 2 on the map already, 3 gone, 5 nosource, 1 later, 0 not reached. Added: the Bucknam House (1792) and the Samuel Bucknam House (1820-21) at Columbia Falls, Maine; the Harrisburg Military Post; Fort George and Buckingham House near Elk Point, Alberta; the 1925 First Church of Christ, Scientist in Jackson, Michigan; the Laurel Downtown Historic District, Montana. Sources were read with `wiki_raw.py`, `form.py` (Register records; the 1978 Samuel Bucknam form and the 2010 Laurel form were read; the 1975 Bucknam form is photo pages only; the Harrisburg form is not digitized, so that entry rests on Wikipedia and the Register record) and `page.py` (history.alberta.ca, historicplacesdays.ca, postcard-past.com). Red brick for four places is from the Commons pictures chosen for them; Harrisburg and Fort George are '?'. Not checked: anything on the ground; whether the Jackson church's new owners use it; the Bucknam houses' present owners; Fort George's summer hours on the province's own page (the province's page gave only the winter closure and fees; the summer days are from Historic Places Days); the exact spots of the two fort sites (the pin is the Wikipedia position by the interpretive centre). The Jackson church rests on one well-researched blog post (Postcard Past, citing 1920s newspapers) plus a 2011 Commons photograph; its dates (work begun January 1925, first service late November 1925) earn the "seems impossible" mark.

Lead outcomes where I hesitated:
- Nash School, Parkersburg (nosource): one personal history site says it stands, closed in the late 1980s, at 13th and Ann Streets; OpenStreetMap maps "Nash School (historical)". Too thin for an entry; a second source (a county record, a Register survey) would let it in.
- J. J. Child Steamer Co. No. 11, Lansingburgh (nosource): history is sourced, survival is not; the aerial shows a vacant lot and a parking lot on two corners. A visit or a current photograph would settle it.
- Crowell-Collier works, Springfield, Ohio (later): Wikipedia says a 2019 permit allowed demolition of all remaining buildings; every Springfield News-Sun article answered 429, so completion was not confirmed. Probably gone.
- B. F. Keith's Theatre, Providence (gone): the video did not say which Keith house; all three candidates (Keith's Gaiety, the Keith's New Theatre/Empire, the Albee) are demolished.
- Fort Worth "old Chamber of Commerce" and the University of Missouri "University Club" (nosource): no way to tell which building the video meant.

Pages that failed: springfieldnewssun.com (429, several articles), abandonedonline.net (403), thegazette.com/history/... (429; the older thegazette.com/news/history/... address of the same article read in full), archive.wvculture.org (522), alberta.ca/fort-george-and-buckingham-house (404).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Crowell-Collier Publishing Company archway | Snyder Park Arboretum, Springfield, OH | Springfield News-Sun headlines (not read: 429) say the archway was saved and stored for the arboretum entrance | Whether it was set up, and where; the articles themselves |

## Tips
- thegazette.com answers 429 at `/history/<slug>` but the older `/news/history/<slug>/article_<id>.html` address from a web search read in full.
- The ArcGIS geocoder put 6015 Township Road 565 (Fort George, Alberta) in an open field a kilometre from the centre; rural Alberta address points need a look on the aerial.
