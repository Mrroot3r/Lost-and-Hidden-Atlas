# later_typq: the later pile, through the owner's Chrome (December 21, 2026)

A scheduled run of job 13. Twelve places whose pages would not open for the dates and architects jobs were tried again in one tab of the owner's Chrome, read only. No new places, no pins, no text about places. Files: `tools/built_typq.py`, `tools/archs_bmfz.py`, `tools/facts_cdkf.py`.

Fifteen addresses were tried: eight opened and were read, two opened as a PDF whose text the browser tools could not read, one did not finish loading in one try, one was the site's own "page not found" page, one was the site's own 404 page, one answered "Access denied", and one showed a robot check. **Robot check:** fortwiki.com ("Just a moment... Performing security verification"), left alone. No page asked for a sign-in or told the session to do anything. One page (lakegeorgechamber.com) showed a cookie banner; it was not touched.

## Dates (6 places: 1 got dates, 2 looked, 3 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| heritage-hall-sait-calgary | historicplaces.ca place-lieu.aspx?id=9080 | yes | **work begun 1921, completed 1922**, years only: the Register's construction dates and "built between 1921 and 1922". Material brick and sandstone, 3 floors, style Collegiate Gothic |
| | sait.ca/news/link-magazine/2022/02/heritage-hall-stands | the site's own 404 page | the write-up's January 1921 and September 1922, which came from this page, are kept in the row's note |
| garrison-hill-tower-dover | en.wikipedia.org/wiki/Garrison_Hill_Park_and_Tower | yes | looked: years only (wooden observatory 1880, burned 1911; steel tower erected 1913, taken down 1990; present tower built 1993) |
| | dover.nh.gov, library page on the tower | yes | the same three towers, years only |
| kamehameha-v-post-office-honolulu | en.wikipedia.org/wiki/Kamehameha_V_Post_Office | yes | looked: "built by J.G. Osborne in 1871"; material concrete block, style Neoclassical |
| carrizozo-womans-club-nm | en.wikipedia.org/wiki/Carrizozo_Woman%27s_Club | yes | "constructed in 1939", no dates |
| | npgallery.nps.gov/NRHP/GetAsset/NRHP/03000995_text | a PDF in Chrome's viewer; no text could be read | later (its second, so it rests) |
| madison-parish-courthouse-tallulah | npgallery.nps.gov/AssetDetail/NRIS/89000044 | no: did not finish loading in one try | later (its second, so it rests) |
| van-vleeck-house-lansingburgh | npgallery.nps.gov/GetAsset/37ad4b0a-fc18-45fe-8e3a-d1e19346780e | a PDF in Chrome's viewer; no text could be read | later (its second, so it rests) |

## Architects (6 places: 0 got a name, 3 looked, 3 later)

| Place | Page tried in the browser | Opened? | Recorded |
|---|---|---|---|
| parlin-orendorff-oliver-plow-building-kc | theclio.com/tour/3025/7 | yes | looked: built 1898 by the company, names no architect or builder; 6 floors, built as a factory, distribution center and offices |
| mountainside-free-library | lakegeorgechamber.com blog post | yes | looked: "founded in 1894 and built in 1904", names nobody |
| greensboro-carnegie-negro-library | en.wikipedia.org/wiki/List_of_Carnegie_libraries_in_North_Carolina | yes | looked: the row says built 1924, now part of Bennett College; names nobody |
| pennsylvania-state-arsenal-harrisburg | fortwiki.com/Pennsylvania_State_Arsenal | no: robot check | later (its second, so it rests) |
| tremont-nail-factory-wareham | theweektoday.com article 157607 | no: "Access denied. You are not authorized to access this page." | later (its second, so it rests) |
| whiting-carnegie-library | whiting.lib.in.us/library-history | the site's own "Page not found" page | later (its second, so it rests): the page is gone, not blocked |

## Not checked

- Nothing was read beyond the pages listed. The dates and "looked" rows rest on those pages alone.
- Heritage Hall's row carries bare years from the Canadian Register; the month-level dates in the write-up could not be read again because the SAIT page is gone.

## Tips for the next session

- **npgallery PDFs cannot be read this way.** A National Register form (`GetAsset/...`, `..._text`) opens in Chrome's PDF viewer and the page-text tool finds no text in it, so the browser is no better road to a nomination form than the shell. Places whose only unread source is such a PDF will fail here every time.
- fortwiki.com shows a robot check to the browser; theweektoday.com refuses the article outright.
- whiting.lib.in.us/library-history and the SAIT Link magazine article no longer exist; those source links on the two places are dead.
- Wikipedia opened every time (the earlier failures were rate limits from the shell).
