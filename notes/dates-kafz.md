# Dates job, December 18, 2026 (tools/built_kafz.py, tools/facts_chzw.py)

25 places handed out by `built.py next 25`: 6 got dates, 11 recorded as looked (no date in the sources read), 4 recorded as "later" (Park Service pages answered HTTP 503), 4 not reached. None was marked "Seems impossible".

**Dated**
- St. Anne's, Fall River: work begun on the upper church July 17, 1902, dedicated July 4, 1906 (Wikipedia); the 1891 start of the complex (lower church) is in the note.
- Old Stone Church, West Boylston: dedicated May 19, 1892 after a fire damaged the interior before the March 17 date (Wikipedia). Facts: fire "1890 replaced; 1892 damaged". No start.
- Oak Tower, Kansas City: ground broken 1917, completed 1920 (Wikipedia); the write-up's "1919 or 1920" is in the note.
- Georgia State Capitol: completed March 1889 (Wikipedia). No start.
- Arrowrock Dam: work began early 1912, completed 1915 (Wikipedia, ASCE marker via HMdb); the infobox's 1911 start is in the note.
- Lahontan Dam: construction began 1911, completed 1915 (Wikipedia).

**Looked, none** (years only, or nothing): South Gilboa station, Barrington Woolen Mill, Parson Thorne Mansion, Fort Bridger, Graham-Brush Log House, Waupaca Carnegie library, Crown Point forts, Fourth Ward School, Mosquito School House, Catskill Game Farm, Atlantic Union College.

**Later** (page failed): Independence Boulevard Christian Church, Pectol-Works House, Peabody College, Danascara Place (npgallery / Park Service records answered 503). Lahontan's Park Service record also failed; Wikipedia was used.

**Not reached**: Schine Memorial Hall, Miller Brothers 101 Ranch, Reader Rock Garden, St. Helena Carnegie Library.

**Hesitations**
- Wikipedia returned HTTP 429 when asked in quick succession; spacing requests a few seconds apart fixed it.
- `page.py -g` showed nothing for some pages whose text did hold dates; `page.py --all` piped through grep read them.
- Arrowrock and Oak Tower have year-only ends, so their build times are ranges.
