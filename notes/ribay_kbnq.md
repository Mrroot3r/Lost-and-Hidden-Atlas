# ribay_kbnq: Kent County, Rhode Island
state: Rhode Island
region: ribay, riprov
date: 2026-12-03
places: 13
file: data_ribay_kbnq.py

## What this batch is
Thirteen standing places from Kent County's National Register listings (East Greenwich, Warwick, Coventry, West Warwick, West Greenwich): the 1805 courthouse and the 1842 armory and Varnum House in East Greenwich, two Narragansett Bay lighthouses, the Greene Homestead, Paine House and Waterman Tavern in Coventry, the Interlaken truss bridge, Valley Queen Mill, a meeting house of about 1822, the oldest Catholic church building in Rhode Island, and the Massie Wireless Station. Rhode Island was the thinnest state when this ran (22 places in the Bay region). Facts come from the Park Service record and form for each listing (tools/form.py) and Wikipedia read as raw text. Pins were checked on the March 2026 state aerial; five are only site-level (Varnum House, Greene Homestead, Interlaken Bridge, St. Mary's, Massie station), and the Conimicut Light pin was moved 59 m east out of the water onto the tower. Not checked: interiors, owners, parking, and the hours of every open place. Hours were not read from the museums' own pages for the Greene Homestead and Varnum House (sources disagree or are stale), so those say none; Paine House's hours come from a search result quoting the society's page, and the Massie station's from the museum's front page. Brick is recorded only where a source names the material. No LiDAR sheet was looked at (all standing buildings). No picture search was needed: all 13 have a Wikipedia picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Lippitt Mill | 825 Main Street, West Warwick, RI (41.72010, -71.52674 on the Register list) | 1809 cotton mill, third oldest in the state per Wikipedia; closed about 2010 | The March 2026 aerial shows no large mill at the Register coordinate; whether it was demolished could not be settled |
| Cowesett Pound | Cowesett Road, Warwick, RI (41.68556, -71.46222 on Wikipedia) | Dry-laid fieldstone pound of about 1742 (Register 87000994) | The Wikipedia coordinate falls on a house yard; the pound was not found on the aerial |
| Forge Farm | Warwick, RI (41.63861, -71.45167) | 1684 core of the house; birthplace of Nathanael Greene (Wikipedia) | Access and ownership not read; Register form is a scan with no usable text |
| Pontiac Mills, Greenwich Mills, Royal Mill, Centreville Mill, Harris Mill | Warwick, West Warwick and Coventry, RI | Large Register-listed mill complexes (Register records read for some) | Not written up; current use and access not read |

## Tips
- Shell `tools/page.py` cannot reach several small museum sites (greenehomestead.org, pvhs-ri.org) and varnumcontinentals.org is drawn by script; web search results were the only way to read their hours, and they disagree. Look for a state tourism listing or call.
- Older Register forms (Pontiac Mills, Forge Farm, Cowesett Pound) are photo sheets with no text; use Wikipedia for those.
- Kent County still has about 50 unadded Register listings (tools/gaps.py ri Kent), mostly Warwick and Coventry houses and the mills above.
