# concord_nh_qonf: Concord, New Hampshire: from a video walk-through
state: New Hampshire
region: nhs
date: 2026-11-29
places: 16
file: data_concord_nh_qonf.py

## What this batch is

Sixteen standing places in downtown Concord, New Hampshire, and on the St. Paul's School campus, taken from the buildings named in an Old World Exploration video about the city (the record is `source/videos/20260710_nwF9ffvdEQY.md`). The video was a tip only. The main sources were the 2000 Downtown Concord Historic District nomination (NPGallery, `00000652_text`: a long form with a numbered entry for every building, which gave the fire station, First Church of Christ Scientist, St. Paul's Church and the State Block) and the 1983 Concord Civic District nomination (`83004203_text`: State Library, City Hall, the armory, the Historical Society, the Memorial Arch), with Wikipedia and the Register forms for the Eagle Hotel, Pleasant View Home, the Old Post Office, the old courthouse and Old North Cemetery, and St. Paul's School's own chapel page.

Not checked: every interior except where a form or the school's page describes one; the present use of the Eagle Hotel's upper floors, the old fire station (offices, then the YMCA from 1997; one blog says housing), Pleasant View Home (its owner said in 2021 it would sell) and the old courthouse (county offices were to move in after 2018); service times for First Church of Christ, Scientist; City Hall's office hours. The State Library's page answered 403 to every tool, so its hours are as a web search result quoted that page. Red brick: Pleasant View Home from its Register form; the Eagle Hotel, City Hall, the old fire station, St. Paul's Church and the State Block from Wikimedia Commons photographs looked at while choosing pictures; the courthouse, the armory and the two school chapels are `?`. No picture was found for the armory or the New Chapel at St. Paul's School. The Concord State Armory's pin marks the block behind City Hall (`prec='area'`): the aerial does not show which building is the armory, and a Concord Insider article dates the community center to 1920 against the Register form's 1908 (`conf='mixed'`). St. Paul's Church: the district form gives the fire as April 11, 1984 in one place and 1985 in another (`conf='mixed'`).

The Historical Society's building is recorded with Legos (`lego='yes'`, `trig='yes'`): the Civic District form says a Doric entablature "with triglyphs, guttae and mutules encircles the building".

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| South Congregational Church | Concord, NH | Pleasant Street; congregation of 1837, church dedicated 1860 (county history on ldsgenealogy.com) | A page of the church's own, an address and pin; `sochurch.org` could not be tied to it |
| Hunt-Wood Terrace | Concord, NH | 28 South Main Street, 1907, built for Woodbury E. Hunt's Huntwood Prints; entry 48 in the 2000 downtown district form | Only an ivy-covered brick block; worth adding with the form if the downtown is filled in |
| Sheldon Library, St. Paul's School | Concord, NH | Built 1901, now the admissions office (Wikipedia); OpenStreetMap marks "Sheldon" at 43.19226, -71.57703 | Architect and a source on the building itself |
| Walker School | Concord, NH | Named in the video with a cemetery behind it | Any source; its address |

## Tips

- The 2000 Downtown Concord Historic District form (`tools/form.py 00000652`) is over 900,000 characters with a numbered entry per building ("105. Central Fire Station, 38 Warren Street ..."): search it for the number and name rather than reading it. Its OCR doubles many phrases; read through it.
- `tools/form.py 79000202` (Merrimack County Courthouse) brings only the photograph sheets; the Wikipedia article is the better source.
- The New Hampshire State Library's pages (`nhsl.dncr.nh.gov`, `dncr.nh.gov`) answer 403 to `page.py`, `hours.py` and the web fetch tool.
