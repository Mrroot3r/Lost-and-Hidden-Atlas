# lpold_lfd: Oldest buildings, the South and Midwest, the last ones
state: Georgia, Kentucky, West Virginia
region: ga, ky, wv
date: 2026-12-23
places: 10
file: data_lpold_lfd.py

## What this batch is
Ten places from the last 74 rows of Wikipedia's lists of oldest buildings that no earlier batch had matched, in fourteen southern and midwestern states: two in Georgia, one in Kentucky, seven in West Virginia. Nearly all the other rows turned out to be on the Atlas under another name or inside another entry, or had been weighed and left out before. Read: the National Register forms for the Tuscarora Creek, Darkesville and North River Mills districts, for Stone House Mansion and for Bardstown; Wikipedia; the National Park Service's pages on the Earth Lodge and the park's hours. Not checked: whether each house in Darkesville that the 1979 form names still stands; which roof in Darkesville is the Ben Boyd Store's (the pin is on the roof at the corner the form's map marks); what the Berkeley County poor house is used for now and whether anyone can go in; whether the Miller House is still a community hall; hours of Poor House Farm Park from its own managers (the figure in the entry is a travel page's); whether the red brick of any house marked "?" is there. The aerial at North River Mills is hazy.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Findowrie | Keswick, Virginia | Wooden house at about 38.0307, -78.3119; the county says about 1733, the state's form says second half of the eighteenth century | Private, deep in woods and not to be seen from a road; the dates disagree by about 45 years |
| Tuscarora Presbyterian Church | Martinsburg, West Virginia | Limestone church of 1802, near 39.46348, -78.00649; in the Tuscarora Creek form (80004426) | A page of the church's own for services, and a look at the pin |
| Providence Quaker Cemetery | Martinsburg, West Virginia | Begun about 1738, dry stone walls of 1828, the county's oldest known cemetery; owned since the 1970s by the county's Historical Landmarks Commission; in the same form as T-16 | Position, to be measured from the form's map, and access |
| Hibbard Mill | Martinsburg, West Virginia | Brick mill house, stone quarters and the remains of a fulling mill working by 1810, machinery inside when the form was written; in the same form as M-7 | Position, and whether the fulling mill still stands |
| Farris Windmill | Dearborn, Michigan | Cape Cod windmill, listed as of 1650, moved to Greenfield Village in the 1920s | Nothing: it stands inside Greenfield Village, which has an entry; its name could be put in that entry |
| Officer's Stone Quarters | Mackinac Island, Michigan | Listed as Michigan's oldest building, 1780 | Nothing: it stands inside Fort Mackinac, which has an entry; its name could be put in that entry |

## Tips
- The last pages of a West Virginia Register form often hold a numbered map that places each house. Measured from one house you can see on the aerial, the others came out within about 60 m. All four forms opened with `tools/page.py` at `https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/<number>.pdf`.
- The Tuscarora Creek map (80004426) also places the Miller's House (M-47) and Patterson's Mill (M-49), which the batch lpold_wvc left as leads with no position.
- The Darkesville map marks the John Fryatt house on US 11 by the cemetery: its present pin, given only to the area, could be tightened.
- Darkesville is Register number 80004410; 80004417 is a different district.
