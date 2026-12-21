# towns_qbmz: Minnesota town centres: Little Falls, Owatonna, Chisholm, Hibbing and Mankato
state: Minnesota
region: mn
date: 2026-12-21
places: 5
file: data_towns_qbmz.py

## What this batch is
Five Minnesota town centres, each one entry of kind town, from the National Register's list of historic districts the Atlas lacked (`gaps.py mn --districts`; 42 of the state's 89 missing districts were marked TOWN CENTRE, and I was shown the first 14). Little Falls (1887 waterpower and lumber boom), Owatonna (county seat and dairy town round Central Park), Chisholm (Mesabi range town rebuilt in brick after the 1908 fire), Hibbing (East Howard Street, built 1919 to 1925 when the mining company moved the town) and Mankato (the surviving north end of Front Street). Every fact comes from the Register nomination forms opened with `form.py`; Little Falls and Mankato also use a sentence or two from their Wikipedia articles, read with `page.py`. Nothing was read through the web fetch tool. Not checked: anything on the ground, which shops or offices are open now (the 1980 Mankato form lists 1980 tenants, which I left out), who owns the parking lots, and brick colour beyond the forms' own words (all five are marked `brick='some'` with `bcol='mixed'`: red with buff, orange, brown or yellow). Pins were looked at on the aerial; Owatonna's was moved from the Park Service point onto Central Park with pix.py. No pictures, no architect or date records were added.

Districts set aside: Lanesboro (82002946), Henderson (88002834) and Wykoff (94000831): the forms on file are photograph captions only, with no building years, and Wikipedia's town articles name no district buildings (nosource). Waseca (100004864): form not digitized (nosource). Winona Commercial (98001220): two buildings only, set aside as thin (nosource). Alexandria Residential (90002120): a residential district. Grand Portage National Monument (66000111): a fur-trade site on Ojibwe reservation land. Forestville Townsite (73000976): a state historic site and ghost town beside an existing Atlas entry, better written as a site. I set the last two aside a little quickly, and either could be taken up by a later session.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Wabasha Commercial Historic District | Wabasha, MN (44.38407, -92.03284) | Register form 82003063 holds the 1982 nomination (Cratte's Landing; the Anderson House hotel open since 1856; a hardware store that began as a dry goods store in 1868; 143 West Main a boot and shoe shop 1871 to 1972) and a 2020s amendment, but the scan is doubled and tenants are of 1982 | A second readable source for the buildings and years |
| Hastings East Second Street Commercial Historic District | Hastings, MN (44.74436, -92.85052) | Form 78003070 is 11,000 characters and was not read | Reading it |
| Jordan Historic District | Jordan, MN (44.66532, -93.62565) | Form 80002163 is 6,600 characters and was not read | Reading it |
| Sherburn Commercial Historic District | Sherburn, MN (43.65329, -94.72745) | Form 87001303 is 6,900 characters and was not read | Reading it |
| Cannon Falls Commercial Historic District | Cannon Falls, MN (44.50747, -92.90635) | Form 99001654 is only 1,500 characters | A readable description |

## Tips
- Forms of 1980s Minnesota listings are often only photograph captions (Lanesboro, Henderson, Wykoff, Cannon Falls); check the character count from `form.py` before spending time on a district.
- The pin check says "marked public, but not on mapped public land" for a commercial street; I used `acc='view'` for those, and `acc='public'` only for Owatonna, whose pin is on Central Park.
- `check.py` refuses `brick='yes'` with `bcol='mixed'`: use `'some'` with `'mixed'`.
