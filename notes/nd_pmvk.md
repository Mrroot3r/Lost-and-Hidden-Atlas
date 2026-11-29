# nd_pmvk: North Dakota: churches, depots, mills and bridges in the Red River valley and Pembina hills
state: North Dakota
region: nd
date: 2026-11-29
places: 12
file: data_nd_pmvk.py

## What this batch is
Twelve National Register listings across Pembina, Traill, Barnes, Cass and Grand Forks counties (claimed with `choose.py --thinnest`; nd had 81 places). Facts come from the Park Service record and form (`tools/form.py`) and Wikipedia (`wiki_raw.py`). Not checked: interiors, ownership beyond what the forms say, and opening hours. No page of whoever runs the Midland Continental Depot, Larimore museum, Pembina Icelandic church, Vikur church or Watts library could be found in a search, so no hours are given (Larimore and Watts are marked `?`; two web listings disagree on Larimore). Pins are the Register points looked at on the aerial; the Vikur Lutheran Church pin is `area` because neither the Register point nor Wikipedia's (500 m south) showed the church plainly. Brick is `?` for the Midland depot, Watts library and Woolen Mills (no source or picture opened). Pictures: two found with `photo_find.py`; ten have a Wikipedia picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Ladbury Church | Dazey, Barnes County (47.2258, -98.0751) | Late Gothic Revival, 1899, Register 2005; the Park Service form online is photographs only | A readable source on its history and access |
| Dease-Martineau House, Trading Post and Oxcart Trail | Leroy, Pembina County | Register 2016, 1868; form is very large and was not read | Time to read it; ownership and access |
| Gunlogson Farmstead | near Cavalier, Pembina County | Register 2008; form not read | Same |
| Remaining Grand Forks, Cass and Burleigh listings | see `tools/gaps.py nd` | Not looked at | Time |

## Tips
- `tools/gaps.py nd` is a good list for a scatter; the Park Service forms for 1990s-2010s listings run to 100,000+ characters, so `grep` them rather than reading.
- Wikipedia's coordinates for small-town churches can differ from the Register's by 500 m; check both on the aerial.
- Amenia's Burlington Northern Depot (77001024) was delisted in 2016 (Wikipedia): `choose.py --skip` it.
