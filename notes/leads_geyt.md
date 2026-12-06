# leads_geyt: Leads: Washington, Wilmington, Old Bonaventure, Duluth
state: Delaware, District of Columbia, Minnesota, Newfoundland and Labrador
region: dc, de, mn, nl
date: 2026-12-06
places: 4
file: data_leads_geyt.py

## What this batch is
A scheduled leads session (`leadq.py next 12`). Of the twelve leads handed out, ten were settled: 4 added, 0 on the map already, 2 gone, 0 dropped, 4 nosource, 0 later. Two were not tried and stay in the queue: the Gallatin County one-room schools (about 24 Register listings in one row; form.py read the forms for Pass Creek 81000341, Springhill 81000345 and Dry Creek 81000360, and 81000350 and 81000355 have no digitized form; too large for one lead slot) and the Monroe State Forest LiDAR candidate msf4.

Added: the Basilica of the National Shrine of the Immaculate Conception (Wikipedia; hours, Masses, tours and parking from the Basilica's own Hours & Location page), Rockwood Mansion and Park in Wilmington (Wikipedia; New Castle County's park trail guide PDF for the dawn-to-dusk rule; the county page and rockwood.org both answered 403, so the mansion's tour hours are NOT given and hours say "not checked"), St. Luke's Anglican Church at Old Bonaventure (the Heritage NL property page and its map position; owner not stated; look from the road), and the Soldiers and Sailors Monument in the Duluth Civic Center (SAH Archipedia says installed 1919, Wikipedia about 1921, so `conf='mixed'`; a blog post gave the eagles, anthem lines and Bartlett's statue; `apart=` the courthouse entry). All four pins were looked at on the aerial; the Basilica and Rockwood pins are on the buildings. Brick: the Basilica and the Duluth monument are '?'; Rockwood 'no' (Wikipedia: Brandywine blue gneiss walls); St. Luke's 'no' (wooden clapboard). Commons had no picture for St. Luke's or the monument.

Closed: American House, Kalamazoo, gone (WMU archives and the SCA postcard page: demolished 1968); the 1895 St. Vincent Hospital, Portland, gone (Providence Archives: demolished late 1970s, condominiums on the site). Nosource: the Lafayette YMCA and the University of Missouri YMCA (videos give only a name; walking-tour PDFs and the MU archives' building list name no YMCA), Engine Company No. 7 in Atlantic City (no source names it; the city's historic district inventory and the NJ Historic Trust pages cover other stations), and the Congregational church at 152 South Common Street, Lynn (SAH Archipedia read; Daily Item articles of 2014 and 2018 about a South Common Street church and one-time temple being restored are paywalled and give no street number, so it could not be tied to this building).

Where I hesitated: Lynn (it may well stand and be in use by Iglesia Evangelica Luz y Vida; a source with the street number would settle it); the Duluth monument's year; Rockwood without mansion hours. Pages that failed: newcastlede.gov (403), rockwood.org (403), archives.lib.purdue.edu (403), perfectduluthday.com (403), the NJ HPO Atlantic County list (404), digitalcollections.ohsu.edu (202).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- itemlive.com (the Lynn Daily Item) shows only the first sentence of an article to page.py; the rest is behind a subscription.
- The Basilica's old /visit/ links on nationalshrine.org 404; the live hours page is /hours-location/.
