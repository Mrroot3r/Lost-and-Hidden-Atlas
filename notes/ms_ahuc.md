# ms_ahuc: Montgomery County, Mississippi
state: Mississippi
region: ms
date: 2026-12-27
places: 19
file: data_ms_ahuc.py

## What this batch is
19 places: 15 in Winona, two in Duck Hill, two country churches. The county was claimed by name. Sources: the state historic resources
inventory (794 records, `inventoryno LIKE '097-%'`), the Winona Historic District nomination (15000303, a 750,000 character
building by building list) and four other National Register forms through `tools/form.py`, HMdb markers, Wikipedia, and USDA aerial
pictures of July 2025 for what still stands. Two places show a picture. NOT checked: nothing was visited; hours, service times and owners;
whether the post office, service station, Hotel Simmons and Duck Hill museum are in use. Most brick answers are '?' because
no source gave the colour and there was no picture. Stars are the session's own.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Camp McCain incinerator ruins | near Duck Hill, MS (33.66667, -89.72451, inventory point) | Inventory 35681: ruins, about 1942 | Trees on the aerial and nothing on LiDAR at the point; the real spot and access |
| Winona Masonic Lodge No. 48 | 111 Summit Street, Winona (33.48211, -89.72830) | Two story brick, about 1889, Italianate (inventory 23926, district nomination) | The 2025 aerial shows trees and a narrow wall where it should be: does it still stand |
| Montgomery County Agricultural High School | Kilmichael (33.44394, -89.57451) | Inventory: buildings of 1930, 1935, 1940; the 1911 main building gone about 1940 | Which roofs are the old ones, and present use |
| Lott House | 1127 Depot Avenue, Kilmichael (33.43874, -89.56746) | Inventory 23884: 1860 | No house under the inventory point |
| Old Bank of Kilmichael | Kilmichael | Inventory 23887, two stories | The inventory point is in woods; the real spot and a date |
| Greek Revival I-house | near Duck Hill (33.60882, -89.70489) | Inventory 23874: 1840s, two stories | A field and trees at the point on the 2025 aerial: moved, gone or mispinned |
| Salem Methodist Church | Salem Road (33.52580, -89.55863) | Inventory 24034; a small gabled church with a graveyard shows on the aerial | Any date |
| Hayes Creek Baptist Church | 33.52307, -89.66394 | Inventory 24022: 1885 | The two metal roofed buildings there may be later; which is old |
| Garner's Gulf Service Station | Magnolia and Front Streets, Winona | District nomination: about 1924, brick, shed type | Lawn at the inventory point; whether the small white building south of it is the station |
| Minerva Road commissary | 33.52753, -89.57721 | Inventory 24031: abandoned commissary, small red roof on the aerial | A date, and it sits in someone's mown yard |

## Tips
- `apps.mdah.ms.gov` answered with a certificate error (526) all session; `https://www.apps.mdah.ms.gov/...` worked for record pages and district PDFs.
- `tools/gaps.py ms` could not count (the Park Service map service answered 502).
