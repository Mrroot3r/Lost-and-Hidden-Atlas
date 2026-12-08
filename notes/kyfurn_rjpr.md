# kyfurn_rjpr: Kentucky iron furnaces
state: Kentucky
region: ky
date: 2026-12-08
places: 10
file: data_kyfurn_rjpr.py

## What this batch is
Ten charcoal-era iron furnaces in Kentucky, part of a cold blast furnace pass: Bourbon Iron Works (Slate Furnace) and Clear Creek
(Bath) Furnace in Bath County, Estill Steam Furnace (Estill), Buffalo, Hunnewell and Raccoon furnaces (Greenup), Mount Savage
(Carter), Sandy (Boyd), Belmont (Bullitt, now a county park) and Airdrie (Muhlenberg). All read with the web fetch tool, because the
shell here reaches only GitHub: Kentucky Historical Society marker pages (history.ky.gov/markers/...), HMdb marker pages (they
gave the marker coordinates), the Bourbon Iron Works nomination (NARA's copy on s3.amazonaws.com, NPS_KY/76000844.pdf), the Forest
Service's Clear Creek page and its Daniel Boone history (npshistory.com, chapter 20), the Kentucky Archaeological Survey, the
Bullitt County History Museum, KET, Waymarking, and abandonedonline.net for what still stands (a blog; it cites the KHS markers, and
its references to Rowe's Scioto County book look misattached). NOT checked: the aerial pin check could not run (the map servers are
refused from this machine), so every pin rests on a quoted coordinate and five are prec='area' (Estill Steam, Belmont, Hunnewell,
Mount Savage, Sandy: a community, a marker moved by the marker's own distance, or a federal place-names locale). Nothing was seen on
the ground; owners and parking are unchecked except at Clear Creek (Forest Service), Belmont (county lease) and Airdrie (KET: private).
Greenbo Lake and the Slate Furnace park hours were not checked. Brick is '?' except Bourbon and Clear Creek (stone, by the nomination
and the Forest Service history). No source read named fire brick.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Laurel Furnace | Greenup Co., KY, Cooper Road, 4 mi west of KHS marker 1019 at Oldtown (KY 1 and Laurel Creek Rd) | KHS marker 1019: Wurts brothers 1849, lower half cut from the cliff; abandonedonline says the stack stands by Cooper Road | A coordinate for the stack and the owner |
| New Hampshire Furnace | Greenup Co., KY, branch of Brushy Creek Road, 6 mi west of KHS marker 1130 (38.5977, -82.9466) | Marker: Samuel Seaton 1846, 35 ft stone stack; abandonedonline: stands, "Intact (Park)" | Which park, a coordinate |
| Boone Furnace | Carter Co., KY, 3.5 mi west of KHS marker 1013 (KY 2 at KY 1773); federal locale 38.46842, -83.12591 | Marker: Sebastian Eifort 1856, stack 44 ft 7 in, last blast 1871; abandonedonline lists it "Intact" | A source on what stands, access |
| Trigg Furnace | Trigg Co., KY, KY 274 at Trigg Furnace Rd (marker 36.8972, -87.9386) | KHS 1380: Hillman's brick and stone furnace, 1871-1878; a KYGenWeb writer believed ruins remained, abandonedonline says demolished | What is left, and where |
| Kelly's Suwanee Furnace Office | Lyon Co., KY, near Kuttawa | National Register 71000351, address restricted | A public source that says visitors may go |
| Nelson Furnace | Nelsonville, Nelson Co., KY (KHS 1113 marker 37.72888, -85.63934) | Two 40 ft pyramidal stone stacks, 1836-1874; abandonedonline lists it "Intact" | Where the stacks are, owner |
| Salt River Furnace stones | Bernheim Forest, Bullitt Co., KY | Bernheim's own page: the dismantled furnace's limestone blocks were reused in its Sunset Amphitheater and Silo Stage | Could be a curio entry at Bernheim |
| Iron Hill (Charlotte) Furnace | Carter Co., KY, Tygarts Creek 8 mi NW of Grayson | Kentucky Atlas and Gazetteer: built 1873 by the Riverton Iron and Manufacturing Company, renamed Charlotte Furnace about 1875 | Anything on remains |

## Tips
- NARA keeps Kentucky nomination PDFs at s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_KY/<ref>.pdf: the web
  fetch tool reads them (the shell gets 403), and form.py did not know this copy.
- history.ky.gov/markers/<slug> pages read well with the web fetch tool, but give no coordinates; the HMdb page for the same marker
  does. Many KHS markers stand miles from their furnace ("6 miles south"), so a marker coordinate is not a furnace coordinate.
- abandonedonline.net's "pig iron furnaces" page lists every Kentucky and Ohio furnace with intact/demolished status: a good first
  sieve, though every Kentucky page cites the same Ohio book.
