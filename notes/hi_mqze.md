# hi_mqze: Honolulu, Maui and Hilo
state: Hawaii
region: hi
date: 2026-12-01
places: 10
file: data_hi_mqze.py

## What this batch is
Ten places on Oʻahu and Maui, drawn from the National Register listings the Atlas lacked (`tools/gaps.py hi`): on Oʻahu the Moana Hotel, Our Lady of Peace Cathedral, Kaumakapili Church, the Bishop Museum's 1890s halls and the Waikiki Natatorium; on Maui Wananalua Church (Hāna), Hale Paʻi (Lahainaluna), the Ket Hing hall in Keokea, the Chee Kung Tong site in Wailuku (gate and foundations) and the Wo Hing hall in Lahaina (burned in 2023, entered as gone). Facts come from the Park Service records (`form.py`), Wikipedia (`wiki_raw.py`), and web-search results that quote managers' pages (Bishop Museum, the cathedral parish, Hale Paʻi). Not checked: interiors; whether the cathedral has reopened (closed April 21, 2025 for a year or more); Hale Paʻi's current hours (older guides disagree); church service times for Kaumakapili and Wananalua; the exact building on the aerial for Hale Paʻi (pin is area) and Ket Hing. Palace Theater in Hilo was on the Atlas already (hi_sppn) and is set aside as onatlas. None of this batch is on Kauaʻi or Hawaiʻi Island; Hawaiʻi County still has about 18 listings left.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Kaupo School and Keanae School | Maui (20.638, -156.122; 20.853, -156.138) | Register listings of 2000 with Wikipedia articles | A source on what stands and access |
| Kawailoa Ryusenji Temple | Haleiwa, Oʻahu (21.607, -158.081) | Register listing 78001019 | A readable source |
| Pahukini and Leleahina heiau | Kailua and Kāneʻohe, Oʻahu | Register listings 72000426 and 73000672; no Wikipedia article under those titles | An opened source on access |

## Tips
- Honolulu County still has about 100 Register listings, mostly houses and military batteries; the Register form text for Hawaii listings is often photo captions only, so Wikipedia and the Park Service record carry the facts.
- `gaps.py` coordinates for some Hawaii listings are far off (Palace Theater, Kaimuki and Makiki fire stations): use Wikipedia's or an address point.
- The Register's point for Kaumakapili Church fell in a car park; the address geocoder (`geo.py`) was right.
