# saranaccure_defw: Saranac Lake cure cottages, New York
state: New York
region: adk
date: 2026-12-17
places: 20
file: data_saranaccure_defw.py

## What this batch is
Twenty places in Saranac Lake, New York (Franklin and Essex counties), from the Register's Saranac Lake Multiple Property Submission of 1992 and two later listings: cure cottages the Atlas did not have (Seeley 1890, Ryan 1893, the Barngalow and the Larom-Welles Cottage, Distin, Feustmann, Dr. A. H. Allen, Sloan, Magill, Witherspoon, Stonaker, Walker, Peyton Clark, Hill and Lane cottages), the Cottage Row and Helen Hill historic districts, the Mary Prescott Reception Hospital, William Morris's Camp Intermission on Lake Colby (now the unused mansion at DEC's Camp Colby), and the 1932 Chester Valentine House, a Sears "Strathmore" kit house. Read from Wikipedia (wiki_raw.py), the Park Service records on NPGallery (address, style, architect or builder, years), the Register forms for the Valentine house and the Helen Hill district (both have text layers), the Historic Saranac Lake wiki (localwiki.org/hsl, read with the web fetch tool) and the Adirondack Daily Enterprise (2016) on Camp Colby. Not checked: the 1992 forms themselves (NPGallery holds only the 22 KB placeholder for each), brick on any cottage but the Valentine house, the visiting times of the Cure Cottage Museum at 103 Helen Street, whether visitors may enter the Camp Colby grounds, and the exact house for the Distin, Magill and Stonaker pins (area pins).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Radwell Cottage | 178 Charles Street, Saranac Lake | Register 92001456; built before 1896 by Branch and Callanan; a registered private sanatorium and boarding cottage from 1922 (Mrs. Sarah Radwell); Wikipedia and the Historic Saranac Lake wiki read | Left out only to keep the batch short; ready to write |
| Highland Park Historic District | Park Avenue from Military Road to 170 Park Avenue, Saranac Lake (Essex County side) | Register 92001474; 17 houses 1896 to 1930, most with cure cottage features; William L. Coulter named in the record | A source beyond the Wikipedia stub; the district's bounds on the ground |
| Other Saranac Lake MPS cottages | Saranac Lake | Register rows with addresses for Baird, Ellenberger, Feisthamel-Edelberg, Freer, Hathaway, Hillside Lodge, Hopkins, Larom, Leis, McBean, Morgan, Musselman, Pomeroy, Sarbanes, Orin Savage, Schrader-Griswold, Smith, Wilson, Bogie, Denny, Pittenger, Lent, Partridge, Stuckman, Marvin, Fallon Annex and 43 Forest Hill Avenue cottages; the Historic Saranac Lake wiki has a page for most | Read the wiki page for each; most say little beyond the Register stub |
| Cure Cottage Museum | 103 Helen Street, Saranac Lake | Helen Hill Register form: the upstairs bedroom and porch of the D'Aigneau Cottage Annex (about 1923) are fitted out as a cure cottage museum | Who runs it and when it opens |

## Tips
- localwiki.org (Historic Saranac Lake wiki) refuses the shell; the web fetch tool reads it. Its tag page `localwiki.org/hsl/tags/curecottage` lists 58 cure cottage pages with their addresses. Each cottage page gives the present street number and the old one: the village renumbered, and the Register records carry the old numbers.
- NPGallery's AssetDetail page (`page.py --all https://npgallery.nps.gov/AssetDetail/NRIS/<ref>`) gives style, architect or builder, year and address for every 1992 Saranac Lake listing in one fast call; the 1992 form PDFs are 22 KB placeholders. The 2015 forms (Valentine house, Helen Hill district) read in full through the GetAsset address named on that page.
- The ArcGIS geocoder found every present-day address at score 100; several fall in wooded lots where the house cannot be picked out.
- Wikipedia's point for the Helen Hill Historic District is about 4 km east of the district.
