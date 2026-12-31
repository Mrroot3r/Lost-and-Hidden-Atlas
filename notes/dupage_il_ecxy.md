# dupage_il_ecxy: Illinois: DuPage County
state: Illinois
region: il
date: 2026-12-31
places: 26
file: data_dupage_il_ecxy.py

## What this batch is
The first batch from this project in DuPage County: mills, a windmill, mansions, stations of the Chicago, Aurora and Elgin line, country schools, churches, libraries, theatres and houses. Most facts are from the Register nominations (state copies by tools/form.py with tesseract, Park Service copies where they have text); the rest from the pages linked on each place. Every pin was looked at on March 2026 imagery. NOT checked: nothing on the ground; opening times left as '?' where no page read gave them (Villa Avenue museum, West Chicago City Museum, Naper Settlement, Gregg House, Peck Homestead); ownership of McAuley, Churchville and Big Woods schools. No picture for Trinity church, McAuley school, the Theosophical headquarters, the Peck Homestead or the Bloomingdale school. The only windmill picture is an old view.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| William Whitney House | 142 E. First St, Hinsdale (41.80136, -87.92518) | Register 89001731, built about 1869 to 1873 | The March 2026 aerial shows a building site around it: find out whether it stands |
| Frederick Graue House | York Road, Oak Brook (41.81999, -87.92765) | 1850s house beside Graue Mill, mapped as restored | A page of the Forest Preserve about the house |
| Century Memorial Chapel | Naper Settlement (41.76951, -88.15251) | State survey: 1864, moved to the museum village | Naper Settlement answers 403 from the cloud |
| SS Peter and Paul church | Naperville (41.77528, -88.14467) | State survey: 1927 | A source with the history |
| Itasca depot museum | 101 N Catalpa Ave, Itasca (41.97111, -88.01955) | Stands; museum | A source that opens (the park district page reset the connection) |
| Hinsdale houses (Childs, Bassett, Coffeen), Elmhurst houses (Sloane, Pentecost, Robinwood, Henderson), Immanuel church | see tools/gaps.py | Nominations read by form.py, all seem to stand | Not written up: enough for one batch |
| Elmhurst quarry, Wayne and Naperville historic districts, Lake Ellyn boat house | DuPage | Listings and survey records | Not looked into |

## Tips
- tools/standing.py gets March 2026 Nearmap for the whole county; Register points are often a few hundred metres off (Villa Avenue station, McAuley school, the Baker house), so geocode the address.
- vphistoricalsociety.com now serves a casino page: do not link it. westchicago.org and napersettlement.org answer 403.
- An apt-get update is needed before tesseract-ocr will install.
- A DuPage second batch is worth it: about 25 Register listings are left.
