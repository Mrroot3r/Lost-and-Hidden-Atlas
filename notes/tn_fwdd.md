# tn_fwdd: Tennessee: Johnson County
state: Tennessee
region: tn
date: 2027-01-01
places: 17
file: data_tn_fwdd.py

## What this batch is
Seventeen places in Johnson County, Tennessee (Mountain City, Shouns, Neva, Laurel Bloomery, Shady Valley): five farm, house and store listings on the National Register (read with tools/form.py), ten buildings from the Tennessee Historical Commission's architectural survey, the Heritage Hall theatre (county chamber page) and the Backbone Rock road tunnel (HMdb marker page). Pins are address points, mapped buildings or survey points, each looked at on the state's leaf-off aerial. Not checked: anything on the ground, hours (none found), present use and owners, and what is left of the farm outbuildings named by forms and the survey (surveyed about 1990 and 2001). Only three places have pictures; the rest are rated from descriptions and the aerial. The Stoffel Hardware picture was matched as the three-story brick store at the Church and Main Street corner, which the picture's own caption does not name. The Bruce Rhea House (listing 73001799) is demolished and set aside. The 1959 county courthouse is modern and was left out.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Dr. W. W. Vaught office | W. W. Vaught Lane, Mountain City, TN (form's UTM gives about 36.4078, -81.8091; survey point 36.4051, -81.8088) | 1905 two-room frame office with a 1907-8 gas pump (Register 09000950) | Which small building it is: not picked out from the air |
| Pleasant May (Pete Snyder) Mill | Trade, TN (36.3825, -81.7608) | Grist mill of about 1880, later a roller mill (state survey, about 1990) | A ground view showing the building at the point is the mill |
| Neva depot and Neva Hardware | Neva, TN (36.3934, -81.8627) | Frame depot and 1920 two-story false-front store (state survey) | Which buildings still stand |
| Shouns Chapel School | Mountain City, TN (36.4655, -81.8000) | Frame school of about 1920, later a church (state survey) | Position: only woods at the mapped point |
| Dewey Christian Church | east of Mountain City, TN (36.4628, -81.8606) | Brick church of 1932 (state survey) | A ground view |
| R. B. Pleasant Store | Butler side, TN (36.3895, -81.9694) | Brick store of 1933 (state survey) | A look at it |
| C. O. Shupe Mill | northwest of Mountain City, TN (36.4943, -81.8151) | Grist and flour mill of 1908 (state survey) | Not visible at the survey point |
| Charlie Lowe and James Arnold lime kilns | west and northwest of Mountain City (36.4602, -81.9149; 36.4760, -81.8730) | Stone two-eye farm kilns of the 1920s and 30s (state survey) | Whether anything is left |

## Tips
- Johnson County's state survey has 1,828 records, mostly farm outbuildings; filter on original use and date, and look at the TDOT leaf-off aerial export before writing (Shouns School and depot are gone).
- The Vaught Office form is the only place that says the Rhea House listing was removed. form.py's "removed" warnings on the four farm and office forms were blank checkboxes.
- Overpass refused the connection; OpenStreetMap's map API with small boxes worked.
- johnsoncountytn.gov has spam pages under /search; its history and communities pages read normally.
