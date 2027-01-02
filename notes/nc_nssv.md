# nc_nssv: North Carolina: Granville County
state: North Carolina
region: nc
date: 2027-01-02
places: 19
file: data_nc_nssv.py

## What this batch is
Nineteen places in Granville County: Creedmoor, Mount Energy, Oxford, the country houses north and east of Oxford, Rufus
Amis's mill, Grassy Creek and Butner. Facts come from the 1988 National Register nominations and the 2020 Oxford
Historic District documentation (downloaded from files.nc.gov/ncdcr/nr/ and read as text), the state survey's point
layer and Wikipedia. Pins come from the survey points, checked on the February 2025 state aerial. Three places have a
picture. NOT checked: anything on the ground, whether the houses show from a public road, church service times, current
use of the depot, stores and tobacco buildings, and parking (no trailhead points were set). The House nominations are
from 1988, so what they say about condition is that old.

## Leads
Places read about and not finished.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Bobbitt-Rogers House and Tobacco Manufactory District | Wilton, NC | c. 1855 house and a 2 1/2-story timber-frame plug tobacco factory astride Old Hester Road (Register nomination GV0473) | A pin: the survey point is on a road with nothing beside it |
| Oak Lawn | Huntsboro, NC (36.34262, -78.56684) | 1820s center-hall house with many old outbuildings, well back from roads (GV0366) | Whether any of it shows from a public road |
| Oliver-Morton Farm | Oak Hill, NC (36.42674, -78.68019) | Brick-nogged house of about 1800 and a c. 1890 farm (GV0122) | It lies about a mile from the nearest paved road |
| Enon Baptist Church; Grassy Creek Presbyterian Church | Oxford and Stovall vicinities (36.30329, -78.66217; 36.44551, -78.57106) | Gothic Revival churches in the state survey, both standing in 2025 | A date or history from a source |
| Abrams Plains | Stovall, NC (36.48769, -78.5981 in the survey) | Register listing, standing in 2025 | Its nomination is a scan with no text; not read |
| John Mask Peace House | Fairport, NC (36.22166, -78.51202) | Greek Revival house, standing in 2025 (GV0668) | Not written up |
| Joseph P. Hunt Farm, Puckett Family Farm, James Blackwell House | Dexter, Satterwhite, Cornwall | Register listings with readable nominations | Not written up |
| Butner water tower | Butner, NC (36.14297, -78.76673) | Commons photo "2009-02-23 Tower in Butner.jpg"; survey GV0421 | Not there on the 2025 aerial at that point; check before adding |

## Tips
- The state survey layer (FeatureServer/1, where=County='<name>') gives exact points and a LinkPath to each nomination.
- files.nc.gov has no robots.txt (the request answers with the file store's "AccessDenied"), so a script that treats that
  as a refusal will skip it; the nomination PDFs themselves download with a plain client name.
- Most nominations are scans with a rough text layer: readable, but quote them with care.
- Survey points can be far off for old district listings; the Imperial Tobacco point is in the middle of the complex.
