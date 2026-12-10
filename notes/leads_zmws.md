# leads_zmws: Leads settled: Pendergast's headquarters, the Tivoli Brewery, Arvida and four more
state: Colorado, Missouri, Nebraska, New York, Prince Edward Island, Quebec, Wisconsin
region: co, kcmo, mohw, ne, pe, qc, wi
date: 2026-12-10
places: 7

file: data_leads_zmws.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`, all settled. Seven added: the Thomas J. Pendergast Headquarters at 1908 Main Street, Kansas City (Register form, 2011); the Wells Building, Milwaukee (Wisconsin Historical Society property record, Urban Milwaukee); the Tivoli Brewery, now the Tivoli Student Union, Denver (Register record and 1973 form, Wikipedia, the Auraria campus's history and hours pages); Arvida, Saguenay (Parks Canada's directory); the Utica Free Academy on Kemble Street, now a nursing centre (the alumni association's history, a 96.1 The Eagle article, Wikipedia); the Francis Hebert Machine Shop, the former glebe school at Georgetown, PEI (HistoricPlaces.ca); and the Johnson Cabin Museum, Blue Springs, Nebraska (Register form, the town's cabin page). One was on the map already (Fisk's Carnegie library). Three gone (the First Universalist Church at Lynn, burned 1976, from the Tiffany census only; the early Los Angeles Times Building, destroyed 1910; Fort Worth's Board of Trade Building, razed before 1949), one dropped (the Gunpowder and Presbury meetinghouses inside Aberdeen Proving Ground: nothing read says visitors are ever allowed), four nosource (Madison School, Davenport; First Methodist, Omaha; the Englewood Carnegie library; the Deer River station ruin), none later. Not checked: anything on the ground; whether the Wells Building's lobby can be visited; which parts of the Utica building are of 1899; the Tivoli's present brick colour (the 1973 form says painted white). Pins were looked at on the aerial; the Tivoli pin was moved from Wikipedia's coordinate (on the plaza) to OpenStreetMap's building. Pictures were chosen for four places; none fitted the Pendergast headquarters or the Georgetown shop.

Where I hesitated: the Los Angeles Times lead (the video says only "the Old Times building"; closed as gone on the 1910 building, which is what the lead's "(early)" points to). The Englewood library: two sources say it stands, one (2013) says it was demolished, and no address or picture placed it, so it was closed nosource with what each says. The Utica entry is `conf='mixed'` because the alumni history and the radio article give the closing differently (renamed 1987, sold by 1993; closed 1990). The Tivoli entry is `conf='mixed'`: Wikipedia says the building dates from 1864 and names Frederick C. Eberley as architect; the campus says 1870; the Register form dates the Turnhalle 1882 and the tower building 1890–1891 and gives the architect as unknown. The Monroe Hotel entry (`monroe-hotel-kc`) has its pin about 190 m north of 1904 Main Street, where its address puts it; not changed here.

## Leads
None: every lead handed out was settled, and what was read about each is in tools/lead_zmws.py.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `photo_find.py look` takes about a minute per place here (Commons was slow); run it in the background with its output in a file, as PROMPTS.md says, even for six places.
- `leadq.py done` will not take a second outcome for a closed lead, so a `--lost` value given in error can only be mended in the session's own `lead_<letters>.py`. Give `--lost` only when the source gives the year.
