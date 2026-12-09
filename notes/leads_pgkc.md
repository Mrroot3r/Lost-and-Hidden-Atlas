# leads_pgkc: Leads finished: Fort Wayne, Mobile, Pocahontas County, Searcy County, Warrenville
state: Alabama, Arkansas, Indiana, South Carolina, West Virginia
region: al, ar, in, sc, wv
date: 2026-12-09
places: 8
file: data_leads_pgkc.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`, all settled (outcomes in `tools/lead_pgkc.py`). Five ended as added (eight places), two on the map already, two gone, two dropped, four with no source that could carry an entry, and one put back for later; none were left untouched. Places added: Trinity English Lutheran Church, Fort Wayne (Fort Wayne History Center blog, HMdb marker, Input Fort Wayne); Sodality Chapel and Stewartfield on the Spring Hill College campus, Mobile (Register records and forms, Wikipedia, the college's rentals page); the Pocahontas Times Print Shop, the IOOF Lodge Building and the Pleasant Green Methodist Episcopal Church in Pocahontas County, West Virginia (Register records and forms, Wikipedia); the Oak Hill School House, Searcy County, Arkansas (Register form, Wikipedia); the Warren Mill, Warrenville, South Carolina (Wikipedia only). Forms were read with `tools/form.py`, articles with `tools/wiki_raw.py`, other pages with `tools/page.py` and once the web fetch tool (Bhamwiki refused page.py with 403). Not checked: anything on the ground, parking, owners of the Marlinton buildings, Trinity's service times (its own site answers 401), whether the Spring Hill campus is open to walkers, and brick for five places (`?`). The Oak Hill pin is the Wikipedia point and marks the area only: the aerial shows trees and a track and no building. The Sodality Chapel could not be picked out under the trees. Trinity's brick answer and wall material come from a 2018 Commons photograph showing pale stone.

Hesitations: the Munger Memorial Hall lead was dropped, not added: the hall stands, but Birmingham-Southern's campus was sold to the U.S. Coast Guard on April 30, 2026 for a recruit training centre and no source read says it can be seen from a public way. The St. Andrews (New Brunswick) district was dropped because its main buildings are already separate entries. The Springfield poultry building was closed as on the map under the Illinois State Fairgrounds district entry, though that entry does not name the poultry building. The Empire House in Syracuse went back as later: the Syracuse University library page on Greek Revival buildings of North Salina Street answered an empty page.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hickman Mill | Graniteville, SC (33.564912, -81.809036) | A textile mill on the Register (Aiken County list, 2016), in the same lead as the Warren Mill | No source on it was opened in this run; run `tools/form.py` on its listing |
| Snowball Gymnasium | Snowball, Searcy County, AR (Register 100005592, no coordinates) | Encyclopedia of Arkansas: a one-story concrete-block gym of 1956, built by Vance Crow and Bea Stuart, the last building left of the Snowball School | Not added: a plain 1956 block gym, with no position; judged not worth the trip |
| Richard Beard House | Hillsboro, Pocahontas County, WV (Register 02000255) | On the Register list with no coordinates (address restricted) | A source saying it can be seen from a public road, and a position |

## Tips
- The Commons caption of the print shop photograph ("Pocahontas Times printing shop.jpg") says it is now an antiques shop and museum; a source for that would let the entry say so and perhaps give hours.
- Bhamwiki answers 403 to `page.py` but the web fetch tool reads it.
