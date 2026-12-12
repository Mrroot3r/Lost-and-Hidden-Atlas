# leads_tcnk: Leads: Chase stone barn, Tacoma federal building, Portland armory and Vancouver Odd Fellows hall
state: British Columbia, Maine, Washington, Wisconsin
region: bc, mes, wa, wi
date: 2026-12-12
places: 4
file: data_leads_tcnk.py

## What this batch is
A scheduled "leads" run: sixteen leads from `tools/leadq.py next 16`, all but one settled. Outcomes (in `tools/lead_tcnk.py`): 4 added, 1 onmap, 4 gone, 1 dropped, 5 nosource, 1 later, 0 not reached.

Four places were added: the Daniel E. Krause Stone Barn (1903, fieldstone, now owned by the Town of Chase, Wisconsin); the 1908-1910 U.S. Post Office and Federal Building in Tacoma (still a post office, now Court House Square); the 1895 State of Maine Armory in Portland's Old Port (the Portland Regency Hotel since 1987); and the 1906 Independent Order of Odd Fellows Hall at Hamilton and West Pender in Vancouver. Sources: the National Register record and form for Tacoma (`form.py`), Wikipedia read as raw text, the Town of Chase's page, Farm Progress (October 2026), the Tacoma-Pierce County Chamber (2023), the hotel's own history page, Canada's Register of Historic Places and Vancouver Is Awesome (2022), all read with `page.py` and `wiki_raw.py`. Pins are address points, each looked at on the aerial; the barn's was moved about 20 m onto the barn roof and given the gravel lot beside it as its parking point. Dates recorded for Tacoma only (excavation begun August 1908, opened July 16, 1910). Pictures chosen from Commons for Tacoma and Vancouver; the barn and the armory show their Wikipedia pictures. Not checked: any hours (all `?`; the post office's came only from a directory, which is not a source), parking except at the barn, interiors, and the armory's brick colour (`brick='?'`: Wikipedia says brick, no picture was opened).

Where I hesitated:
- Murray Hill, Mount Morris: closed as onmap against mount-morris-tb-sanatorium-murray-hill-ny, the county campus entry; whether the 1839 Murray mansion itself survives on the campus was not settled.
- Lee and Gould Furnace: nosource. The blog and Waymarking point put it at the Bucksnort exit beside a road, but the Register keeps the site restricted and no source names the owner or a public view; the stack does not show under the trees on the aerial.
- Detroit's Statue of Liberty, Dallas's Chamber of Commerce building, Lynn's Cobbet School: nosource; each video name fits more than one thing (a 1918 temporary statue; several chamber buildings; Cobbet Junior High, already on the map as english-high-school-lynn, and today's Cobbet Elementary).
- South Division High School, Milwaukee: gone (demolished 1978), though OnMilwaukee (2015) says its copper dome was built into Bluemel's garden center on West Loomis Road; whether the dome is still there was not checked, and it may be worth a curio entry.
- Big Sandy hospital house: gone on the strength of HMdb's own note that no house stands near the 1932 marker (2024).
- Fort Herkimer Waste Weir: nosource; only OpenStreetMap maps it.
- Vancouver Odd Fellows hall: the video said only "Odd fellows lodge"; the 1906 hall at 505 Hamilton is the one Canada's Register calls the city's earliest surviving fraternal hall, and it was added on its own merits.

Pages that failed: heritage.nf.ca's Currie Premises article (connection reset; the lead is left as later), Rich Campanella's prisons PDF on richcampanella.com (connection reset; 64 Parishes carried the same text).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| South Division High School dome | Bluemel's garden center, 4930 W. Loomis Road, Milwaukee, WI | OnMilwaukee (2015): the 1890s copper dome of the demolished school was built into the garden center's building | Whether the garden center and the dome are still there, and who owns it now |

## Tips
- HMdb marker pages and nearby lists opened with `page.py` in this run (December 12, 2026), though the guide's table says they have been refusing since late November: worth one try.
- `leadq.py done ... nosource` refuses a reason that mentions a page that failed; use `later` then, even when another source was read.
