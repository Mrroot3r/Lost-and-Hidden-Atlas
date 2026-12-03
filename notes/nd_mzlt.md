# nd_mzlt: North Dakota: Grand Forks County churches, a depot, a theatre, three bridges, WPA stonework and a Queen Anne house
state: North Dakota
region: nd
date: 2026-12-03
places: 13
file: data_nd_mzlt.py

## What this batch is
Thirteen places in Grand Forks County, North Dakota (Grand Forks, Larimore, Northwood, Thompson), taken from National Register listings the Atlas lacked: two churches and a synagogue, a depot, a theatre, a school, three bridges, WPA stonework, a house and a university house. Sources were the Park Service records and nomination forms (tools/form.py) plus web searches for present use. Not checked: anything on the ground; hours and service times for the churches, theatre, fairgrounds and cemeteries; whether the two rural bridges are still open to traffic; Oxford House's present use (sources disagree); Washington School's present use (1991 form says vacant); brick colour for United Lutheran, the fairgrounds grandstand and Oxford House. The Northwood Bridge pin is under trees and was not seen on the aerial. Pictures: 10 of 13 have one (7 from their Wikipedia articles, 3 chosen from Commons); Northwood Bridge, Linwell House and the cemetery stonework have none on Commons.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Grand Forks Near Southside and Riverside historic districts, UND Historic District | Grand Forks | Register districts of houses and campus buildings, many by the DeRemers | Individual houses worth a pin; most are private homes |
| Hariman Sanatorium (1928) | 2002 University Ave, Grand Forks | Register listing 13000633; form calls its style modern-movement commercial | Left out as likely the modernist style the Atlas does not want; not looked at further |
| Grand Forks mid-century elementary schools | Grand Forks | Register listings of 1950s schools | Left out: mid-century modern |

## Tips
- tools/check.py run on the clone writes untracked files into source/build/ that make publish.sh stop; delete them first.
- The Park Service form text for 1990s bridge listings keeps its Section 7 and 8 under "Section number 7 Page 1"; ex-style greps for "Statement of Significance" find nothing.
