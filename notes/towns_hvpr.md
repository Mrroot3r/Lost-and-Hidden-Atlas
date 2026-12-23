# towns_hvpr: Rhode Island town centres: Little Compton, Kingston, Wyoming and Hopkinton City
state: Rhode Island
region: ribay, risouth
date: 2026-12-23
places: 4
file: data_towns_hvpr.py

## What this batch is
Four town centres in Rhode Island, from the National Register districts the Atlas lacked (`gaps.py ri --districts 12` showed 12 of 108): Little Compton Common (ribay), Kingston Village, Wyoming Village and Hopkinton City (risouth). Each is one `town` entry written from the Register nomination form read with `tools/form.py` (the Park Service form; the 1970s forms are scans with OCR errors, so a few dates were read against Wikipedia or left as "the 1870s"), and the Wikipedia article for the place read with `wiki_raw.py`. Where the form and Wikipedia differ the text says so (Kingston's rename in 1825 or 1826; the Little Compton Methodist meeting house built 1824 or in the 1820s, moved 1839). Pins were looked at on the March 2026 aerial and moved with `pix.py`; the Wyoming record coordinate fell in the reservoir and was moved about 100 m to the Routes 3 and 138 crossing. Not checked: hours of any museum, library, town hall, store, post office or the Heritage Playhouse (a church theatre when the 1974 form was written); what condition the 1974 buildings are in now; whether the Wyoming Fishing Area still allows access; Wyoming and Hopkinton City have no mapped parking, Kingston's nearby lot could not be confirmed as public, and only the Little Compton lot is given as `th`. Brick is `?` everywhere: the forms name brick only for the 1929 Brownell Library, with no colour. Set aside: Slatersville (73000002) already on the Atlas as slatersville-mill-village; Westerly Main Street (78000021), nineteen houses and a church on one street.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hopkins Hollow Village (09001290) | Coventry and West Greenwich, RI (41.67126, -71.72578) | Register district of 57 buildings, colonial and Federal, with a Greek Revival church of about 1850 beside its cemetery (Wikipedia, 2010 listing) | The 2010 form is nearly 200,000 characters and was not read in this run |
| Limerock Village (74000052) | Lincoln, RI (41.92791, -71.45560) | Register district of 21 buildings; form fetched but not read | A read of the form and a second source |
| Hope Valley (district of 134 buildings) | Hopkinton and Richmond, RI (41.5073, -71.71625) | Listed by start.py as an old town centre with no Atlas place | Its Register form and a second source |

## Tips
- The Register forms of 1974 are OCR scans: read the whole text, not only the description, and treat a lone digit like "187L" as unread rather than guessing.
- `parking.py` mapped no lot near Hopkinton City or Wyoming and the lots near Kingston sit by houses; for a village crossroads it is fine to give roadside parking and no `th`.
