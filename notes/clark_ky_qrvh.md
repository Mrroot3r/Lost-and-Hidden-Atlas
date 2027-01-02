# clark_ky_qrvh: Kentucky: Clark County
state: Kentucky
region: ky
date: 2027-01-02
places: 21
file: data_clark_ky_qrvh.py

## What this batch is
21 places in Clark County from National Register listings, read with tools/form.py, plus the preserve's and the fort's
managing pages. Standing was checked with tools/standing.py (2025 aerial) and Kentucky's 3-inch leaf-off imagery, on
which the pins were set. 14 places have a Commons picture. NOT checked: anything on the ground, interiors, current
owners or use of most houses, parking (only the fort has a parking point). Pictures not seen are left unset.

## Leads
Places read about and not finished. A second batch is worth it.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| J. Quisenberry House | Forest Grove, KY (37.92877, -84.25125) | Register form: part stone, part frame; Commons has "J. Quisenberry House.jpg" | Write it up |
| Stanley F. Tebbs House | Pine Grove, KY (38.00063, -84.28419) | Form: brick, before the Civil War; Commons picture by name | Write it up |
| Col. Edmund Pendleton House | Clintonville, KY (38.05702, -84.25267) | Form: brick, about 1820, fanlight door; stands on 2025 aerial | Write it up |
| Maj. Walter Preston House | Becknerville, KY (37.97951, -84.28838) | Form: Federal brick, early 1800s; stands | Write it up |
| Jesse Hampton House | Winchester, KY (37.91807, -84.18374) | Form: one-story limestone house, about 1800; stands | Write it up |
| John Gibbs House | Pilot View, KY (37.94205, -84.06655) | Form: brick of 1822; stands | Write it up |
| Boot Hill Farm (John Jacob Niles) | Boone Creek (37.93179, -84.33931) | Form: composer's hand-built house, 1939 on | Write it up or put behind the switch |
| Maj. John Martin, Strauder Goff, Wright-Evans, Clinkenbeard houses | Clark County | Forms read; all stand | Written once and dropped for a better picture or to keep the batch small |
| Lampton, Bybee, Cullom, Bush-Dykes, Haggard houses | Clark County | Forms read | Which roof is the house; Haggard not seen at its point |
| Joel Quisenberry House | 37.93505, -84.21586 | Overgrown buildings show | Which building is the brick house |
| David Gist House | 38.08382, -84.11262 | Stone house of about 1786; only thicket on aerials | A sign anything stands |
| Elkin, Pruett, Stipp, Calmes sites | Clark County | Pruett and Stipp: nothing plain on aerials | Ground check |
| First Christian Church of Winchester | 24 E. Hickman St (37.9903, -84.1776) | Domed church, Commons photo by Nyttend; not a separate Register listing | A source for its date and builder |
| Bryan-Taylor Mills ruins | near the William Taylor house | Winchester Sun column, Aug. 31, 2018: millrace and mill remains on private land | A point and access |

## Tips
- tools/ortho.py has no Kentucky imagery, so pincheck shows Esri. kyraster.ky.gov ImageServices/Ky_KYAPED_Phase3_3IN_WGS84WM
  (exportImage) is 3-inch leaf-off and showed which houses are gone, and a mill ruin in deep woods. Worth wiring in.
- source/tools/setup.sh (and so resync.sh) stops at line 28 with "Argument list too long" copying topo/*.webp.
