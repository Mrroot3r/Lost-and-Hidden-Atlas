# sanat_txok_xhhe: Tuberculosis sanatoriums, Texas and Oklahoma
state: Oklahoma, Texas
region: ok, tx
date: 2026-12-08
places: 4
file: data_sanat_txok_xhhe.py

## What this batch is

Four tuberculosis sanatoriums in Texas and Oklahoma, none on the Atlas before: the Eastern Oklahoma Tuberculosis Sanatorium at Talihina (National Register district, empty since the state veterans home there closed in October 2023), the Western Oklahoma Tuberculosis Sanatorium at Clinton (now the Clinton Veterans Home), Texas's first state sanatorium, Anti-Tuberculosis Colony No. 1 at Carlsbad (later McKnight State Tuberculosis Hospital, now a state institution; entered at its 1997 marker on US 87), and the Hendricks-Laws Sanatorium in El Paso (1914; later the Roger Bacon Franciscan Seminary). Sources: the National Register record and 2010 nomination form for Talihina (10001008, read as text), the 2011 Eastern Oklahoma Tuberculosis Sanatorium site by Stacey and Kelly Bayles, KGOU (2023) on the closing, Asylum Projects, Abandoned Oklahoma, the Encyclopedia of Oklahoma History and Culture, the Oklahoma Department of Veterans Affairs page for Clinton, the Handbook of Texas (Sanatorium, Texas), the Texas Historical Commission's marker records, El Paso Community College's borderlands article and DigiE. Every pin was looked at on the Esri aerial; Talihina's was moved from a geocoded road onto the campus inside the Register form's UTM corners. Not checked: what the state means to do with the Talihina campus after 2023; which sanatorium buildings still stand at Clinton (one blog says many were to come down) and at Carlsbad; which part of the El Paso complex is the 1914 building and what it is used for now; red brick everywhere but Talihina; no hours apply (none of the four opens to visitors).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Talihina Indian Hospital (Choctaw-Chickasaw Tuberculosis Sanatorium) | Talihina, Oklahoma, near the Choctaw Nation Health Care Center (about 34.756, -95.083) | First sanatorium 1917 (wood frame); 1937–38 hospital by Schmidt, Garden and Erickson, built by local Choctaw labour with Buffalo Mountain materials under the WPA; 225 beds; Choctaw Nation managed it from 1985; Building 201 vacant, asbestos cleanup planned (Choctaw Nation brownfields page, 2026) | A Native American site managed by the Choctaw Nation, which does not invite visitors on that page: left out under the reservation-land rule; the exact building |
| American Legion Memorial Sanatorium (Kerrville VA Medical Center) | Legion, Kerrville, Texas | Begun 1920 by the Benevolent War Risk Society; first TB patients June 22, 1921; US Veterans Bureau from 1923; general hospital from 1960 (Handbook of Texas) | Whether any 1920s building survives (the VA calls it a modern seven-storey centre; a 1947 building replaced the first); Kerrville National Cemetery adjoins it (open sunrise to sunset) but no source ties it to the sanatorium |
| Kerrville State Sanatorium for Negroes (Kerrville State Hospital) | Kerrville, Texas | Mountain Park Sanatorium 1915, Thompson Sanatorium 1917–1936, state sanatorium for Black patients from June 1, 1937 to 1949, then Kerrville State Hospital (Asylum Projects) | Which buildings of 1915–1949 survive; the Handbook entry would not open (client error twice) |
| El Paso Sanatorium | 1109 North Cotton Street, El Paso | Built 1910; "now an apartment house" (El Paso Community College borderlands article, undated) | A dated second source that it stands; a pin on the building |
| Hilltop Tuberculosis Sanitorium | 11425 Leopard Street, Corpus Christi (Calallen) | Nueces County's sanatorium: a rest home of shacks from 1943, a six-wing 100-bed hospital opened 1953, closed 1968, Hilltop Community Center since 1977 (THC marker 2013; Caller-Times) | Its style: a 1953 hospital may be mid-century modern and so not wanted; not looked at |
| Oklahoma sanatorium for Black patients, Boley | Boley, Oklahoma | Completed 1923; patients moved to Talihina in 1925 (Asylum Projects) or to Clinton in 1931 (the Talihina Register form), and the building became the boys' training school, then John Lilley Correctional Center in 1983 (Asylum Projects) | Whether the 1923 building stands inside the prison |
| East Texas Tuberculosis Sanatorium | Tyler, Texas | Camp Fannin's army hospital bought 1947; most barracks pulled down in 1957 for a six-storey hospital; now UT Health Science Center (Handbook of Texas) | Probably nothing old left; not worth more time |
| Homan Sanatorium and Southwestern General Hospital | El Paso | Homan Sanatorium was the Albert Baldwin Health Resort of 1907 (EPCC); a state marker "Southwestern General Hospital" is at 31.7837, -106.4740 | Whether anything stands; the marker text could not be read (HMdb 403, Historical Marker Project page empty) |

## Tips

- The Handbook of Texas reads with the web fetch tool at `tshaonline.org/handbook/entries/<slug>` found by a web search limited to tshaonline.org; some entries (kerrville-state-hospital, southwestern-general-hospital-el-paso) failed with a client error and the tool refuses a second try soon after. The shell cannot reach tshaonline.org at all.
- The Texas Historical Commission's atlas (`atlas.thc.texas.gov/Details/<number>`) reads with the web fetch tool and gives the marker text, address and year; its coordinates are often blank. The Atlas's own marker file (`build/pock/tx.json`, key `m`) held the HMdb positions for Texas markers when HMdb itself answered 403.
- Register form UTM corners settle a district whose street address geocodes badly: Talihina's address fell 1.4 km off, on houses.
- facts.py crashed with a JSON error while another helper's build was writing build/sites.json; waiting and running it again worked.
