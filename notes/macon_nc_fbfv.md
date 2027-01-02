# macon_nc_fbfv: North Carolina: Macon County
state: North Carolina
region: nc
date: 2027-01-02
places: 22
file: data_macon_nc_fbfv.py

## What this batch is
22 old places in Macon County: Franklin, Highlands, Cowee, Otto, Burningtown and the Nantahala side. Read from the National
Register nominations at files.nc.gov (Skyline Lodge at hpo.nc.gov), the state architectural survey layer, the state survey
report on Mount Sinai Church, a parish history page, the Historical Marker Database and a Cowee visitor guide. Pins are the
survey points, checked on dated aerials. 16 places have a Commons picture. Not checked: interiors, church service times,
today's use of the hotels and of Franklin Terrace, whether the private houses can be seen from the road, and the Cowee
School center's opening hours (its site answered "too many requests"). Wayah Bald Fire Tower was already on the Atlas.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Cabin Ben | Highlands, NC (35.06393, -83.20979) | 1932 log cottage by Joe Webb (National Register MA0556) | Not visible on the aerial under trees; private |
| Baldwin-Coker Cottage | Highlands, NC (35.05549, -83.18619) | 1925 rustic summer cottage by architect James J. Baldwin (MA0508) | Pin not checked; private |
| Elizabeth Wright Prince House | Highlands, NC (35.05548, -83.19717) | 1877 house enlarged 1935 into a boarding house (MA0541) | Plain; no picture looked for |
| Playmore-Bowery Road, Satulah Mountain and Highlands North districts | Highlands, NC | Summer cottages listed as districts (MA0539, MA0011, MA0554) | Single buildings not picked out |
| Wesser Bald Lookout Tower | NC (35.277, -83.5773) | In the state lookout tower report (hpo.nc.gov/pdfs/er-06-0225/open) | Its section was not read |
| Snow Hill Methodist Church | Cowee, NC (35.2651, -83.4095) | Brick church with a 1920s cornerstone, Commons pictures by w_lemay | District entry not read |
| Macon County Jail (former) | Franklin, NC, 25 Phillips St | State survey MA0518, no date | No source for its date |
| Highlands Masonic Lodge, Hudson Library, old jail | Highlands, NC | State survey MA0732, MA0729, MA0739, no dates | No source read |

## Tips
- Macon's nominations all download by shell at files.nc.gov/ncdcr/nr/MA####.pdf with a text layer; the survey's LinkPath gives each address. Skyline Lodge (MA0808) answers only at www.hpo.nc.gov/nr-nominations/ma0808/open.
- Commons (Harrison Keely 2024, Warren LeMay 2019) covers most listed buildings; Cowee School photos are found only by exact title ("Cowee School, Cowee").
- The Highlands Playhouse (old school auditorium) was reported being demolished; it was left out.
- start.py's 15 km circle from Franklin does not show the places already on in the Nantahala mountains (Wayah Bald); run the dupes check early.
