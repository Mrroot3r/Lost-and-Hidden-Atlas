# lpnhl_caad: National Historic Landmarks, California (San Francisco Bay and Yosemite)
state: California
region: ca
date: 2026-12-22
places: 19
file: data_lpnhl_caad.py

## What this batch is
Nineteen National Historic Landmarks round San Francisco Bay and in Yosemite, all of them standing: the Wawona and Ahwahnee hotels, the LeConte lodge and the Rangers' Club in Yosemite; the Browning courthouse, Civic Center, Old Mint, Swedenborgian church, Bank of Italy, cable car barn, Presidio, Aquatic Park, Fort Mason and Alcatraz in San Francisco; the Paramount Theatre and Joaquin Miller's house in Oakland; Eugene O'Neill's Tao House in Danville; the Angel Island immigration station; and Maybeck's First Church of Christ, Scientist in Berkeley. For each one the Wikipedia article was read, with the Register or Landmark nomination (for the Old Mint and the Swedenborgian church the only file that opened holds photo captions, and for the cable cars only a page or so of text) and, where people can go in, the page of whoever runs it. Every pin was looked at on the aerial. Three buildings could not be made out there and rest on OpenStreetMap's named outlines: the LeConte lodge (in the black shadow of the cliff), the Rangers' Club (a strip of roof among trees) and Joaquin Miller's house (under trees). Not checked: the days and times of the Maritime Museum at Aquatic Park; opening of the Old Mint; hours of Hill's Studio at Wawona; whether the shop is still in the Bank of Italy building; the colour of the brick at most of them; whether the Rangers' Club or Joaquin Miller's house ever opens; the court's tour dates for 2027.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|

## Tips
- When `tools/form.py` answers 504 for a National Historic Landmark, the text copy at `npgallery.nps.gov/pdfhost/docs/NHLS/Text/<reference number>.pdf` often opens from the shell. It did for the Civic Center, Alcatraz, the Presidio, Aquatic Park and Angel Island.
- The Park Service's hours page for San Francisco Maritime comes back with no hours in it; the park's telephone number is in the entry instead.
- Alcatraz's lighthouse of 1909 is described in the Alcatraz entry. If it is added as a lighthouse of its own, say so with `apart=`.
- The Ninth Circuit lists its courthouse tours a year at a time, one Tuesday a month; the list read was for 2026.
