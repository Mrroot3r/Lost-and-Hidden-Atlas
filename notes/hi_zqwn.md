# hi_zqwn: Hawaiʻi Island: parks, plantation and Hilo houses
state: Hawaii
region: hi
date: 2026-11-29
places: 11
file: data_hi_zqwn.py

## What this batch is
Eleven places in Hawaiʻi County, chosen from the National Register listings the Atlas lacked (`tools/gaps.py hi "Hawaii"`) with a source that could be read: ʻĀinahou Ranch house, the Āhole hōlua slide, the Puna-Kāʻu coast district, Kamehameha III's birthplace, the Guard house and Williamson house in Hilo, Waimea School Building N, the Hind residence in Hāwī, Keolonāhihi park, and the Hilina Pali and Mauna Loa park roads. Facts come from the Park Service records and forms (`form.py`), Wikipedia (`wiki_raw.py`), NPS and state park pages (`page.py`) and web search results quoting NPS release pages. Not checked: interiors, who owns the private houses now, whether the public may reach ʻĀinahou or Āhole, hours, and what survives at each village in Puna-Kāʻu. Pins: Āhole, Williamson, Waimea, Hilina and Mauna Loa show something plausible on the aerial; Ainahou, Guard, Hind, the birthplace and Puna-Kāʻu are `area` pins (the Puna-Kāʻu aerial tile failed to download and was not retried). Several Register points fell in woods or orchard.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Chee Ying Society | Honokaʻa (HI 24) | Register 78001014, 1907 Chinese society building; the form is photographs only | A readable source and a pin |
| Bond District (Bond house and workshop, Kohala) | near Kapaʻau | Register 78001016, 1841–1872 missionary compound; Kalahikiola Church is already on the Atlas | A text description; form is photographs only |
| ILWU Jack Wayne Hall | Honokaʻa | Register 100001917, 1954–58, architects Yamane and Onomura | Whether its style is modernist (not wanted) |
| Hill, Moses, Henderson, Parker, Lyman and Truslow houses | Hilo (Halaulani Place area) | Register 11000055–60; Williamson house is on the Atlas | Forms read only for Williamson and Guard |
| Pua Akala Cabin; Ainapo Trail | Hawaiʻi Volcanoes NP | Register 09000845; 74000290 (Mauna Loa summit trail, form is one photo sheet) | Any text source |
| Tong Wo Society Building | Halawa | Register 78001011; the form read is for a Honolulu building | The right location and form |

## Tips
- The NPS URLs guessed from memory (`planyourvisit/hilina-pali-road.htm`) were all 404; a web search found the live pages.
- Many Hawaii County Register forms are photograph sheets with no text: pick listings by checking `form.py`'s character count first.
- `photo_find.py` printed no sheet for the Āhole, Guard and Hind places (it records none by itself).
