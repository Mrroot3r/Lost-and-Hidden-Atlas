# de_mcqt: Delaware: Wilmington's old halls, Brandywine-country churches and mills, Odessa, and two sweet potato houses
state: Delaware
region: de
date: 2026-12-04
places: 10
file: data_de_mcqt.py

## What this batch is
Seventh pass over Delaware (118 places before, 128 after), taken with `choose.py --thinnest`. Ten places spread over all three counties: Old Town Hall and the Old Customshouse in Wilmington; Red Clay Creek, Head of Christiana and St. John's (Springfield Crossroads) churches; Old St. Paul's in Odessa; Fairview near Odessa; the Thomas Phillips grist mill at Newark; and the Collins and Dickerson sweet potato houses in Sussex County. Sources: Park Service Register records and forms (`form.py`), Wikipedia read as raw text, and the Delaware Historical Society's page for Old Town Hall (hours). Not checked: owners, hours and parking for every place except Old Town Hall; interiors; brick colour (all `?` where a source says only "brick"). Pins were compared with the aerial; St. John's was moved onto the church. Many Register forms are photograph sheets only. Pictures: all ten have a Wikipedia article with a picture. `app_smoke.js` could not pass in this environment (it never found the "Start a field log" button on the local copy of the build), so it is not a check of this batch.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Zion A.M.E. Church | Camden, Kent (Center St., 94001388) | Register form: church with 1889-1942 period, nave, choir box, original pews, graveyard with burials from 1874 | no dated source for the building or any access page read |
| Moore House | 511 W. Mt. Vernon St., Smyrna (82001022) | Italianate/Gothic frame house of 1868-69 built by Robert Moore, form read | pin and access not checked |
| Gov. George Truitt House | near Magnolia, Kent (78000889) | Georgian, 1796, brick core with frame wing | form is photo sheets only; no owner or access page |
| Mispillion Lighthouse | Milford (86002919) | 1873 tower burned; replica at Lewes; steel tower demolished 2008 | nothing standing at the site to add |

## Tips
- The shell cannot reach many church websites; `page.py` named the web fetch tool, which an unattended run cannot use.
- `check.py` rejects tags other than the series tags: `museums` and `mills` are not allowed.
- `app_smoke.js` needs a local server on port 8772 and still timed out at the field-log button here.
