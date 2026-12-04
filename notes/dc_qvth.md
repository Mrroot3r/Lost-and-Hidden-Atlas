# dc_qvth: Washington, D.C.: a third scatter, from Tenleytown to the Southwest waterfront
state: District of Columbia
region: dc
date: 2026-12-04
places: 13
file: data_dc_qvth.py

## What this batch is
Thirteen National Register listings the Atlas lacked, from Tenleytown to the Southwest waterfront: the National Cathedral, the Marine Barracks, the Central Heating Plant, Dorsch's bakery, the Terminal Refrigerating warehouse (now the Museum of the Bible), the Old Korean Legation, Lincoln Congregational Temple, Friendship Baptist (Blind Whino), the Bon Secours convent, Old Engine Company 26, Meridian Hill Park, Memorial Bridge and the Cuban Friendship Urn. Facts come from the Park Service record and registration form (tools/form.py) and Wikipedia raw text; the cathedral's hours from its own page. Not checked: hours for the Museum of the Bible, the Korean Legation and Meridian Hill Park (their pages showed none to page.py), the Marine Corps page (403), present use of the convent, Engine 26 and the Blind Whino building, and who manages Memorial Bridge. Pins were looked at on the aerial; the convent's pin was moved 200 m south to OpenStreetMap's point, where the green tile roof shows. Brick: from sources or photographs opened (Lincoln Temple red, convent buff, Terminal Building dark red, Friendship painted, heating plant buff).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Chinese Legation | Washington, DC (38.91721, -77.04366) | Listed on the National Register in the 2020s (100010419); the form is not digitized | A readable source for its history |
| Main Sewerage Pumping Station | Washington, DC (38.87755, -77.00356) | 1903-1908 Beaux Arts, C.A. Didden and Son with Oscar Vogt; the Atlas's main-pumping-station-dc may be the same building | Whether the two are one (pins 400 m apart) |
| Wetzell-Archbold Farmstead | Washington, DC (38.91329, -77.08190) | Listed 1991 (91000395) | Its form held only a placeholder |

## Tips
- tools/form.py reads the newer DC forms well, but listings of the last few years (1000... numbers) often have no digitized form; use Wikipedia for those.
- The Register list's coordinate was 200 m off for the Bon Secours convent and 700 m off for the Central Heating Plant; check an address with tools/geo.py or nom.py before trusting it.
- Museum and cathedral hours pages are drawn by script; page.py gave the cathedral's calendar but not the museums'.
