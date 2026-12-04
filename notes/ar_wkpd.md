# ar_wkpd: Arkansas: Conway County
state: Arkansas
region: ar
date: 2026-12-04
places: 13
file: data_ar_wkpd.py

## What this batch is
Thirteen National Register listings in Conway County, Arkansas (Morrilton, Plumerville, Petit Jean Mountain and State Park, Mallettown, Springfield), the thinnest state when the session began (118 places). Claimed with `choose.py --thinnest`; the county was the one the tool drew. Every fact comes from the Park Service record and nomination form read with `tools/form.py`; no page of whoever runs a place was opened, so opening times, owners now and present use are marked not checked, and nothing was seen on the ground. All pins are the Register list points, checked on the aerial (the Burrow-Cox and Moose houses fall among trees and are marked as the site). Pictures were chosen from the Commons candidates' captions and distances (each named the place, within 60 m of the pin) without opening every sheet; none was found for St. Anthony's Hospital.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sims Hotel | Plumerville, AR (35.15804, -92.64267) | Register 75000379 | The form had no text layer; not read |
| Cove Creek Bridge | Martinville, AR (35.32319, -92.48577) | Register 04000499 | Form had no text layer; not read |
| Petit Jean State Park CCC works (Office Headquarters, Water Treatment Building, Culvert No. 1, Blue Hole Road and Cedar Falls Trail districts) | Petit Jean State Park, AR | Register 92000513 to 92000520 | Only the two bridges were written up; the headquarters is a private residence |
| Chapel of the Transfiguration | Morrilton, AR (35.12811, -92.85548) | Register 100007356 | No record readable |
| Plumerville School Building, Menifee High School Gymnasium, Cleveland School cafeteria | Conway County, AR | Register 92001193, 02000601, 92001194 | Not read |
| Coverage left in Conway County | Morrilton | Wood House 02000604, Arkansas Christian College Administration Building 13001101, Community Mausoleum 100004436, Museum of Automobiles 100003990 | Forms fetched (research/forms) but not written up |

## Tips
- Conway County's forms all had text layers, except Sims Hotel and Cove Creek Bridge; `grep -o -E "STATEMENT OF SIGNIFICANCE.{0,1800}"` on the flattened text gave the story in one call for 1970s forms, but later forms use "Summary" instead.
- `publish.sh` stopped once because main had moved while the session worked; `resync.sh` kept the data and pics files, and the batch time had to be taken again.
