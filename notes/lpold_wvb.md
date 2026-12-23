# lpold_wvb: Oldest buildings, West Virginia, part 2
state: West Virginia
region: wv
date: 2026-12-23
places: 23
file: data_lpold_wvb.py

## What this batch is
Twenty-three places in West Virginia from the second third of Wikipedia's list of the state's oldest buildings (28 rows, 1730s to 1799), read from the National Register form of every one. Three rows (Henry Sherrard Mill, Springfield, Springhill) are one entry, Mill Creek at Bunker Hill. The Harpers Ferry Armory was on the Atlas already as John Brown's Fort.
Not checked: how much of Maidstone was repaired after its 2009 fire; which roof is Bryarly's Mill (no source gives a point; pinned on the free-standing roof by the creek); which of the close-set roofs is the Allstadt house; opening hours of the Peter Burr House, the Levi Shinn House and Reed's Mill; the present state of the Hermitage cottage, vacant in 1993; whether the Burlington Homestead takes guests.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Hughes-Cunningham House | near Hedgesville, West Virginia | Of 1772, enlarged about 1784; Register 85001518. Destroyed in a fatal fire on August 27, 2017 (Wikipedia) | Gone; nothing to add unless a ruin is shown to stand |
| William Boggs Farm | Berkeley County, West Virginia | Register 00001310; the house is of about 1790, the date about 1750 is a settler's cabin's | The form says the house cannot be seen from the road; private, left out |
| Darkesville Historic District | Darkesville, West Virginia | Town laid out by James Buckles in the 1700s, on US 11; on the National Register | Not written up; a town entry |

## Tips
- `form.py` reads the Register form of every West Virginia listing tried here; the state's own site (wvculture.org) did not open.
- Wikipedia's points were wrong for the Allstadt House (a park lot), the Mill Creek district (woods by I-81), Bryarly's Mill, Fort Pleasant and the Switzer House. The grid point in the form was right each time it could be read; it is on the 1927 datum, so convert it before use.
- The satellite picture is under cloud at the Bunker Hill Mill.
