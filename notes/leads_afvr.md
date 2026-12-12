# leads_afvr: Leads: a Sandhills church, Camden in Delaware and a Magdalena store
state: Delaware, Nebraska, New Mexico
region: de, ne, nm
date: 2026-12-12
places: 3
file: data_leads_afvr.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads handed out, all sixteen settled or put back: 3 added, 0 onmap, 2 gone, 1 dropped, 8 nosource, 2 later, 0 not reached. Added: the Dry Valley Church and Cemetery near Mullen, Nebraska (Wikipedia and the National Register record; the form is only a placeholder), the Camden Historic District in Delaware (the 1974 Register form, read in full by `form.py`), and the Main Street Commercial Building in Magdalena, New Mexico (the 1982 Register form; a Commons photograph matching the form's description shows it standing). Gone: the old St. Elizabeth Hospital building in Lincoln, Nebraska (demolished March 1994, per a Lincoln Journal Star photo history) and the Mitchell Point Tunnel (destroyed 1966; the 2025 tunnel is a new replica). Dropped: the Washington State Penitentiary (a working prison). Later: Troy Laundry, Salt Lake City (University of Utah library catalogue answered 418, its ArchivesSpace would not connect) and Walla Walla Fire Station No. 1 (every wallawallawa.gov history page answered 403). Pages that failed besides: visitnebraska.com and nebraskapassport.com (403), memories.nebraska.gov (connection reset), an AOL news copy (404). Not checked: Dry Valley's present visiting arrangement (the only word is a 2013 county page Wikipedia quotes), which Camden buildings stand today beyond the aerial and Commons pictures, Magdalena's present use; no parking lots were mapped for any of the three.

Hesitations:
- Magdalena houses and commercial buildings (one lead for nine listings): closed as added with the Main Street Commercial Building alone. Of the rest, the Salome warehouse was already on the map with the store, the MacDonald Merchandise Building is gone (Wikipedia's Register list: removed from the state register), and the six houses (Aragon, Gutierrez, Hilton, Lewellen, MacTavish, Magdaline) were left as private houses known only from their 1982 forms and stubs; the Hilton and Aragon houses are called among the town's finer houses and could be added by a later session.
- Camden Historic District and Wyoming railroad station: the station was already on the map (`wyoming-railroad-station`); the lead is closed as added with the district.
- Dry Valley Church: the Register keeps the address restricted; it was pinned because Wikipedia gives the position, the place is listed by Visit Nebraska as an attraction (search result title; the page answered 403) and the church takes visitors by appointment. It is marked ask-first.
- Gould Island: the firing pier still stands (Rhode Tour), but no page read says who holds it or whether anyone may land, so it was closed as nosource rather than added as a boat place.
- John Quinton Limited premises: all four Canadian Register statements read, but their map position falls in the sea off an empty coast; closed as nosource for want of a pin.
- Richmond Hill, Livingston: the house could not be found from any source or the aerial; closed as nosource.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hilton House and Aragon House | Magdalena, NM (Register 34.12019, -107.233054 and 34.115273, -107.245529) | Wikipedia: Hilton House about 1902, "one of the finest and most prominent houses in Magdalena"; Aragon House about 1915, stuccoed adobe on stone, stained glass and bell-cast roof | Present condition and a look on the aerial |

## Tips
- historicplaces.ca entry pages read in full with `page.py`, and their page source carries a latitude and longitude in the meta tags; for Red Cliffe it was in the sea, so look before trusting it.
- The Akron-Summit County library's finding aid for the Edwin Shaw cemetery (akronlibrary.org PDF) reads with `page.py`, but nothing found says where on the old campus the cemetery lies.
