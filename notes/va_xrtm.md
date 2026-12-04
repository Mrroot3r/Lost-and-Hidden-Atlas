# va_xrtm: Virginia: Fauquier County
state: Virginia
region: va
date: 2026-12-04
places: 12
file: data_va_xrtm.py

## What this batch is
Twelve Fauquier County places from National Register listings the Atlas lacked: Marshall-family houses near Delaplane, farms and houses near Warrenton, Weston farm museum, and the villages of Marshall and Morgantown. Read from Wikipedia (tools/wiki_raw.py), the Park Service's Register records and the state register page for Monterosa. Not checked: any interior, owners, parking, and hours except Weston's, which come from web-search results quoting the Warrenton Antiquarian Society and the county brochure (the sites themselves were not opened). Five pins (Waveland, Belle Grove, Weston, The Oaks, Hopefield) use Wikipedia's coordinate, which falls near the farm and not on a building on the aerial, so they are marked as vicinity only. Brick is not settled for most houses. Another Virginia batch (data_va_fqmx) had already covered Paradise, Oakley, Melrose and others in this county; Paradise was dropped from this batch for that reason.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Loretta (Edmonium) | Warrenton, VA (38.74819,-77.80875) | Brick house of about 1800, remodelled 1907-08 in Colonial Revival (Wikipedia) | Written sources beyond Wikipedia; pin check |
| North Wales | Warrenton, VA (38.67333,-77.82111) | Georgian stone house of 1776-96 built by William Allason on a 1,288-acre district (Wikipedia) | Detail and legal viewing; looks private |
| Woodside | Delaplane, VA (38.90361,-77.90167) | Log core of about 1800 with a brick-veneered 1848 Greek Revival main house (Wikipedia) | Pin check, access |
| Yorkshire House | Warrenton, VA | Register record only: 1938-39, Modern Movement | Not wanted (modernist) |

## Tips
- Fauquier already had a batch (data_va_fqmx) on main; run tools/start.py for the town first and compare ids before writing.
- tools/gaps.py lists many entries that are already on the map under another name; check ids with grep.
- tools/form.py has no state copy for Virginia; DHR pages at dhr.virginia.gov/historic-registers/<DHR number>/ open with page.py --all.
