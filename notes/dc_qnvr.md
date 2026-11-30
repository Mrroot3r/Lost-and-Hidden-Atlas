# dc_qnvr: Washington, D.C.: a fourth scatter, volunteer firehouse to Woodson home
state: District of Columbia
region: dc
date: 2026-11-30
places: 11
file: data_dc_qnvr.py

## What this batch is
Eleven National Register listings the Atlas lacked in the District of Columbia (86 places before, 97 after): a volunteer-era firehouse, two early houses (Lenthall, Brooks), four churches, the Navy Yard's Commandant's Office, the East Capitol car barn, a 1901 police station and the Carter G. Woodson home. Each was read from the Park Service's record and nomination form (tools/form.py) and its Wikipedia article (wiki_raw.py). No managing body's own page was opened, so hours, service times, owners and parking are not checked; every church is marked look-from-the-street. Interiors were not seen. Brick is recorded only where a source names it. St. Mary's pin and Concordia's use the address point because Wikipedia's coordinates were off (St. Mary's by about 300 m, on a highway ramp). The Tenth Precinct's dates differ between Wikipedia (1905) and the Register record (1901); both are given.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Southern Aid Society–Dunbar Theater Building | Shaw, Washington (38.91556, -77.02194) | Built 1921 by architect Isaiah T. Hatton, theatre by Reginald W. Geare (Wikipedia, Register record) | A source on what survives inside; hours |
| Prince Hall Masonic Temple | 1000 U Street NW (38.91667, -77.02639) | Built 1922 to 1929, Albert Cassell architect (Wikipedia, Register form) | Form read for fabric and use; not done for time |

## Tips
- Wikipedia coordinates for the District are sometimes hundreds of metres off (St. Mary's): geo.py with the street address was the quick fix.
- The Register form text is OCR of typewritten scans: grep it for brick, stone, built and architect rather than reading it whole.
- Most of the 423 District listings left are boundary markers, fountains and apartment blocks; churches, firehouses and old houses remain, e.g. Metropolitan AME, Luther Place's neighbours, Warder-Totten House, Brodhead-Bell-Morton Mansion.
