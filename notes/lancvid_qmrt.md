# lancvid_qmrt: Pennsylvania: Lancaster, buildings named in a video
state: Pennsylvania
region: pae
date: 2026-11-28
places: 14
file: data_lancvid_qmrt.py

## What this batch is
Fourteen standing buildings in the city of Lancaster, Pennsylvania, taken from the names in one video about the city's old buildings (the record is `source/videos/20250124_MOCQQfpoAzA.md`; the video was only a tip). Downtown: Central Market, the county courthouse, the Griest Building, the Fulton Opera House, the old post office that is now City Hall, the Soldiers and Sailors Monument, and the First Reformed, Holy Trinity Lutheran and St. James' Episcopal churches. Further out: the county prison, the Thaddeus Stevens college, Old Main at Franklin & Marshall, Lark Hall at the theological seminary and the Hamilton Watch works. Facts come from SAH Archipedia (Buildings of Pennsylvania, entries PA-02-LA5 to LA25, read with `page.py --all`), Wikipedia and the National Register record for Central Market; the Pennsylvania Register forms were not digitized on NPGallery. Hours are from Central Market's and Holy Trinity's own pages; the Fulton's opening times, and service times for First Reformed and St. James', were not found. Pins are OpenStreetMap buildings or address points, every one looked at on the state leaf-off aerial. Red brick is set only where a Commons picture showed it (the three churches); the rest are '?'. Interiors and access on the ground were not checked. Two sources disagree on the dates of the courthouse and the prison, and both versions are given.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hamilton Club | 106 E. Orange St., Lancaster, PA (40.03964, -76.30373, OpenStreetMap) | SAH Archipedia PA-02-LA19: a Richardsonian Romanesque house of 1891-92 by James H. Warner, the club's since 1911 | Not written up for want of time; probably what the video called the "Hamilton Theater" |
| St. Mary's, St. Anthony's, St. John's Lutheran | Lancaster, PA | Named in the video only | A source and a pin for each |
| Greenwood Cemetery | Lancaster, PA | Named in the video only | A source and who runs it |
| Southern Market | S. Queen St., Lancaster, PA | SAH Archipedia PA-02-LA13; Register 86003090 | Not read |

## Tips
- SAH Archipedia's Lancaster entries run `https://sah-archipedia.org/buildings/PA-02-LA1` to about LA32; LA5 to LA25 are the city itself. Listing their titles first took one loop of `page.py --all -n 300` and gave most of a downtown in a minute.
- `geo.py` turned North into South for several Lancaster addresses (8 N Queen St came back as 8 S Queen St); the full spelling "North Duke Street" matched correctly. Compare with OpenStreetMap (`nom.py`) before trusting a downtown point.
- firstreformed.org now shows an unrelated gambling site; do not link it. stjameslancaster.org does not resolve from here.
- Wikipedia's search API answered 429 after about a dozen quick questions: pause between them.
