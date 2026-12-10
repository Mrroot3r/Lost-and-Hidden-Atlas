# leads_nnxf: Leads finished: Kansas City, Bridgeport and the Dry Tortugas
state: Connecticut, Florida, Missouri
region: ctsw, fl, kcmo
date: 2026-12-10
places: 3
file: data_leads_nnxf.py

## What this batch is
A scheduled leads session handed 16 leads by `leadq.py next 16`. All 16 were settled: 3 added, 3 already on the map, 2 gone, 2 dropped, 2 nosource, 4 later (a page would not open); none left untouched. Added: the Helping Hand Institute Building, Kansas City (Park Service record and the 1999 nomination, Missouri's 2025 copy); Beardsley Park, Bridgeport (Wikipedia, the Register record and 1999 nomination, the City of Bridgeport's park-history and park-information pages); Fort Jefferson, Dry Tortugas (Wikipedia, the Park Service's hours, fees and directions pages; check.py now only warns on the Dry Tortugas, so the outline block that held this lead is gone). Not checked: anything on the ground; Helping Hand's present use and interior; Beardsley Park's hours and parking, which of the 1999 nomination's buildings (casino of 1884, brick barns, 1897 potting house) still stand, and the statue's date (1899 in the nomination's list, 1909 in Wikipedia and on the pedestal: conf='mixed'); Fort Jefferson's red brick (left '?': no picture of it was looked at, Wikipedia did not answer for pictures). Red brick for Helping Hand is from its Commons photograph. Pins looked at on the aerial: Fort Jefferson was moved about 90 m from the east wall onto the parade ground; Beardsley Park is an area pin (the Register point falls on the wooded edge of the zoo).

Hesitations: Paducah's "old post office with its bell tower" was taken to be the 1883 post office and courthouse (razed in the 1930s, Federal Judicial Center), since the 1938 building is already on the map; the tower itself was not seen. The Pittsburgh "liberty theater" was taken to be the East Liberty one by its place in the video (between East Liberty Presbyterian and Saints Peter and Paul): demolished 1968. The Parkersburg schools lead was closed nosource although one personal history site (electricearl.com, 2021) says Nash (Willard) School still stood and McKinley closed in 2019: one personal site and no look at either building was too thin. The Whitehall canal prism and the Armlin Hill LiDAR pit were dropped for want of any public way to them. The Hurd "yellow cat tea house" was closed onmap because lovers-leap-ruins already names it.

Pages that failed (leads put back with `later`): Kalamazoo Public Library local-history pages (HTTP 403) for Portage Street School; archindy.org (403) and Indiana Memory (429) for St. Benedict, Terre Haute; lastateparks.com (403) for Winter Quarters; obu.edu's Arkansas Baptist church-history PDF (403) for Central Baptist, Hot Springs.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| McKinley School | St. Mary's Avenue and Nineteenth Street, Parkersburg, WV | Built 1903-04, closed at the end of 2019 (Jim Dawson's Parkersburg pages, electricearl.com, 2021) | A second source, its present state, a look at the building |
| Nash School (built as Willard School) | Thirteenth and Ann Streets, Parkersburg, WV | Built about 1901, closed in the late 1980s, still standing in 2021 (electricearl.com) | A second source, its present use, a look at the building |

## Tips
- `form.py` missed Missouri's copy of the Helping Hand form because the Park Service record misspells the name ("Institue"); `form.mo_index()` in Python found it by slug, and `form.pdf_in_viewer()` on `https://mostateparks.com/media/pdf/<slug>` gave the file. A looser name match in `state_copy()` would catch such typos.
- `nearby.py` piped into `head` ends in a BrokenPipeError traceback; harmless.
- A grep for a video lead's name should try the plain spelling too: "Leithner" missed the Leitner Building already on the map (found only by `nearby.py` on the address).
