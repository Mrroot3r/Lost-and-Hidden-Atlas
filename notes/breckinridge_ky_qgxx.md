# breckinridge_ky_qgxx: Kentucky: Breckinridge County
state: Kentucky
region: ky
date: 2027-01-02
places: 18
file: data_breckinridge_ky_qgxx.py

## What this batch is
18 places in Breckinridge County, Kentucky: Holt House at Addison, six places at Falls of Rough, six in and near Cloverport, four in Irvington and two in Hardinsburg. Sources: National Register forms read with tools/form.py (including the 1983 Cloverport photo file), HistoricBridges, BridgeLookup and HMdb. Kentucky's open survey was used only to find places and help set pins. Pins were set on Kentucky's 3-inch leaf-off aerial (2022 to 2024) and drawn with tools/pincheck.py.
The grist mill, the Willis Green house and the wool carding mill (named in the mill's text) are on the Grayson County side of the Rough River. They are part of the Falls of Rough listing, so they are here: a Grayson County batch should skip them.
Not checked: nothing was seen on the ground; who owns the Falls of Rough buildings now; hours for the Holt House and the post office; parking (no th= points). No pictures: Wikimedia refused, so the pictures job can try them later. LiDAR tiles failed to download for seven pins, none of which rests on LiDAR.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Oglesby-Conrad House | near Cloverport, KY | Register listing 83002591 | No house visible at the Register or survey points |
| Addison Lock and Dam 45 power house | Addison, KY (37.91661, -86.56378) | A building stands there on the aerial | A source |
| Old Breckinridge Savings Bank | Cloverport, KY (about 37.8374, -86.6313, unconfirmed) | Two-story columned porch; in the 1983 photo file | Confirm the building and its pin |
| Arched-porch house on Huston Street and sandstone house at its west end | Cloverport, KY | In the 1983 photo file 83002589 | Locations |
| Falls of Rough store row | Falls of Rough, KY | On the 1977 site plan | Gone or overgrown on the aerial |
| Shrewsbury School | Breckinridge County | State survey only | A source and a clear view |
| Lightfoot House and Old Taylor Homestead | Breckinridge County | State survey only | A source |
| Bewleyville Baptist Church | Bewleyville, KY | Named only | A source with dates |
| Stephensport and its Baptist church | Stephensport, KY | River town, fires 1912 and 1927, flood 1937 | Anything old that a source describes |
| Mount Merino church and seminary site | Breckinridge County | Mentioned only | Location and what is left |
| Tar Springs resort | Breckinridge County | Historical marker only | Location |
| Sinking Creek bridge, county road 1109 | Breckinridge County | Listed as a bridge | None visible on the aerial |

## Tips
- Kentucky's 3-inch leaf-off imagery (kyraster.ky.gov, Ky_KYAPED_Phase3_3IN_WGS84WM, exportImage) shows roofs and bridge spans that leaf-on aerials hide.
- form.py caches Register photo PDFs in research/forms; render them with pdftoppm to see dated pictures.
- Breckinridge had only seven Register listings missing before this batch; only Oglesby-Conrad is still left, so a second batch would be small. The Hardinsburg courthouse is a plain 1958 building and was left out.
