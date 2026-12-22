# leads_bkzr: Leads: a state hospital's numbered graves, Montauk Manor, Madison East High, Yale's Vanderbilt Hall, a Wichita stone church, a 1760 Palatine frame house and a Wyoming gold-camp hotel
state: Connecticut, Kansas, New Jersey, New York, Wisconsin, Wyoming
region: ctsw, ks, mohw, njc, nyc, wi, wy
date: 2026-12-22
places: 7
file: data_leads_bkzr.py

## What this batch is
A leads run started by a schedule: sixteen leads from `leadq.py next 16`, all settled or set aside. Added 7: the Marlboro State Hospital cemetery in Big Brook Park (NJ), Montauk Manor (NY), Madison East High School (WI), Vanderbilt Hall at Yale (CT), First Presbyterian Church in Wichita (KS), the Wohleben House (Palatine German Frame House) at Herkimer (NY) and the Carpenter Hotel, now the Miner's Delight Inn, at Atlantic City (WY). On the map already: 1 (Avondale Railway Station, NL). Gone: 4 (the Fort Pitt Hotel and its Norse Room, razed 1967; the Hotel Walton, Philadelphia, demolished in the 1960s; the Imperial Hotel, Indianapolis, demolished in the late 1940s; the Crowell-Collier building, Springfield, Ohio, torn down 2015). Dropped: 0. No source: 3 (Columbia's "water and light plant", which plant is meant cannot be told; the Young Surgical Building at Fairfield, Maine, whose style no page read gives; the Ipswich Masonic Temple, South Dakota, with no description anywhere read). Later: 1 (the six Wisconsin charcoal furnaces: the Straka and Gueller paper at core.ac.uk and the Wisconsin Historical Society property record answered 403). None left untouched.

Sources were read with `page.py`, `wiki_raw.py` and `form.py` (the Montauk Manor, Palatine German Frame House and Carpenter Hotel records, and the Carpenter Hotel form of 2012), plus web-search result lists to find pages. No web fetch tool was used. Pins were looked at with `pincheck.py` (aerial only, no LiDAR: all are standing buildings or a cemetery in open ground). Not checked: anything on the ground; interiors; hours for Montauk Manor, the Carpenter Hotel and the Wichita church (no page of their own could be read: `hours='?'`); who owns the Wohleben House (treated as private, view from NY 5); red brick for six of the seven (`'?'`; Wichita is limestone by GPSmyCity).

Where I hesitated:
- Marlboro: the hospital itself is wholly gone, so the entry is its cemetery, which Wikipedia says is within Big Brook Park. The cemetery coordinate (from the retired federal place-name record, to the second) falls in a mown field on the 2020 aerial and the rows of markers could not be picked out, so the pin is `area`. The parking point is the nearest Big Brook Park lot OpenStreetMap maps; on the aerial it is a bare round patch.
- Montauk Manor and the Carpenter Hotel are working lodgings, so `open` with `hours='?'`; neither page read says whether non-guests may go in.
- First Presbyterian, Wichita: the story rests on Waymarking (which quotes the church's own history) and GPSmyCity; the church's own site could not be reached from the shell. Waymarking says it was listed on the Register in 1972, but `form.py` found no such Kansas listing, so that is left out. Build dates recorded: cornerstone November 13, 1910, first sermon April 7, 1912.
- Young Surgical Building: closed as nosource rather than dropped, because no page says it is modernist; a picture of it would settle the style.
- Columbia, Missouri: the video's "water and light plant" may be the 1892 plant at Sherman's dam, the city's 1912 Municipal Power Plant at 1501 Business Loop 70 East, or the university's 1921 plant.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Columbia Municipal Power Plant | 1501 Business Loop 70 East, Columbia, MO | Built 1912 of brick and stone, still producing power (COMO Magazine, 2017) | Whether the 1912 building itself stands, from a source or a picture |

## Tips
- core.ac.uk PDFs answered 403 to `page.py` this time, though an earlier note says the CORE copies opened (with the web fetch tool).
- wisconsinhistory.org property records answer 403 to `page.py`.
- Montauk Manor's site, historypointer.com, Lost New England, Buildings of New England, Cowboy State Daily, WYSO, Clio (theclio.com) and Shorpy all read with `page.py` from this session; the Pittsburgh Post-Gazette's "The Digs" and the Springfield News-Sun did not (403, 429).
