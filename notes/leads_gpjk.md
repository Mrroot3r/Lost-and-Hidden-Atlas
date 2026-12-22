# leads_gpjk: Leads settled: a Trumbauer hotel, a Hollywood movie palace, a 1704 stone house and a village green
state: California, Florida, New York, Pennsylvania
region: ca, cny, fl, pae
date: 2026-12-22
places: 6
file: data_leads_gpjk.py

## What this batch is
A leads run from the queue (`leadq.py next 16`). All 16 handed out were settled or deferred: 6 added, 2 onmap, 3 gone, 3 nosource, 2 later, 0 not reached.

Added: the St. James Hotel (Walnut Square Apartments), Philadelphia (Wikipedia and the National Register record; Trumbauer, 1901 and 1904); the Warner Hollywood / Hollywood Pacific Theatre, Los Angeles (Wikipedia; opened April 26, 1928, empty since 2013 by Wikipedia's account, not checked on the ground); Vernon Center green, New York, as a town entry (Wikipedia and the Register record; the churches' dates were not found); the Dial-Goza House, Madison, Florida (the 1995 Florida historical marker's text, read on markers.flheritage.com and the UNF digital commons); the William Brinton 1704 House, Chadds Ford (Wikipedia, and hours and admission from the museum's own site, brintonfamily.org); the Clyde Iron Works marker, Clyde, New York (the Pomeroy marker's text on HMdb). Red brick is '?' for all but the Brinton house (stone, 'no'): no picture was looked at for brick. Not checked: interiors, current owners of the private buildings, whether any iron-works building stands at Clyde.

Onmap: St. Joseph's Academy, Portland, Maine; The Ambassador, Indianapolis. Gone: the R. J. Reynolds house, Winston-Salem (Wikipedia's list of Barber's works: demolished, no year); Fort William, St. John's (demolished 1881, plaque only); the Southern Exposition, Louisville (buildings razed after 1887). Nosource: the Jackson County sheriff's residence, Jackson, Michigan (no building could be identified); the Quaker Oats mill, Cedar Rapids (a working plant, nothing dates what stands); the old St. Elizabeth Hospital, Lafayette, Indiana (the 1922 nursing-school building was demolished after 2019; nothing says whether an 1800s part stands). Later: Rittenhouse Plaza, Philadelphia (SAH Archipedia, connection reset); the Vacuum Oil warehouse, Rochester (the city's PDFs answered 403).

Hesitations: the Dial-Goza pin is `area`: Wikipedia's point and the geocoder's street point are 190 m apart and the aerial does not show which house it is. The Brinton pin is Wikipedia's, on trees just north of the buildings. The Clyde Iron Works is a marker entry only; it could be dropped if a reviewer thinks a marker with nothing known standing is too thin.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. James-Belgravia Historic District | Louisville, KY (38.23033, -85.76264) | Site of the Southern Exposition 1883-1887; St. James and Belgravia Courts laid out after the fair's buildings were razed (Wikipedia) | A town entry: the Register form and the courts' dates |

## Tips
- archipediavm.upress.virginia.edu (SAH Archipedia's other address) resets the connection from the shell, like sah-archipedia.org.
- cityofrochester.gov PDFs answer 403 to page.py.
- photo_find.py look on one place takes over two minutes when Commons is slow: start it in the background.
