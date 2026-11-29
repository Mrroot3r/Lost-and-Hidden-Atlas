# nv_ptwk: Nevada: Tahoe lodge, Great Basin cabin, theatres, schools and a bridge
state: Nevada
region: nv
date: 2026-11-29
places: 9
file: data_nv_ptwk.py

## What this batch is
Nine places in three Nevada counties, taken from National Register listings the Atlas lacked (`tools/gaps.py nv`): Thunderbird Lodge on Lake Tahoe, the Galena Creek Schoolhouse and the Bank of Sparks (Washoe County); the Rhodes Cabin and Lehman Orchard in Great Basin National Park, and the Capital and Central theatres in Ely (White Pine County); the Golconda School and the Humboldt River Bridge in Winnemucca (Humboldt County). Read from the Park Service records and forms (`tools/form.py`), Wikipedia articles (`tools/wiki_raw.py`), nps.gov pages (`page.py` read them) and web search results quoting the tour listing and Washoe County pages. Pins were looked at on the aerial: Thunderbird Lodge, Golconda, Galena, the bridge and the Capital Theater were moved off the Register or Wikipedia points; the cabin, orchard and bank pins are `area` or `site` only. Not checked: hours for the cabin, orchard and Golconda community centre; whether the two Ely theatres show anything now; the Bank of Sparks' present use; building interiors; the Thunderbird tour season after October 16, 2026 (listings read through search, the lodge's own page was not opened).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Immaculate Conception Church (1932, DeLongchamps) | Sparks, NV (Register listing 92001700; 39.538, -119.752) | Brick Mediterranean Revival church; a 2022 news report says a developer held a demolition permit; the aerial shows a cleared lot at the Register point | Whether it was demolished; if so, a "gone" entry |
| Baker Ranger Station | Baker, NV (95001224, 39.0147, -114.1238) | 1933-36 Forest Service log and frame buildings built with CCC and WPA labour; vacated 1986 | What stands and who uses it today |
| Alamo Ranchhouse (Moffat ranch house) | south of Reno on U.S. 395 (79001466) | Governor John Sparks's house, bought 1887; moved in December 1978 about nine miles south | Where it stands now and whether it can be seen |
| Withers Log House | Crystal Bay, NV (00000341) | 1931 rustic log house on Lake Tahoe | Owner; whether it can be seen from a public way |

## Tips
- `tools/nom.py` found the Thunderbird Lodge, Golconda School and Galena schoolhouse on the buildings when the Wikipedia and Register points were 100 to 200 m off; a street address from a search result and `geo.py` placed the Capital Theater and Bank of Sparks.
- The Register record's address for Ely's Capital Theater is 460 Aultman Street; Wikipedia says 464 to 468.
- nps.gov history pages for Great Basin National Park (`/grba/learn/historyculture/...`) read well with `page.py --all`.
