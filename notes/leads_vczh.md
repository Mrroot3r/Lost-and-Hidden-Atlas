# leads_vczh: Leads settled: a Colorado stage station, an Atchison abbey campus, a Fort Worth school and a Brooklyn title building
state: Colorado, Kansas, New York, Texas
region: co, ks, nyc, tx
date: 2026-12-12
places: 4
file: data_leads_vczh.py

## What this batch is
A leads run from the queue (tools/leadq.py next 16), on December 12, 2026. Sixteen leads were handed out and settled as: 4 added, 0 on the map, 3 gone, 1 dropped, 7 nosource, 1 later, 0 not reached.

Added: the Johnson Stage Station (Carr Ranch), Gunnison County, Colorado, from Wikipedia, the National Register nomination on History Colorado's site (read in full with page.py) and a BLM highlights PDF; the Benedictine College North Campus Historic Complex in Atchison, Kansas, from the National Register nomination, a scan with no text layer that was read by OCR (tesseract) in the workspace, the Kansas Historical Society listing and the college's ministry page; Arlington Heights High School, Fort Worth, from Historic Fort Worth and Wikipedia; the Lawyers Title Insurance Company building at 188 Montague Street, Brooklyn, from Brownstoner and a Landmarks Preservation Commission designation report.

Not checked: nothing on the ground. The Johnson Stage Station pin is the Register list point and marks the area only: the cabins could not be made out on the satellite picture. Its access rests on the federal land map (BLM, open access) and the nomination; no BLM page about visiting the site was found. The Atchison church's Mass times were not read from the parish's own page (hours '?'). Brick for 188 Montague Street is not known. No picture was found for the Atchison complex (Commons has only the 1957 abbey church) or for 188 Montague. Dates were recorded for the Atchison church only (cornerstone 1866, consecrated 1906); Brownstoner's "Year Built 1904-1906" for 188 Montague was not recorded as a start, since it does not say when work began.

Hesitations: the Kansas houses lead (Abernathy/Lyle, Hycrest, Harkey, Hodges) was dropped as ordinary private houses known only by a style; their State Register nominations on the Kansas Historical Society site were not read, and a later session could. The First Methodist lead (Fort Worth) is "later": the 1908 church at Seventh and Taylor is identified, but nothing read says whether it stands, and the city's context PDF answered 403. Firland's first site, Idaho State Hospital North and Our Lady of Mercy in Philadelphia all lack only a source saying which buildings survive.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- Kansas Historical Society nomination PDFs that page.py reports as NO TEXT LAYER can be read with pdftoppm and tesseract, both installed in the workspace (about a minute for ten pages).
- leadq.py refuses "done" when a page in the session answered 403 for that lead, even if other sources were read; record "later" then, as it says.
