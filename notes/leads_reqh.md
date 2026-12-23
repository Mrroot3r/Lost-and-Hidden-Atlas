# leads_reqh: Leads: downtown Shreveport, a Kauai heiau, the Winchester works and four more
state: Arizona, Connecticut, Hawaii, Louisiana, Missouri, New York, Texas
region: az, ctsw, hi, kcmo, la, nyc, tx
date: 2026-12-23
places: 7
file: data_leads_reqh.py

## What this batch is
A scheduled leads run, handed 16 leads by `leadq.py next 16`. Outcomes: 7 added, 3 onmap, 0 gone, 0 dropped, 6 nosource, 0 later; none left untouched. Added: the old federal building (post office) at Del Rio, the 1931 Cochise County Courthouse at Bisbee, the Brooklyn Training School for Teachers (P.S. 138), the James Fitzpatrick Saloon Building (The Majestic) in Kansas City, the Winchester Repeating Arms works in New Haven, Hikinaakalā Heiau at the Wailua river mouth, and downtown Shreveport as one town entry. On the map already: the Tacoma Masonic Temple, the Everett House in Washington, and the Tong Wo Society Building (the queue's Halaula row is the same building as the Kapaau entry). Closed as nosource: Friends' Place (Lawrence, KS), the Hawthorne Block (Salem), the Home for the Friendless (Lincoln), Walnut Hills High School's "older building", First Baptist Church of Mobile's 1909 building, and the D&H shops at Whitehall. Sources were read with page.py, wiki_raw.py and form.py (Register forms for the Winchester and Shreveport districts); the Del Rio, Bisbee and Kansas City entries rest on local history pages, American Courthouses, Waymarking's copy of a district plaque, KC Yesterday and The Pitch. Not checked: anything on the ground, interiors, and opening hours for the courthouses and the Majestic (Visit KC's listing is a directory; the restaurant's own page was not read, so hours='?'). Red brick is '?' for most: no source gave the colour and only the Bisbee and heiau pictures settled it. Pins: all on the buildings on the aerial except Bisbee, where the courthouse address point falls on the same spot as St. Patrick's church pin and the aerial did not show which building is which; it is prec='area' with apart= to the church. A picture on Commons (Clay Gilliland) shows the courthouse and could be used to place the pin more exactly.

Where I hesitated: Walnut Hills was closed as nosource rather than adding the 1931 building, because the video record says an older building was shown. The Wailua lead (the whole complex) was settled by writing up Hikinaakalā, the heiau at the lead's own coordinate; Kukui and Malae heiau are still not on the map. Shreveport rests on the 1980 Register form alone (no Wikipedia article for the district), and its text describes the district as the form found it.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Malae Heiau and Kukui Heiau | Wailua, Kauaʻi | Named in the state park's Hikinaakalā brochure (Malae) and the Register list (Kukui, 86002746) | A page from the managers on access, and a pin |

## Tips
- The Kansas Historical Society's county register search (all 13 Douglas County pages) does not yet hold listings of 2024 to 2025 such as Friends' Place (100011114); the Park Service has no record for it either.
- archipediavm.upress.virginia.edu (an SAH Archipedia copy that search results offer) resets the connection from the shell, like sah-archipedia.org.
- publish.sh stopped once because tools had changed on main; resync.sh then took a few minutes and the second publish went through.
