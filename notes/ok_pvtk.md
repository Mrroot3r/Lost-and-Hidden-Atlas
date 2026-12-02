# ok_pvtk: Oklahoma: Muskogee County
state: Oklahoma
region: ok
date: 2026-12-02
places: 12
file: data_ok_pvtk.py

## What this batch is
Twelve places in Muskogee County, Oklahoma: seven in downtown Muskogee (Severs Hotel, Surety Building, the old federal courthouse, the county courthouse, the Masonic Temple, Beth Israel Temple, the Midland Valley depot), the Union Agency on Agency Hill, the Thomas-Foreman house, and three Fort Gibson houses of the 1830s and 1870s. Sources: the Park Service's record and form for each listing (`form.py`), Wikipedia read as raw text, the Three Rivers Museum's own page for hours, and web search results for the rest. Not checked: interiors, who owns or uses most of these now, the Thomas-Foreman house's opening (listings disagree), the Five Civilized Tribes Museum's hours (its own site would not open; only a state tourism listing was read, so hours are left as "?"), and the three Fort Gibson houses, whose forms are from 1978-1979 (the Nash-Swindler form is badly scanned). Pins: the Register points for the county courthouse (1 km off), the Severs Hotel (120 m, on a vacant lot) and the Union Agency (250 m) were wrong, and were moved using OpenStreetMap points, the aerial and Commons photograph locations; the Severs Hotel and depot pins are only close (`prec='site'`). The Seawell house was not picked out on the aerial. Masonic Temple has its cornerstone words and dates recorded (`built_gsjm.py`). Pictures: 5 places have Wikipedia pictures, 4 got a Commons picture (`pics_amzs.py`), 3 none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hotel Muskogee | Muskogee, 26 W. Broadway (35.74861, -95.36833) | Built 1922-23, closed 1996, fires in 2025 and January 2026; demolition was set for May 2026 (KJRH, Muskogee Phoenix headlines) | Whether it was pulled down; nothing may be left to see, so left out |
| Manhattan Building | Muskogee, 325 W. Broadway (35.7493, -95.37176) | 1911 Chicago-style skyscraper, Register 83002095 | Its form is photographs only; no source for materials or use |
| Railroad Exchange Building | Muskogee, Second and Court (35.7497, -95.36956) | One of the five 1910-12 skyscrapers (Wikipedia), Register 83002096 | Form not read |
| Oktaha School | Oktaha (35.57642, -95.4716) | Register 78002242, 1910 | The form on the Park Service site is photographs only |
| Taft City Hall | Taft (35.76111, -95.54532) | Register 84003330, 1910, one of Oklahoma's all-Black towns | Form is photographs only |
| Bacone College Historic District, W. E. B. DuBois School, St. Thomas Primitive Baptist Church, Kendall Place and Founders' Place districts | Muskogee County | Register listings from the gaps list | Not read |

## Tips
- `nom.py` found the county courthouse, the museum on Agency Hill and the depot's museum at once, while the Park Service points for those three were wrong: try it before accepting a Register point for a large public building.
- Many of the older Park Service forms for Muskogee County hold only photograph captions, so Wikipedia and the state register summaries carry the description.
- A Commons search by the address returns the same photographer's 2021 series of every downtown Muskogee building; the photo sheet's "taken at" distances are measured from the pin, so they also help find the building.
