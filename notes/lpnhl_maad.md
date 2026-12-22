# lpnhl_maad: National Historic Landmarks, Massachusetts, Q to W
state: Massachusetts
region: bos, nshore, south
date: 2026-12-22
places: 21
file: data_lpnhl_maad.py

## What this batch is

National Historic Landmarks in Massachusetts outside Boston, names from Q to W: 21 places added from 23 rows. The other two were already on the Atlas (William Rotch Jr. House as `rotch-jones-duff-house`, the New Bedford custom house as `us-customhouse-new-bedford`). Every fact comes from a Register or Landmark form, the page of whoever runs the place, SAH Archipedia or Wikipedia, opened while the batch was written. Every pin was looked at on the spring 2023 state aerial.

Not checked:
- Sampson-White Joiner Shop (Duxbury): the pin is an area pin; which building it is was not settled.
- Count Rumford Birthplace (Woburn): opening times appear only on Wikipedia, so the hours are left as not known.
- John Whipple House (Ipswich): the museum's page gives no regular tour days.
- Lyman Estate (Waltham): the owner's page gives tour days that disagree with each other.
- Harvard Yard: no page giving gate hours was found.
- United First Parish Church (Quincy): Sunday service times were not read.
- Red brick is settled only for Sever Hall; the other brick houses say "not checked" where no source gave the colour.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Sampson-White Joiner Shop (added, `sampson-white-joiner-shop-duxbury`) | Duxbury, MA | A joiner's shop of the 1700s behind a school, a Landmark; Register number 100009826 | Which building it is, and whether visitors may see it; the Park Service has only a placeholder for the form |

## Tips

- `form.py` gave photographs only, no text, for 66000791, 76002002, 89001246, 76000290, 76001999 and 03000642, and a placeholder for 75001942 and 100009826. Historic New England, SAH Archipedia and the towns' own pages filled most of the gap.
- The first point of a map outline sits on a building's corner; take the middle of the outline for the pin.
- Harvard buildings crowd each other: run `dupes.py` on each new one and expect to need `apart=`.
