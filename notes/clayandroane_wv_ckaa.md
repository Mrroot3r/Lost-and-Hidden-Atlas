# clayandroane_wv_ckaa: West Virginia: Clay and Roane County
state: West Virginia
region: wv
date: 2026-12-29
places: 25
file: data_clayandroane_wv_ckaa.py

## What this batch is
Clay and Roane counties together: 17 places in Roane, 8 in Clay. Sources: all 878 state historic property survey forms
for the two counties (downloaded and read, typed or by text recognition), four National Register nominations from the
Park Service, the state's copies of the McWhorter House and Spencer district nominations, and Wikipedia. Pins were moved
onto roofs on the state leaf-off imagery, with 2025 aerials for what still stands. Only the Robey Theatre has a picture.
NOT checked: anything on the ground, interiors, private owners, and theatre showtimes. The survey forms are mostly from
1993 to 2022, so a building's condition may have changed. The Round Knob Run church showed only on the leaf-off image
(date unknown) and is marked unconfirmed.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Camp Creek stone arch culvert, Coal and Coke Railroad | Clay County, WV (38.49105, -81.21729) | Survey form CY-0188, with a photo of a large cut stone arch | Not visible on any aerial; needs LiDAR or a visit |
| Coal and Coke Railroad culverts and bridge piers, Hartland to Falling Rock | Clay County, WV | Survey forms CY-0001 to CY-0018 (1994 photos) | Positions checked against the ground |
| O'Brien log house, about 1870 | Enoch, WV (38.44037, -80.92102) | Survey form CY-0026 (1993) with photo | Could not tell on aerials that the log house still stands |
| Log house of 1850 | Route 38/6, Doddtown, WV (38.57427, -81.43201) | Survey form RO-0306 (about 2011) with photo; a roof shows in 2025 | Private house; left for a second batch |
| Old concrete school, about 1940, abandoned | Roane County, WV (38.57948, -81.30193) | Survey form RO-0245 with photo | Hidden by trees on aerials |
| St. John's United Methodist Church, T.R. Simmons House, H.H. Robey House | Church Street, Spencer, WV | Survey forms RO-0464 to RO-0467 and the district nomination | Left for a second batch |
| Spencer downtown blocks (Biddle bank, post office of 1937 and others) | Spencer, WV | 2025 district nomination, about 80 resources | Left for a second batch |

## Tips
- Gone or replaced, do not add: Queen Shoals and Camp Creek truss bridges, Wellington Double Arch, Looneyville Arch,
  118 Reynolds Street in Spencer, the stores of survey forms RO-0150 and RO-0155.
- tools/choose.py will not claim a county by name when the Register has no listing missing there (Clay); the claim line
  was written to the claims branch by hand in the same format.
- The state's leaf-off imagery (services.wvgis.wvu.edu, wv_imagery_WVGISTC_leaf_off_mosaic) finds roofs the Esri aerial hides.
