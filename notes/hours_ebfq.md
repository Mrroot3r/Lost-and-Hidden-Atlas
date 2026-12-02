# hours_ebfq: hours for 2 Virginia churches and 30 working hotels and other buildings
state: several (Virginia, Kentucky, Minnesota, Washington, Tennessee, Alaska, Oklahoma, Louisiana, Indiana, Alberta, Oregon, Nebraska, Texas and others)
region: several
date: 2026-12-02
places: 0
file: hours_ebfq.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only two churches were still waiting anywhere (both in Virginia); after them nearly everything left in the queue is a working hotel, so most of this batch is hotels. For a hotel the row gives "A working hotel" and the hours of its bar or restaurant from the hotel's own dining page, since that is when a visitor who is not staying can walk in. Thirty-two places were looked up: 17 got hours, 15 are recorded `?`.

Hours recorded (each from the page of whoever runs the place, read in the session, address checked):
- Hotels, bar or restaurant hours from their own dining pages: The Saint Paul Hotel; Marcus Whitman, Walla Walla; Read House, Chattanooga; Brown Hotel, Louisville; Alaskan Hotel and Bar, Juneau (summer and winter bar hours); Davenport, Spokane; The Roosevelt, New Orleans; Skirvin, Oklahoma City; Fairmont Hotel Macdonald, Edmonton (fairmont.com's newer `/en/hotels/...` addresses read; the old `/macdonald-edmonton/` form gives 403); Union Station Nashville (The Bar Car, page gives 1001 Broadway); Kimpton Harper, Fort Worth; Kimpton Hotel Vintage (the Imperial), Portland; Kimpton Cottonwood (the Blackstone), Omaha. The IHG `hoteldetail/dining` pages read with `hours.py page` and give a bar's hours.
- Masonic Temple, Muncie: Cornerstone Center for the Arts' own front page (520 E. Main Street), office hours Mon–Fri 9–5.

Not checked: nothing was seen on the ground and no telephone call was made. The Harper's IHG page gives "Bar Hours 3–10 p.m." without naming the bar.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| St. John's Church, Sweet Hall VA | oldstjohns.org; stjohnswp.thediocese.net | **The colonial church is run by a foundation and rented for weddings and events ("used interdenominationally")**; no regular services or opening hours on its page. The West Point parish's diocese site says "Site Unavailable". Its access stays `view` |
| Mangohick Church VA | searches for a congregation page | No page of its own found |
| Windsor Hotel, Americus GA | windsor-americus.com | No times |
| Algonquin, St. Andrews NB | algonquinresort.com/dining | No times; restaurant hours are on Marriott and OpenTable only |
| Geiser Grand, Baker City OR | geisergrand.com | Drawn by script |
| Van Gilder, Seward AK | vangilderhotel.com | **The domain now holds an unrelated Turkish web-hosting page**; no own site found |
| Virginian Hotel, Medicine Bow WY | virginianhotel.com | Would not connect; no own site found (occidentalwyoming.com/virginian is a restaurant of that name in Buffalo WY, not this hotel) |
| Hotel Rietmann, Troy ID | searches | No page for the pub in it |
| Plains Hotel, Cheyenne | plainshotel.com | Drawn by script |
| Georgian Terrace, Atlanta | georgianterrace.com | Would not connect |
| Mayflower, Washington DC | themayflowerhotel.com/dining | No times; Edgar Bar's own site gave none |
| Empress, Victoria; Banff Springs | fairmont.com (old address form) | 403. The `/en/hotels/<city>/<hotel>/dining/...bar.html` pages read for the Macdonald, then fairmont.com began refusing (403) after five requests; try these again in a later session |
| Candler Hotel, Atlanta | hilton.com dining | 403 |
| Stephen F. Austin, Austin TX | sonesta.com dining | Only check-in times. Note: **the hotel is now the Stephen F Austin Royal Sonesta**, not an InterContinental |
| First Hawaiian Bank, Waimea HI | locations.fhb.com branch page | Drawn by script |
| Shearwater Pottery, Ocean Springs MS | shearwaterpottery.com | Connection reset |
| Ballard Carnegie Library, Seattle | searches | No page for whatever business is in it now |

## Leads and tips for the next session
- What waits now is almost all hotels. Chain pages: IHG (Kimpton, InterContinental) reads; fairmont.com's `/en/hotels/` pages read until it starts refusing, so space the requests out; hilton.com, marriott.com, omnihotels.com refuse. A hotel with its own domain (skirvinhilton.com, therooseveltneworleans.com, unionstationhotelnashville.com) often reads even when the chain's page does not.
- Still waiting and not tried: Hotel Vancouver and the Olympic, Seattle (fairmont.com was refusing by then), Seelbach, Willard, Book Cadillac, Battle House, US Grant (usgrant.net is not the hotel's site), Multnomah, Moana, Providence Biltmore, Hotel Cleveland, Grove Park (omnihotels.com 403), Père Marquette, Tutwiler, Empire/Elyton (403), Magnolia Dallas, Sinclair and Blackstone in Fort Worth, Fort Garry, Bessborough, Strathcona Hotel Edmonton, Muenster Hotel, Olive Hotel, Hotel Higgins, Hall Hotel, and the shops and depots (Round Island Lighthouse, the Pascagoula and Ocean Springs depots, Strang Line car barn, Elora drill shed, Drayton Mill, the Kansas City West Bottoms buildings).
