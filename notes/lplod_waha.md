# lplod_waha: Lodge halls, Washington, Hawaii and Alaska
state: Washington
region: wa
date: 2026-12-23
places: 29
file: data_lplod_waha.py

## What this batch is

Twenty-nine lodge halls in Washington State, from Wikipedia's lists of Masonic, Odd Fellows, Elks and Grange buildings (list pass). Read from 19 National Register forms (three of them forms for whole downtown districts), the Wikipedia articles, HistoryLink, Seattle's landmark papers, the Kittitas County museum's walking tour and the owners' own pages. Hawaii's one row (Hilo) was already on the Atlas. Alaska's one row (Fairbanks) is gone.

What was not checked:

- Brick colour where no source gives one: Hoquiam ("Rugby brick"), Kirkland, Port Angeles (both), Yakima, Bremerton, Olympia, Colville, Vancouver, Auburn, Ellensburg, Everett, Seattle's Odd Fellows Hall. All say "not checked".
- Who is in the buildings today: tenants named in Bellingham, Carnation, Colville and Seattle's Odd Fellows Hall come from Wikipedia or Clio and may have changed.
- Hours for Hotel Maison, Washington Hall, the Stanwood hall and Seattle's Odd Fellows Hall: no page read gives any.
- Burton and Vashon's Odd Fellows Hall: no source read says what the walls are.
- No source read names mutules, guttae or triglyphs on any of them. Centralia's Doric columns are a reason to look.
- Sources disagree: Bremerton's first architect (Wikipedia: Joseph Wohleb; the form: not identified), Colville (Wikipedia lists the contractor as the architect), Green Lake (1921 or 1924). Both versions are given.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Fairbanks Masonic Temple | Fairbanks, AK | Register 80004568, 809 First Avenue, 1908. Gone, 2018: Wikipedia says the roof collapsed on March 17, 2018 and it was pulled down the next day | Nothing: gone |
| Waitsburg Grange No. 1 | Waitsburg, WA | Hall of 1938 on Highway 12 (928 Preston Avenue, about 46.26987, -118.14082, a long blue-green roof by the river). Three Granges built the floor first and held dances on it to pay for the rest; flooded in 1996; sold in 2015 and remodelled, with the Grange still allowed to use it (Waitsburg Times, 2015 and 2017). Washington's first Grange, 1873 | Its look today and its wall material; the newspaper's site opens only with the web fetch tool |
| Elks Temple | Ellensburg, WA | 1923, by Charles I. Carpenter of Spokane; in the downtown district form 77001341 and the county museum's tour | Address, pin, description |
| IOOF Building | Ellensburg, WA | 1913, on the same tour | Address, pin, description |
| Elks Lodge (Centralia Square) | Centralia, WA | 201 South Pearl Street, 1919-20, Mission Revival, by Joseph Wohleb; now an antique mall and hotel; described in district form 03000164 | Pin, hours |

## Tips

- Some Register forms answer with a placeholder at `pdfhost/docs/NRHP/Text/<ref>.pdf` (99000917, 90001639, 88000690). `https://npgallery.nps.gov/NRHP/GetAsset/NRHP/<ref>_text` gave the full text of all three.
- Wikipedia's points for Washington towns were 50 to 200 meters off for Yakima, Cheney, Carnation, Stanwood, Farmington, Hoquiam, Bremerton and Bellingham. OpenStreetMap's building outlines with addresses settled them.
- seattle.gov, historylink.org, pcad.lib.washington.edu, kchm.org and waitsburgtimes.com cannot be reached from the shell; the web fetch tool reads them. Seattle's landmark nominations (PDF) give architect, brick and dates in full.
- Left out because the list barely knows them: Odd Fellows halls in Aberdeen, Port Angeles, Selah and Toppenish.
