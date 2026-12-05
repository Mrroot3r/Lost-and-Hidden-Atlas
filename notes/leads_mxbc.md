# leads_mxbc: Leads: Atlanta, Taylors Island, Fort Pierre, Leavenworth
state: Georgia, Kansas, Maryland, South Dakota
region: ga, ks, md, sd
date: 2026-12-05
places: 5
file: data_leads_mxbc.py

## What this batch is
A scheduled leads run: twelve leads from `leadq.py next 12`, all settled. Outcomes: 4 added (5 places), 1 onmap, 1 gone, 0 dropped, 6 nosource, 0 later. Added: Girls' High School (Roosevelt High) in Atlanta, from the City of Atlanta landmark page (read through the web fetch tool, because page.py got a 403) and Wikipedia; the Grace Episcopal Church complex on Taylors Island, Maryland, from three HMdb markers, the Maryland Historical Trust summary, the Old Trinity Church page on the Grace Foundation and Wikipedia; the Stockgrowers Bank and the Congregational church in Fort Pierre, South Dakota, from the Register record and form (bank), Wikipedia (church) and the Fort Pierre driving-tour booklet of 2020; and the Leavenworth Landing Historic District, Kansas, from the state register form of 1981, a two-page scan read by OCR. Not checked: whether the Leavenworth block still stands as described (no source newer than 1981 was found that names it; the 2024 state aerial shows buildings on the block); the Fort Pierre pins (address lookup and Wikipedia coordinate; neither falls plainly on its building, so both are marked site); the Congregational church's service times; any interior. Grace complex is conf='mixed': the Register gives the chapel of ease about 1820 and the marker 1707 to 1720, and the schoolhouse's move is 1955 in one source and 1959 in the other. The Stockgrowers Bank form (1977) calls the brick buff; a 2010 Commons photograph shows orange-red brick, and brick='yes' was taken from the photograph. The old Fort Pierre school (part of the Fort Pierre lead) was left out: it is a remodelled frame house, now a private family residence.

Pages that failed: atlantaga.gov answered 403 to page.py (the web fetch tool read it); nps.gov's Pierre and Fort Pierre travel itinerary answered 404.

Hesitations: Atlantic City High School's 1923 building (nosource): no source read says whether it still stands. Erie "new Chamber of Commerce", Sioux Falls "old YMCA" and Topeka "Mulane bank" (nosource): video names that no search tied to a building. Harpersfield toll gate and the Anthony spice factory (nosource): the HMdb markers are the only sources and say nothing of remains.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Atlantic City High School, 1923 building | Albany and Atlantic Avenues, Atlantic City, NJ | Wikipedia: opened September 17, 1923, cost over $1.75 million, 1,000-seat auditorium | Whether it still stands, and what is on the site |

## Tips
- Kansas Historical Society register search by county (`.../natreg_listings/search/page:N/county:LV/...`) worked on December 5, 2026, and its State Register nomination PDFs are scans: `pdftoppm` plus `tesseract` read a two-page one in seconds.
- atlantaga.gov landmark pages refuse page.py (403) but open in the web fetch tool without an approval prompt.
