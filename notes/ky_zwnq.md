# ky_zwnq: Kentucky: Jessamine County
state: Kentucky
region: ky
date: 2027-01-02
places: 22
file: data_ky_zwnq.py

## What this batch is
Twenty-two places in Nicholasville, Wilmore, Keene and the country between, mostly from the county's 70 National Register
listings the Atlas did not have. The 1977 and 1982 county survey forms are scans with no usable text: their first pages were
read as pictures, several to a sheet. The bridge and St. Luke nominations came from heritage.ky.gov, the Glass Mill story from
an article by the author of its listing. Pins were looked at on Kentucky's leaf-off imagery, dated satellite pictures and
pincheck.py. Ten places have a Commons picture. NOT checked: anything on the ground, service or opening times, owners,
parking, whether most houses can really be seen from the road today (that rests on the 1977 and 1982 forms), and whether
Providence Church and Butler's Tavern are in the same use now. Two pins are less sure than the rest: Butler's Tavern (long
roofline, which part is the tavern not settled) and the Chaumiere (small roof under trees).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Jessamine County Jail | 200 South Main, Nicholasville (37.87926, -84.57326) | Mid-1800s brick, two stories (1977 district form) | A picture or source showing the old jail still stands under that white roof |
| E. R. Sparks Building and Court Row | 103 North Main, Nicholasville | 1881, three stories, carved stone trim (district form) | A second batch; Commons has Main Street pictures |
| Sunnyside, Sandy Bluff, John Harvey Scott House | US 27, Shun Pike, south of Nicholasville | 1815 to 1840 brick houses, all seen standing | A second batch (county survey forms read) |
| Stone House on Brooklyn Hill | near Wilmore | Early 1800s dry stone, neglected in 1982 | No building at the point on 2023 and leaf-off pictures |
| Scott House (Stoney Lonesome) | near US 27 south | About 1785-90 stone, poor in 1982 | No building found at the survey point |
| Shady Grove, Joseph Chrisman House | US 27 north of Nicholasville | Listed brick houses | Nothing matching at Shady Grove's point; Chrisman's ground looks cleared |
| Wilmore's four districts, Canewood Farm, Lewis Y. Martin House, Payne-Saunders House, Kentucky River Lock 8 | county | Listed or surveyed | Not read |
| About 40 more listed houses | county | Forms downloadable with form.py | Not read or not picked |

## Tips
- The county forms here are typed or handwritten scans: render page 1 with pdftoppm at 70 dpi and read six to a sheet.
- The survey points (SiteNo LIKE 'JS%', towns JSN and JSW) were better than the Register's; Keene Springs Hotel's Register point is 1 km off.
- Newer listings with no Park Service form are at heritage.ky.gov/historic-places/national-register/Documents/<County>_<Name>.pdf.
