# lpold_maa: Oldest buildings, Massachusetts
state: Massachusetts
region: bos, nshore, south
date: 2026-12-23
places: 22
file: data_lpold_maa.py

## What this batch is
Twenty-two of the oldest buildings in Massachusetts, from the first quarter of Wikipedia's list of the state's oldest buildings: twenty houses (one of them the core of a library) and two grist mills. Read for them: the Wikipedia articles, the National Register forms where one could be opened (mostly the First Period survey of 1990), the pages of the museums and town historical societies, the tree-ring dating pages and the Historic Ipswich articles. Where the list, the form and the tree rings disagree on a year, the place says so. Every pin was looked at on the 2023 state aerial. Not checked: the insides of the houses; brick, except where a source names a brick chimney; current opening hours for the Deane Winthrop, Holten and Humphreys houses (no page read gives any); the town's own page and hours for the Dexter Grist Mill; whether the Wing Fort House has started its tours again (its page says they are paused and has no date). One pin differs a lot from Wikipedia's: the Thorndike House in Beverly, set at its street address about 3 km away.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Capt. Thomas Willett House | Kingston, Massachusetts | The 1998 state survey form: a 17th-century ell and a main house of about 1700, clapboarded, never moved, sold to Governor William Bradford in 1653, on Wapping Road | Private and about 75 m back in the woods; no public place to see it from was found |
| Isaac Goodale House | Ipswich, Massachusetts | Wikipedia: about 1695 to 1700, moved from Peabody in 1928 and rebuilt under Eugene Dow; National Register 1990; the town holds a preservation easement | Private, at the end of a private lane off Argilla Road; no public place to see it from was found |
| Samuel Robinson and Michael Chapleman House | Salem, Massachusetts | 69 Essex Street; Mass History Commons lists its age as unsubstantiated and the house as greatly altered | A source that describes or dates it |

## Tips
- `tools/form.py` reads every First Period form for Essex County by reference number, and each has a one-page summary at the top (walls, date, how the date was reached).
- The state parcel map's year-built and style ("Antique") fields pick the old house out of a street of newer ones when no map names it.
- The dendrochronology.com site has a page for each house it dated, and historicipswich.net has one for nearly every old house in Ipswich.
