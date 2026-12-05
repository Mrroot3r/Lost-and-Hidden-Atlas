# leads_fhdh: Leads: a Nevada ghost town, a powder mill, a causeway, a mine ruin, a club hall and a town green
state: British Columbia, Colorado, Connecticut, Nevada, New York, Texas
region: bc, cny, co, ctsw, nv, tx
date: 2026-12-05
places: 6
file: data_leads_fhdh.py

## What this batch is
A leads-queue session (tools/leadq.py next 12): all twelve leads settled. Added 6, onmap 1, gone 1, dropped 0, nosource 4, later 0.
Added: Hamilton ghost town, Nevada (Wikipedia, Travel Nevada, Nevada Magazine; the two disagree on the town's 1869 size and on when the county seat moved to Ely, both given, conf='mixed'); the Belmont Powder Mill site, New Woodstock, NY (Pomeroy marker as transcribed on HMdb; marker only, nothing read says what is left of the mill, canal or dam); the 1912 Galveston Causeway, now a railroad bridge (Wikipedia, Park Service record; pin moved off the I-45 bridges onto the railroad lift span seen on the aerial); Zincton mill ruins, BC (Wikipedia, an Arrow Lakes Historical Society photo record, the provincial resort review; ruins not picked out on the aerial, pin is Wikipedia's area point); the Knights of Columbus hall at 1555 Grant Street, Denver (the city's landmark application: Temple Buell's 1928 rework of Fletcher's 1889 carriage house and water tower; the 1963 mid-century hall beside it is mentioned, not the subject); the New Haven Green (Wikipedia; apart= the three churches already on the map).
Onmap: the Bridgeport East and North Carnegie branches (both already in data_carnegie_ne_rkvd; their present use is still not known). Gone: Evansville's 1887 city hall, razed about 1971 (City-County Observer, read through the web fetch tool). Nosource: the East Louisiana State Hospital cemetery (no location or visitor access in anything read); Philadelphia's second Masonic Hall at 713-721 Chestnut (1853-55, sold 1873; nothing read says whether it stands); Denver's 1884-86 post office at 16th and Arapahoe (fate not in what was read); Oklahoma City's Washington School (two schools had the name: one razed about 1964, the other's fate not given).
Not checked: owners of the Hamilton townsite and of the Zincton ruins (both written as look-only), parking in Denver and New Haven, hours (none apply), red brick for five of the six places ('?'), interiors. Only the KofC hall says brick='some', from the application's red brick on the 1963 hall and the brick back wall of 1928.
Hesitated: New Haven Green as cat='inst' (a park) rather than 'town' or 'burial'; the Zincton picture is a 1980s photograph whose file name only partly matches (it shows mill buildings in a mountain valley, before the fire); Hamilton's picture was chosen from one candidate.

## Leads
Places you read about and could not finish. One row each. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fate of Denver's first federal post office | 16th and Arapahoe Streets, Denver, CO | Tenth Circuit court building history: built 1884-1886, Second Empire | Whether it was demolished and when |

## Tips
- photo_find.py new crashes with a TypeError when a data file wraps W('...') inside L(): W already returns a [label, url] pair, so write W('Title') bare in links.
- photo_find.py look on four places took over two minutes; run it in the background from the start.
- city-countyobserver.com refuses the shell; the web fetch tool read it.
