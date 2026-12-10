# leads_yxey: Leads finished: Brooklyn, Atlanta, Baltimore, Los Angeles, Opelousas and Fairfield NY
state: California, Georgia, Louisiana, Maryland, New York
region: ca, ga, la, md, mohw, nyc
date: 2026-12-10
places: 7
file: data_leads_yxey.py

## What this batch is
A scheduled leads session: sixteen leads from `tools/leadq.py next 16`. Outcomes: 7 added, 3 on the map already, 2 gone, 1 dropped, 3 nosource, 0 later; none left untouched. Added: St. John the Baptist Church in Bedford-Stuyvesant (Patrick Keely, 1888; restored 2023), the Albemarle Theatre in Flatbush (1921, now a Kingdom Hall), the Old Federal Building in Opelousas, the old Baltimore Polytechnic building on North Avenue (now the city schools' headquarters), the Fairfield Academy and Medical College markers in Herkimer County, the 1895 Exposition steps and balustrades in Piedmont Park, and the Hotel Hayward in Los Angeles. On the map already: Bayview Cemetery at Mahone Bay, Kristiania Lutheran Church at Atwater, and Mackenzie House in Toronto (that lead asked only for hours, which were not looked up). Gone: the Crystal Palace bathhouse in Galveston (demolished November 1941, Galveston and Texas History Center) and the Fall River Electric Light Company's 1914 office building at 85 North Main Street (Lost New England: demolished after 1983; the video may have meant another of the company's buildings). Dropped: the Bowlus Mill House and Shafer's Mill, two private farmhouses in Frederick County, Maryland. Nosource: the Old Customs House at Sodus Point (no position or present state in any source read), the Northport VA hospital district (nothing on whether visitors may walk the grounds), and the Cudahy packing plant in Omaha (Wikipedia files it as a former building but says nothing of its end). Sources were read with `wiki_raw.py`, `page.py`, `form.py` and web searches: Wikipedia, the Park Service's Register records, HMdb, the Tablet, Brownstoner, Bedford + Bowery, Cinema Treasures, the Historic Districts Council, the City of Opelousas walking tour, the Federal Judicial Center and the Piedmont Park Conservancy. Not checked: anything on the ground, parking, the parish's own Mass times, what the Opelousas building and the Hotel Hayward are used for today, whether any Fairfield Academy building survives, and the colour of the Albemarle's brick (the Historic Districts Council says red; Commons photographs look tan, so it is left '?'). Red brick for Opelousas comes from a Commons photograph. The Albemarle's address differs between sources (973 Flatbush Avenue at Cinema Treasures, the geocoder and Commons; 1027 at the Historic Districts Council, which is the Kings Theatre's number). Hesitations: the Fairfield Academy entry is a marker site (`st='marker'`, `conf='mixed'`) because no source says what of the campus is left; the Fall River lead was closed as gone although the video's building is not certainly the office building; Northport could become a place if a VA page says visitors may walk the grounds.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Northport Veterans Administration Hospital Historic District | East Northport, NY (79 Middleville Road) | Register 12000312: 27 contributing buildings, Colonial and Classical Revival, 1931 and 1937 | Whether visitors may walk the grounds or what can be seen from a public road |
| Old Customs House | Sodus Point, NY (Sentell Street) | Register 80002787 and Wikipedia: 1874 Italianate brick bank, customs house 1885 to 1968 | Its position on Sentell Street and whether it still stands |

## Tips
- `photo_find.py look` on five places ran past ten minutes with no Commons login; running it in the background with `nohup` and two or three places at a time worked.
- `tools/leadq.py`, `built.py`, `facts.py` and `photo_find.py` each chose their own four letters for their files (lead_yxey, built_bpga, facts_hfcx, pics_zqfy); harmless, but it surprised me.
