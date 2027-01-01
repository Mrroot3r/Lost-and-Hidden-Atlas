# hamblen_tn_zsmd: Tennessee: Hamblen County
state: Tennessee
region: tn
date: 2027-01-01
places: 20
file: data_hamblen_tn_zsmd.py

## What this batch is
Twenty places in Morristown, Russellville, Talbott, Lowland and White Pine: 11 National Register listings (forms read
with tools/form.py, and the state's nominations for Southern Bell and the Riggs House), then places from the Tennessee
Historical Commission survey layer, HMdb markers, the Morristown Main Street district form, a church history page and
county tourism pages. Pins were set on TDOT's leaf-off aerial. Not checked: anything on the ground; who owns the old
post office, the old county hospital and the bank building today; whether the Bethel, Centenary, First United Methodist
and St. Paul churches can be visited inside; the Longstreet museum's days and times (the county page gives April to
November only); Hayslope since the 2024 news item. Pictures: 13 of 20 (Hayslope, the bank and the water works had none
that fit; Barton Springs, Riggs, Leeper, the tannery and the old hospital were not searched, because Commons began
refusing preview pictures).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Bent Creek Church | Whitesburg, TN (36.27258, -83.13867) | State survey HB-1225: brick, two stories, dated 1820; HMdb 22677 gives the 1785 congregation | A second source for the date and a picture showing the building is the old one |
| Dougherty Home tavern | Russellville, TN (36.27058, -83.19914) | State survey HB-1284: log tavern of 1799; a house shows on the 2022 aerial there | A source that says the house there is still the old one |
| Panther Springs Church | Talbott, TN (36.18640, -83.37841) | State survey HB-767: frame Gothic Revival church of 1909 with a bracketed tower | A picture or a newer source; the aerial does not show a tower |
| Old City National Bank | Morristown, TN, 200 W Main St | District form: c. 1880 with a third story c. 1915, corner entry under a stone arch | The exact building on the aerial |
| Shields Ferry Bridge | Nolichucky River, Hale Rd (36.13001, -83.22145) | State survey HB-1092: four-span truss of 1917 | Nothing is at the survey point on the aerial; probably replaced |

## Tips
- tools/ortho.py has no Tennessee layer: TDOT's export (tnmap.tn.gov .../BASEMAPS/IMAGERY_WEB_MERCATOR/MapServer/export) with ortho.export draws it.
- form.py warned of removal on 96000384, 13000948 and 07000174 from blank checkboxes; 83003036 was a real removal.
- longstreetmuseum.com is now a gambling spam page: do not link it.
