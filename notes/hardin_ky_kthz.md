# hardin_ky_kthz: Kentucky: Hardin County
state: Kentucky
region: ky
date: 2027-01-02
places: 19
file: data_hardin_ky_kthz.py

## What this batch is
Nineteen places in Hardin County from its National Register listings: fifteen in Elizabethtown, one in West Point, the Glendale
and Vine Grove districts and the White Mill dam. Forms were read through tools/form.py; pins were checked on the Kentucky
3-inch leaf-off aerials. Seventeen have a Commons picture (Vine Grove and White Mill have none). Not checked: anything on the
ground, owners, present use (except the Brown-Pusey House's own page, which gives no hours), whether the downtown and Glendale
lots are public, and how the First Presbyterian Church looks (its picture would not draw on the checking sheet).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Helm Place | Elizabethtown, KY (37.70894, -85.87270 or 37.71058, -85.87364) | 1830s columned brick mansion (NR 76000895, Wikipedia); 1915 picture on Commons | Two different buildings at the two points and neither matches for sure; needs a ground photo |
| Nolin Banking Company | Nolin, KY (37.56067, -85.90242) | c.1899 two-story Romanesque bank, unaltered in the 1980s (NR 88001749) | No two-story commercial building could be picked out on the aerial |
| John B. Helm, McKinney-Helm, Eliza Vertrees, Robert B. Pusey, Samuel B. Thomas, William Wilson, David L. May and two Montgomery houses; Montgomery Avenue district | Elizabethtown, KY | NR forms read; Commons has pictures of most | Nothing: the easy picks for a second batch |
| Chestnut Grove, Maple Hill, Maplehurst, Stiles McDougal House | near Glendale, KY | NR forms; roofs seen on the 2025 aerial | No picture; private farmhouses |
| Hatfield and Richardson hotels | White Mills, KY (37.5551, -86.0305) | 1907 frame hotels (NR 88001763, 88001762); roofs seen in 2025 | A look at which roof is which |
| West Point district, Kentucky and Indiana Bank, West Point Hotel, Ditto houses, Applegate-Fisher House | West Point, KY | NR forms; standing on the 2025 aerial | No pictures found |
| Hardin Springs School, Blue Ball Church, Haycraft Inn, Heller Hotel, Fort Sands, Bethlehem Academy | county | NR listings | Could not tell from the air whether the old building shows; not looked up further |
| Van Meter House, Hagan House, Richards-Hamm House | near Glendale and Elizabethtown, KY | NR forms | Nothing at the survey point on 2024 or 2025 aerials; probably gone |

## Tips
- Nearly every Elizabethtown listing has a Commons photograph by Nyttend, named after the house.
- Register forms here are one page each (1988), so all 82 fetched in one form.py run.
- The Kentucky survey points (SiteNo LIKE 'HD%') were mostly good; in downtown Elizabethtown a few were a building off. tools/geo.py street addresses helped.
- The Lincoln Heritage House burned in 2009 and was rebuilt in 2010 (News-Enterprise, 2018): set aside.
- setup.sh failed at its topo copy until PR 3730 or 3709 is merged; a patched copy outside the clone worked.
