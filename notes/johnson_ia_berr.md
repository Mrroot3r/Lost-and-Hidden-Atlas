# johnson_ia_berr: Iowa: Johnson County
state: Iowa
region: ia
date: 2026-12-31
places: 20
file: data_johnson_ia_berr.py

## What this batch is
Twenty National Register listings in Johnson County (Iowa City, Coralville, Solon, Sutliff, Oxford, Amish), chosen after looking
at the listing pictures. Read with tools/form.py (nominations), Wikipedia, and a few pages of whoever runs a place. Every point was
looked at on a dated aerial. All 20 have a picture. Not checked: nothing was seen on the ground; most interiors; owners of the
private houses; hours of the Coralville schoolhouse (the historical society's site answers 403, so it was left alone) and of the
Macbride Hall museum; parking except at Sutliff Bridge; what the Rock Island depot is used for today.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Settlers' Association cabins | City Park, Iowa City (41.67115, -91.54215) | Listed log cabins (13000429) | Whether any is an original cabin or a rebuilt copy |
| St. Mary's Church; Englert Theatre; Jefferson Hotel row; Old Post Office; Trinity Church; Congregational Church | downtown Iowa City | Listed, standing, pictures on Commons | A second batch; all have nominations |
| Longfellow, Summit Street, College Green, Jefferson Street, Gilbert-Linn districts | Iowa City | Listed districts | A second batch |
| Buresh Farm; McCollister Farmstead; Secrest and polygonal barns | rural | Listed | A look at what stands |

## Tips
- Iowa City downtown: the Register map points can be hundreds of metres off (College Block 500 m); OpenStreetMap named buildings fix it.
- Miller Round Barn, St. John's Lutheran (Kalona) and Van Patten House are gone (set aside in skip_berr.py).
- tools/gaps.py leaves out Stone Academy because it is already on; the Wikipedia county list does not, so grep the id first.
