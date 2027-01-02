# nash_nc_snvs: North Carolina: Nash County
state: North Carolina
region: nc
date: 2027-01-02
places: 23
file: data_nash_nc_snvs.py

## What this batch is
23 places in Nash County, including the Nash side of Rocky Mount, mostly National Register listings. Sources: the State Historic Preservation Office's nomination PDFs (files.nc.gov/ncdcr/nr/NS####.pdf, with a text layer), the state survey's ArcGIS layer for points, the Nash County visitor guide, Wikimedia Commons. Every pin was looked at on the February 2025 state aerial. NOT checked: anything on the ground, whether private houses can be seen from the road, interiors, present use of the two Rosenwald schools and the Spring Hope depot, and owners' hours (the station and the Imperial Centre carry hours='?').

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Webb's Mill | Spring Hope, NC (35.93674, -78.14817) | State survey NS0316: 1907 three-story frame grist mill on an 18th-century mill site; a building shows at the dam on the 2025 aerial | A write-up beyond the survey line, and a picture |
| Murray's Mill | Near Middlesex, NC (35.86552, -78.17781) | State survey NS0205: early 19th century and later frame grist mill on Turkey Creek | A write-up, and a sure look at what stands |
| Tobacco Growers Cooperative Association Warehouse | Nashville, NC (35.96894, -77.97130) | National Register listing 100010678 | The nomination (no link in the survey layer) |

## Tips
- NC depots are cat 'rail'; there is no 'station' kind, and using it stops the build in export.py.
- imperialcentre.org's robots file answers 403: leave that site.
- Bellamy's Mill is already on the map from the Halifax batch (this batch gives it its picture).
- Taylor's Mill (Middlesex) has no mill left at its pond: set aside as gone.
