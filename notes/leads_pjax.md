# leads_pjax: Leads settled: a Hollidaysburg seminary, the Dixie Brewery, a Louisville theatre, Houlton's courthouse and a Paseo apartment house
state: Kentucky, Louisiana, Maine, Missouri, Pennsylvania
region: kcmo, ky, la, men, pac
date: 2026-12-22
places: 5
file: data_leads_pjax.py

## What this batch is
A scheduled leads run (leadq.py next 16). Handed 16; 15 settled or put back, 1 not got to. Outcomes: 5 added, 3 onmap, 1 gone, 1 dropped, 2 nosource, 3 later; 1 not reached (the six Mid-Atlantic furnaces, Keep Tryst and others, from note furn_midatl_futw: none of the six is on the map, and a six-place lead was too much for the time left). Added: Highland Hall, Hollidaysburg (Wikipedia and the Register record; brick not settled, the walls are stone); the Dixie Brewery tower, New Orleans (Wikipedia only, which reports the VA's 2014-era plan to keep the tower, so conf='mixed'; the aerial shows an older block on the spot); the Broadway Theater, 816 East Broadway, Louisville (Cinema Treasures and After the Final Curtain, 2026); the Aroostook County Courthouse and Jail, Houlton (the Register form, read in full: begun April 1859, completed by November 1, 1859, so dates recorded in built_dyjf.py); the Maine Apartments, 1300 The Paseo, Kansas City (Missouri's copy of the Register form; OpenStreetMap names the building The Thomas, which the form gives as another name, and the aerial shows it standing, so the old lead's "cleared lot" was the Wikipedia point, not the building). Pins are street addresses, Wikipedia points or an OpenStreetMap building, each looked at on the aerial. Not checked: inside any of them, hours (none keeps public hours except the Broadway's events), parking beyond the street, red brick for the Dixie tower and the courthouse (the sources say brick but not its colour; Wikipedia did not answer the picture tool).

Hesitations: the Broadway Theater is taken to be the video's "Broadway Theater" because it is the one Louisville theatre of that name on Cinema Treasures. Bryan Memorial Hospital was dropped: the hospital is a 1960s building and later, and the one old building on its campus, Fairview, is already on the map. The Machias paupers' burial ground was closed as onmap with the Stone House, whose entry already names it; OpenStreetMap maps no cemetery there. The Moose Factory lead is onmap because the Centennial Park entry already describes the Staff House.

Pages that failed: centuryhouse.org (connection reset; Snyder Estate lead put back), Brooklyn Public Library photo records and noveltytheater.net (403; Bedford Reformed Church put back), the SAH Archipedia mirror at archipediavm.upress.virginia.edu (reset), an IPFS Wikipedia copy (418) and the pipe-organ database (400) (Holy Trinity, Elgin, put back), a wwltv.com story on web.archive.org (reset).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Jackson water works house (1870) | Jackson, MI, on the mill-pond near the old Michigan Southern depot | waterworkshistory.us: Holly-system engine house 56 by 76 ft with a 45-ft tower and 78-ft chimney, begun April 26, 1870 | Whether any of it stands, and where exactly |

## Tips
- WebSearch works in a scheduled run and finds the building a video name means far faster than guessing Wikipedia titles (it found the Erie Shrine club's fate and the Louisville theatre in one search each); Wikipedia's own search API answered nothing from the shell.
- waterworkshistory.us has a page per city (waterworkshistory.us/MI/Jackson/) quoting old descriptions of the first water works; page.py reads it.
