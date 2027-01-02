# Guilford County, North Carolina (guilford_nc_sagj): January 1, 2027

## What this batch is
Twenty National Register places in Greensboro, High Point, Jamestown, Oak Ridge, Sedalia and Hillsdale. Sources: Wikipedia, the state's nomination forms (16 places), highway marker pages, owners' pages that opened, and the state architectural survey (which also gave most pins). Every pin was looked at on an aerial. Sixteen have a Commons photograph; Magnolia House, Deep River Meeting, Gardner House and Hillsdale Brick Store have none. The stadium photograph was matched by name and looks only.

McCulloch Gold Mill (Castle McCulloch) is on as old work with later work on it: the 1979 nomination describes the 60-foot chimney and Gothic arch wall still standing; the wing, moat and bridge are 1980s.

Not checked: service times at the four churches, interiors. The Old Mill's own site and ncpedia.org answer 403 and were left alone, so the mill's hours are not given.

## Leads
| lead | why not done |
|---|---|
| Low House, Whitsett (NR 78001957), 36.05066,-79.57089 | spare; 1820s brick, house seen on aerial |
| Thomas Scott House (NR 84002328), 36.16975,-79.79199 | spare; c. 1821 brick, seen on aerial |
| Oak Ridge Military Academy, Alumni Hall (1914, C. Will Armfield), 36.17521,-79.98673 | spare |
| Founders Hall, Guilford College (survey GF0003, 1837) | unsure how much of the 1837 building is left |
| The rest of the 114 Register listings the Atlas lacked | `tools/gaps.py nc "Guilford"` lists them; a second batch would be worthwhile |

## Tips
- The state survey (ArcGIS layer in state-surveys.md, where County='Guilford', 7,733 records) gave good pins; name the fields, never owner names.
- The Park Service has no North Carolina forms scanned, but the state's do download from files.nc.gov with a plain request (the survey's LinkPath; pdftotext reads them). Only its robots.txt answers 403, which had looked like a refusal.
- Wikipedia's API answered 429; tools/wiki_raw.py worked.
