# winnebago_il_dzth: Illinois: Winnebago County
state: Illinois
region: il
date: 2026-12-31
places: 21
file: data_winnebago_il_dzth.py

## What this batch is
21 places in Winnebago County (Rockford, Roscoe, Rockton, Pecatonica), mostly from the National Register listings the Atlas lacked, plus
Rockford's 7th Street depot from the city's landmark list. Facts are from the state's scanned nominations (tools/form.py says they hold no
text; downloaded and read with tesseract), the City of Rockford's landmark PDF (rockfordil.gov, DocumentCenter/View/518), Wikipedia and
museum or tourism pages. Every pin was looked at on Esri's aerial (April 2025; Pecatonica July 2021), the Roscoe bridge on bare-ground LiDAR.
Not checked: interiors, visits on the ground, trail parking at the Roscoe bridge, the Greenwood Cemetery's hours, whether the Graham-Ginestra
House still opens as a museum, present use of the depot and the old Y.M.C.A. The Midway Theatre's "unused" comes from an undated news story
(about 2015), so it is marked mixed. rockrivercurrent.com answered 403 and was left alone.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Amos Catlin Spafford House | 501 N Prospect St, Rockford (42.27225, -89.06587) | Register 80001425: yellow brick Italian villa of 1863 with a tower; private, seen through trees | Write up; a picture shows little from the street |
| Lysander Jacoby House | 2 Jacoby Pl, Rockford (42.28663, -89.06181) | Register 82002607: 1865 Italian villa with a three-story tower | Write up; hidden by trees |
| Emerson-Keith House | 420 N Main St, Rockford | Register 100008488: 1914 Tudor Revival | Write up |
| Charles Lundberg House | 946 N 2nd St, Rockford | Register 08001251: 1915 stone house with green tile roof, Frank Carpenter | Write up |
| Rockford Elks Lodge | 210 W Jefferson St, Rockford | Register 05000113: 1912, Lawrence Buck | Write up |
| Rockford Morning Star Building | 127 N Wyman St, Rockford | Register 99000972: 1927 | Write up |
| Ziock Building; Barber-Colman works; St. Thomas High School; Rockford Brass Works; gas company meter shop | Rockford | Register 11000246, 06000674, 100002826, 100007583, 100010211 | Check standing and write up |
| Anderson Building; Times Theatre; Coleman and Barnes houses (Burpee); John Erlander Home; Midtown's Shumway Market | Rockford | City landmark list gives dates and history | Write up |
| Chick House | 119 S Main St, Rockford | Register 97000031: 1857 hotel, city-owned in part; a 2025 search result spoke of apartment plans | Check its state, write up |
| Faust Hotel; painted tower house at about 326 S 3rd St | Rockford | East Rockford and Haight Village districts | Identify and write up |
| Christenson-Anderson Farm; Indian Hill Manor | Durand; Kishwaukee Road | Register 100007586 (no scan), 01000667 | Read and write up |
| Rockton houses, Talcott Library (1888), Congregational Church (1848) | Rockton | HARGIS 122725, 122458; Rockton Historic District 78001202 | Write up |
| Old Round Barn (1910) | Atwood Road (42.4014, -88.9606) | HARGIS 305424 | No barn at the survey point on the April 2025 aerial |

## Tips
- The City of Rockford's landmark PDF gives a paragraph on each of about 30 landmarks; read it with tools/page.py --all -n 200000.
- tools/gaps.py county listing pictures: the Wikipedia county list names a Commons picture for almost every Winnebago listing.
- tools/photo_find.py signs in and is not rate limited as bare requests are; its fetch() can get a listing's picture for a first look.
