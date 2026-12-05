# leads_mefe: Leads: a Toledo power station and old St. Ann's, Brooklyn
state: New York, Ohio
region: nyc, oh
date: 2026-12-05
places: 2
file: data_leads_mefe.py

## What this batch is
A scheduled leads session (job 3): ten of the twelve leads from `leadq.py next 12` settled. Outcomes: 2 added, 2 onmap, 2 gone, 1 dropped, 3 nosource, 0 later; two leads were left untouched in the queue (St. Joseph Hospital, South Bend: two searches found nothing on the old building; the "Mutual Life" building in Springfield: the video names no building). Added: the Toledo Traction Company Power Station (Register record 03000555, Holy Toledo History, Clio; now ProMedica's headquarters) and the old St. Ann's Church at Clinton and Livingston Streets, Brooklyn (Brownstoner, Wikipedia's St. Ann & the Holy Trinity article; now Packer Collegiate's auditorium). Both pins looked at on the aerial; both view from the street; insides and hours not checked; no build dates recorded (sources give only "built 1895 to 1897" and a span). Red brick: Toledo yes from the Commons photograph; St. Ann's left '?' (banded brownstone and sandstone, the brick in it could not be told from the picture).

Where I hesitated: St. Ann's dates disagree (Brownstoner 1867–69, Wikipedia 1877–78), so it is `conf='mixed'` with both given; its Wikipedia link is written as an index.php address on purpose, because the article is about the parish's present church on Montague Street and a /wiki/ link would have put that church's picture on this page. Prospect Park "entrance, shelters and stone bridges" was closed as onmap with the Soldiers' and Sailors' Arch at Grand Army Plaza (the main entrance, 1889–92); the lead is too loose to name one bridge or shelter. Cascade Springs, South Dakota: the bank stands as a private home by the highway according to ghosttowns.com visitors and SDPB, but the Register keeps its address restricted and no source gives a place to view it from, so nosource. The four St. Landry Parish plantation houses were dropped: their forms call them private residences, access restricted, with no coordinates.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- A Wikipedia link to an article about a different building nearby (a parish's present church) will put that article's picture on the page; write it as `https://en.wikipedia.org/w/index.php?title=...` so `wikiTitle()` skips it.
