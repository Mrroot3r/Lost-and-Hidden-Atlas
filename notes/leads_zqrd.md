# leads_zqrd: Leads: a clothing store, a cinema, a Masonic theatre, a cathedral, a university tower, a hotel
state: California, Idaho, New Mexico, Quebec, Washington
region: ca, id, nm, qc, wa
date: 2026-12-09
places: 6
file: data_leads_zqrd.py

## What this batch is
A scheduled leads run, handed sixteen leads by `leadq.py next 16`. Outcomes: 6 added, 0 on the map, 4 gone, 1 dropped, 3 nosource, 1 later, and 2 not reached (left in the queue with no record: the Lowville Register rows, and the three Cimarron-area listings, whose forms were fetched by `form.py`: The Ring Place, 88001054, a V-notched log cabin on Carson National Forest land off Forest Roads 1950 and 1918A; Casa del Gavilan, 100001882, a 1912 pueblo-style house by Waterman and Mountjoy run as a bed and breakfast since the mid-1980s; the Maxwell-Abreu and North (Martinez) Houses, 93000253, at NM 121 and Rayado Creek Road). Added: the Samuel I. Fox Building in San Diego (the video's "Lion Clothing Company"; Gaslamp Gazette history via San Diego Jewish World, PCAD), the Luna Theater in Clayton, New Mexico (Register form, Cinema Treasures, New Mexico Magazine, HMdb), the Masonic Temple and Temple Theater in Tacoma (Register record, Wikipedia; now an event hall, view only), the Cathedral of the Rockies in Boise (Wikipedia, Idaho Architecture Project, the church's own service times), the Roger-Gaudry Building of the Université de Montréal (Parks Canada, Canada's Historic Places; Art Deco and Beaux-Arts, so kept, not modernist by the rule), and the Stillwell Hotel in Los Angeles (PCAD only: a short entry saying so). Pins are geocoder address points or the HMdb marker position, each looked at on the aerial. Not checked: interiors, whether the Stillwell still takes guests, the Luna's show times (its own site answered 403), the Tacoma hall's public hours.

Gone: Omaha Auditorium (both the 1901 City Auditorium, demolished 1954, and its 1954 successor), G. B. Cooley Sanatorium (Asylum Projects: demolished 2018), Cove Creek Bridge at Martinville (replaced 2011). Dropped: Chericoke (private, no public view named). Nosource: Grand Atlantic Hotel, the Wichita Salvation Army barracks drawing, Gooseville Mill (a building by the river at the road bridge may be it, but nothing says so). Later: Nebraska Military Academy (History Nebraska catalogue 403, DPLA 202).

Hesitations: the Stillwell Hotel rests on one database entry (architect, year, address, a 2012 repaint) and a Commons photograph; it was added because it plainly stands and the entry claims nothing more. The Cooley closing rests on one wiki page; a 2017 comment had thought it standing. The Roger-Gaudry Building's sources call it a blend of Beaux-Arts, Art Deco and "modernity": judged wanted. Brick on the Fox and Roger-Gaudry buildings is 'no' with colour 'maybe' from the chosen photographs (pale facing, material not stated); the Luna's is 'no'/'maybe' because the Register form says its brick is faced with stucco.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

(None new: the Cimarron and Lowville leads were not reached and stay in the queue as they were. The Cimarron forms are summarised in "What this batch is" for whoever takes them.)

## Tips
- `photo_find.py look` on three places took over two minutes; start it in the background with nohup from the first.
- Wikipedia titles for video names are often not the obvious ones ("Masonic Temple Building-Temple Theater", "Cove Creek Bridge (Martinville, Arkansas)"); a web search first saves a round of NO SUCH ARTICLE.
