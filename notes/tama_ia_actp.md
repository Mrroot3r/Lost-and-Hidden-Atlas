# tama_ia_actp: Iowa: Tama County
state: Iowa
region: ia
date: 2027-01-01
places: 17
file: data_tama_ia_actp.py

## What this batch is
Tama County's first full batch. Eight places come from National Register records and nominations, the rest from the
county travel guide, the 2017 Czech Trail brochure, local newspaper histories, the Iowa site inventory and the federal
bridge inventory. Eight places have a Commons picture. Every pin was looked at on a 2024 or 2025 aerial. Not checked:
anything on the ground, present hours except where an entry gives them with their year, parking beyond street parking,
and who owns the two closed truss bridges beyond their being county road bridges.

## Leads
Places you read about and could not finish.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| First United Brethren Church (later Methodist) | Toledo, IA (41.99579, -92.57662) | Register 100000969: 1946, Streamlined Classical, wing of 1959. Left out as later than 1945 | A decision that it belongs behind the "outside the rule" switch |
| Pleasant Grove School | east of Chelsea, IA (41.90562, -92.32245) | Site inventory: wooden school, 1872; a small gabled building shows on the 2025 aerial | A second source and a picture |
| Bohemian Village museum and two-cell jail | 227 Main St, Clutier, IA | County guide and Czech Trail brochure | Where the buildings stand: none shows at the address point |
| Wolf Creek truss bridge (1895) | near Gladbrook, IA (42.18176, -92.68928) | Federal bridge inventory: closed, 36 m; deck partly shows under trees | A leaf-off picture that shows the truss |
| Salt Creek truss bridge (1907) | near Clutier, IA (42.05325, -92.37651) | Federal bridge inventory: closed, 30 m | A picture that shows it |
| Masonic Temple, Gladbrook | 410 2nd St, Gladbrook, IA (42.18756, -92.71524) | Site inventory: brick, 1910 | A source about it |
| Downs House and a stone house | 301 E 8th St and 501 Siegel St, Tama, IA | Site inventory: brick 1850 and stone 1852, years doubtful | Any source that confirms the age |

## Tips
- Only 8 Register gaps here (form.py reads them), so the county travel guide PDF carried the rest: page.py --all -n 60000
  on the tamacounty.iowa.gov "tama_county_travel_guide" file. tamacountyiowa.org answered 403 and was left alone.
- Gone or not there: Chambers Ford Bridge (replaced 2017). No building or bridge showed at the survey points for the
  Garwin Savoy Theatre, the Tama junction tower or the Salt Creek bridge at Elberon (#317430).
- The North Tama Telegraph's building histories (George Kadrmas) and the Tama-Toledo News Chronicle read with page.py.
