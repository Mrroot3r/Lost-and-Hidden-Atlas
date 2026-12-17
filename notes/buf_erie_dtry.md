# buf_erie_dtry: Erie County towns outside Buffalo, New York
state: New York
region: wny
date: 2026-12-17
places: 15
file: data_buf_erie_dtry.py

## What this batch is
Fifteen National Register places in Erie County outside the city of Buffalo, none of them on the Atlas before: the sixteen-sided Gamel barn (North Collins), the Rich-Twinn octagon house (Akron), a house of the Community of True Inspiration (the Ebenezer society that went on to found the Amana Colonies; West Seneca), Millard Fillmore's 1826 house (East Aurora), the Buffalo, Rochester and Pittsburgh stations at Orchard Park and Springville, the 1828-1830 Sardinia meeting house and the Rider-Hopkins farm with Harold Olmsted's camp (Sardinia), the Garrison (War of 1812) Cemetery (Cheektowaga), the 1834 Mennonite meeting house and the St. Mary of the Angels motherhouse (Amherst/Williamsville), the Spaulding-Sidway boathouse (Grand Island), District School No. 6 (Lancaster), the Pioneer Cemetery with Asa Ames's grave (Evans) and Baker Memorial church with its Tiffany windows (East Aurora). Sources: Wikipedia through wiki_raw.py; the Park Service records through form.py (only two forms had text: 13000447 and 74001235; the rest are placeholders and New York's own copies of older forms are not reachable); and, with the web fetch tool, the Newstead, West Seneca and Lancaster historical societies' pages, warof1812cemetery.com, olmstedcamp.com, Baker Memorial's history page, HMdb markers 74884, 75199 and 81521, Clio (Sardinia, Springville), Buffalo Magazine (the barn), Buffalo Rising and Buffalo Tales (Orchard Park depot), Buffalo Architecture and History (the Mennonite meeting house, Baker Memorial), Preservation Ready (Villa Maria) and the St. Mary's Commons history page. Every pin was looked at on the New York leaf-off aerial; two were moved (the barn, Baker Memorial). Not checked: the Fillmore House's hours (the Aurora Historical Society's site would not open), the Orchard Park depot's regular hours, Baker Memorial's service times, what the Springville station is used for now, who owns the Olmsted camp now, whether the 1898 gateway at the Garrison Cemetery still stands, and the wall material of the octagon house, the Lancaster schoolhouse and the Mennonite meeting house (brick is '?').

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Villa Maria Motherhouse Complex (NR 06000571) | 600 Doat Street, Cheektowaga | 1927 three-part Gothic Revival motherhouse, school and chapels of the Felician Sisters (Register: Sandel and Strong, Joseph Fronczak); academy closed 2006; part turned to housing (Preservation Ready, Wikipedia) | A clear dated source on what is used for what now, and the chapels' access |
| J. Eshelman and Company Store (NR 82003356) | 6000 Goodrich Road, Clarence Center | 1872 Italianate store (Register record only) | Any description or present use |
| Johnson-Jolls Complex (NR 80002611) | S-4287 South Buffalo Street, Orchard Park | 1869 Italianate brick house of Ambrose Johnson, then Dr. Willard B. Jolls (Wikipedia) | Anything beyond an ordinary house; present use |
| First Church of Evans Complex (NR 06000257) | 7431 Erie Road, Derby | 1915 Colonial Revival church by Mann and Cook, cemetery older than the 1818 congregation, manse, Ingersoll barn clubhouse (Wikipedia) | A second source and service times |
| Bruce-Briggs Brick Block and Liebler-Rohl Gasoline Station (NR 99001409, 99001411) | 5481-5485 and 5500 Broadway, Lancaster | 1855 Greek Revival/Italianate block; 1935 Tudor Revival station by John T. Rademacher (Register records) | Any description; the Lancaster forms are not readable here |
| St. Matthias Episcopal Church Complex (NR 100004735) | East Aurora | 1928 English Gothic Revival church (Register list) | form.py gave nothing in time; no Wikipedia article |

## Tips
- The shell here could not connect to buffaloah.com, interment.net, aurorahistoricalsociety.com, orchardparkvillageny.gov, livingplaces.com or parks.ny.gov; the web fetch tool read buffaloah.com and orchardparkvillageny.gov. interment.net's copy of the Garrison Cemetery nomination (nrhp-application.pdf) failed in the web fetch tool as well.
- For Erie County listings before about 2010 the Park Service form is a placeholder; the Historical Marker Database (marker text and position) and the local historical societies' own pages carried most of the facts. HMdb's position put both cemetery pins on the graves.
- The Gamel barn's address point lands on the farmhouse; the sixteen-sided roof is about 150 m north-west and plain on the leaf-off aerial.
