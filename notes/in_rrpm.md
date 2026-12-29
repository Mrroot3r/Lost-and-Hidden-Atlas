# in_rrpm: Indiana: Perry and Spencer Counties
state: Indiana
region: in
date: 2026-12-29
places: 22
file: data_in_rrpm.py

## What this batch is
22 places, 12 in Perry County (Cannelton, Tell City, Troy, Leopold, Rome, St. Croix, St. Mark) and 10 in Spencer (St. Meinrad, Fulda, Mariah Hill, Gentryville, Rockport, Grandview, Midway). Sources: National Register records and nominations (tools/form.py), the state survey's report pages, Saint Meinrad Archabbey's pages, the Quad Parishes' history, a shrine history for Leopold, the Forest Service. Pins were looked at on dated aerials; all sit on a roof. Not checked: anything on the ground, any interior, hours (except Monte Cassino's), whether the Myers school is still a school, the present use of the Tell City bank and Odd Fellows block. The survey reports used date from the early 1990s.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sparrow School | Perry Co. (38.07418, -86.73096) | 1893 one-room school, survey 123-235-20025 | the aerial shows only a small shed-like roof at the spot; needs a ground photo |
| Crossroads Methodist Church | Perry Co. (38.079, -86.460) | 1892 frame church, survey 123-011-15029 | the building sits off the point; needs a ground photo |
| Saint Pius Church | Troy (37.99502, -86.80410) | 1883 brick church with clock tower, survey 123-625-31015 | only the survey; a parish source |
| Franklin School, First Lutheran, Switzer House, Knights of Pythias Lodge, Post Office | Tell City | survey 123-625-34028, -34066, -35030, -35035, -36097; all roofs seen in March 2025 | plainer; ready to write from the reports |
| Mason House, James Clark House, Union Hotel | Cannelton | survey 123-095-37107, -38001, -37074; Register district | ready to write |
| Shiloh Church (1872), Fairview Church, Beeler School No. 5 | Spencer Co. | survey 147-546-45031, -30023, -35046; standing on 2025 aerials | plain; ready to write |
| Laird House, Rockport Carnegie Library | Rockport | Register district nomination | the library has a large modern addition |
| St. Paul's Church (1880), moved | Santa Claus | moved to the Santa Claus Museum and Village in 2012, delisted | its new spot was not fixed |
| Miller House (Fulda), Huffman House, Purcell stone house | Spencer Co. | survey 147-228-04023, -05005, -25062; standing | plain; private |

## Tips
- Gone at their survey points: Margaret Hutchinson School (Spencer), the Leopold hotel, the Branchville store. Little Pigeon Church is a 1948 building (too late), though the survey says 1893.
- The survey layer's points sat on the buildings. Report photos answer with fSize=N.
- tools/choose.py --claim holds one county per workspace: copy .claim aside before claiming a second.
