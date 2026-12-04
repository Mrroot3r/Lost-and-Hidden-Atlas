# leads_sfee: Leads: six city landmarks from the video names
state: British Columbia, Colorado, Louisiana, Quebec, Texas, Virginia
region: bc, co, la, qc, tx, va
date: 2026-12-04
places: 6
file: data_leads_sfee.py

## What this batch is
A leads-queue session (twelve leads handed out by tools/leadq.py). Outcomes: 6 added, 2 onmap, 2 gone, 1 dropped, 1 nosource, 0 later. Added: Christ Church Cathedral (New Orleans), the Denver City and County Building, the Montreal Clock Tower, the William Byrd Hotel (Richmond), Fort Worth's 1930 Central Fire Station No. 2 with its siren tower, and Touchstones Nelson (the old post office and customs house). Sources read with wiki_raw.py, page.py and form.py: Wikipedia, the cathedral's visiting page, the City and County of Denver's building page, SAH Archipedia, the Park Service record 96001454, Historic Fort Worth's survey page, a Bluffton University page on Cowtown Moderne, the Nelson museum's own pages, the Canadian Register statement for the Nelson courthouse and Waymarking. Every pin is an address point, an official point or the Wikipedia coordinate, each looked at on the aerial. Dates recorded in built_nqyh.py for four of them. Not checked: parking for all six; inside fabric of Christ Church; whether the Montreal tower's stair is open and when (the Old Port's own page answered 403, so it is marked public ground with no hours); whether Fort Worth's station is still a working fire station; red brick for Christ Church and Touchstones (left '?').
Onmap: Sainte-Marie among the Hurons (the lead was only for its hours) and the Fort Rock homestead museum (fort-rock-homestead-village). Gone: Chandeleur Light (destroyed by Katrina, no trace in 2006) and the Point au Roche Methodist church (HMdb marker says it "stood"; only the marker is there). Dropped: the Vander Veer Park conservatory in Davenport, because the conservatory of 1897 was torn down in 1954 and today's opened in 1955. Nosource: the Lincoln Club in Lafayette, Indiana (only a circa-1911 photograph caption, no address). Pages that failed: oldportofmontreal.com (403).
Hesitations: the Fort Worth lead named an "old Central fire station (stone, with a tower)"; the 1899 central station was torn down in 1938, so the standing 1930 station with its 70-foot siren tower was taken as the building meant, though it is buff brick, not stone. The Montreal lead said only "perhaps the Clock Tower"; the tower was added on its own merits. The Touchstones date of the post office's move out differs (1962 on the museum's page, 1957 in the heritage text on Waymarking), so it carries conf='mixed'.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- photo_find.py look on two places took more than two minutes with no Commons login; run it in the background from the start.
