# wv_rkta: West Virginia: a second scatter, Berkeley to Braxton
state: West Virginia
region: wv
date: 2026-12-01
places: 14
file: data_wv_rkta.py

## What this batch is
Fourteen standing places in Berkeley, Monongalia, Jackson, Greenbrier and Braxton counties, taken from National Register listings the Atlas lacked (West Virginia had 95 places; claimed with `choose.py --thinnest`). Sources: Park Service records and forms (`form.py`), Wikipedia articles (`wiki_raw.py`), and the pages of the Old Stone House gift shop and Cedar Lakes (`page.py`). Not checked: interiors, ownership of most sites, parking, and hours for the Adam Stephen House and Easton Roller Mill (their own sites would not open, so `hours='?'`). Dam No. 4's pin marks the dam, not the power house. Mount Zion church's pin marks the area (trees hide it). Park's Gap Bridge was moved 50 m onto the bridge. The Register scans for the two Potomac power plants are poorly legible. Brick is '?' where no source or picture settled it; Gassaway Depot is red brick from its Commons picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Power Plant and Dam No. 5 | Marlowe, WV (39.60611, -77.92306) | Register-listed; 1835 dam, c. 1900 brick power plant on the Honeywood mill site (Wikipedia) | Where the public can see it from the C&O Canal park |
| Sarvis Fork Covered Bridge | Sandyville, WV (38.92139, -81.64472) | Built 1889-90, moved and rebuilt 1924, fully rebuilt 2000 (Wikipedia) | Access and ownership |
| Rankin Octagonal Barn | Silverton, WV (38.94583, -81.69556) | c. 1890 octagon barn, privately owned (Register form) | A source that says it can be seen from a road |
| Hedges Chapel | Hedgesville, WV (39.5575, -78.09194) | 1850 log chapel with cemetery (Wikipedia) | Services and access |

## Tips
- The shell cannot reach many small museum and society sites; web search results gave only directory hours, which the rules do not allow, so hours stayed '?'.
- The Berkeley County list still has over 100 unadded Register listings (mostly farmhouses); Morgantown has about 45.
