# dc_hkvz: Washington, D.C.: a fifth scatter, boundary stones to a presidential meeting house
state: District of Columbia
region: dc
date: 2026-12-02
places: 11
file: data_dc_hkvz.py

## What this batch is
Eleven places spread across the District: two of the 1792 boundary stones (North and East Corner), the 1882 Temperance Fountain, Bell's Volta Bureau, the Howard Theatre, the Yale Steam Laundry, the Capital Traction car barn (only its front wall left since 2023), St. Matthew's Cathedral, Immaculate Conception Church, the Friends Meeting House on Decatur Place and the Alibi Club. Facts come from the Park Service's record and form for each listing (tools/form.py) and from each place's Wikipedia article (wiki_raw.py). Pins were checked on the aerial; the two boundary stones are small fenced objects that cannot be seen from above, so they are marked area. Not checked: hours and Mass or meeting times (no managing body's page was read), interiors, parking, who owns the Temperance Fountain's plaza, and whether the stones' lettering can be read. The Volta Bureau's architect is not named in the sources read. Two new pictures were chosen from Commons for the boundary stones; the rest use their Wikipedia picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Wetzell-Archbold Farmstead | 4437 Reservoir Rd NW, Washington (38.91329, -77.0819) | Register listing 91000395, farmhouse of 1843 by Lazarus Wetzell, photographed by HABS in 1937 | The form is a scan with no text; no readable source for its present state or access |
| Tabard Inn | 1739 N St NW, Washington (38.90744, -77.04009) | Register listing 100005295; Wikipedia has no article under the usual titles | A source for its history and what survives |
| Other boundary stones | Along the District line, Northeast Nos. 2 to 9, Northwest Nos. 4 to 9, Southeast Nos. 1 to 9 | 21 more stones on the Register (1996), fenced by the DAR from 1915 | Exact positions of each; one entry per stone or one for the series |

## Tips
- The gaps list gave reference number 07001061 for the Temperance Fountain, but form.py returns a Phoenix, Arizona listing for it: check a reference number's state before reading its form.
- The 2013 car barn listing shows the Atlas should check Register entries for demolition; Wikipedia's article carried the 2023 news, the Register record did not.
- Wikipedia's raw text is very noisy for long articles; wiki_raw.py -g with a pattern is far cheaper than reading the article.
