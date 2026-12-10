# Architects run, December 10, 2026 (archs_rbbp)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of the write-ups named anybody, so every row comes from the place's own sources, read with page.py and form.py (Wikipedia, the Park Service's records and nominations, the Canadian Register, a Carnegie library project page, HMdb, museum and parish pages).

- Got a name: 9.
  - An architect (7): austin-state-hospital-old-main (Charles Payne), boulevard-diner (Worcester Lunch Car Company), lahave-islands-marine-museum (Thomas Hemeon; builders Boehner Brothers), 14th-regiment-armory-brooklyn (William A. Mundell), eureka-carnegie-library-ut (Watkins & Birch), winterset-carnegie-library-ia (Frank E. Wetherell; contractor Kale & Lewis), overholser-mansion-okc (W. S. Matthews).
  - A builder only (2): machias-railroad-station (Howard Varney, contractor), waldo-water-tower (Finton Construction Company; Tifft Construction Company).
- Recorded as looked, nobody named: 21 (santa-clara-hydro-plants-veyo, moulin-du-petit-sault-lisle-verte, meridian-bridge-yankton, christ-church-cooperstown, sierra-silver-mine-tour-wallace, redfield-state-hospital-granite-hall-sd, lock-64-clyde, new-manchester-mill, swinburne-island-quarantine, slingerlands-freight-station, holy-trinity-church-weston-mo, brush-carnegie-library-co, erie-canal-village-rome, ridenour-baker-grocery-building-kc, densmore-church, old-gray-county-courthouse-cimarron-ks, carnegie-library-swissvale, ray-brook-state-sanatorium-ny, brooksbrae-brick-works-ruins, massie-wireless-station-east-greenwich, lomaland-point-loma-nazarene).
- Later: 0. Wikipedia answered HTTP 429 for four pages on the first pass (Overholser Mansion, Massie Wireless Station, Waldo Water Tower, 14th Regiment Armory); all four opened on a second try a few minutes later.
- Facts recorded along the way (tools/facts_njhp.py): style for three places and built_as for the LaHave museum, each from the same source as the name.

Places where I hesitated:
- machias-railroad-station: Wikipedia's side box reads "Architects: Varney, Howard", which looks like a person. The nomination's Architect/Builder line reads "Varney, Howard, Contractor" and its text says Jonesboro contractor Howard Varney built it, so he is recorded as builder, with no architect.
- waldo-water-tower: the Park Service record puts "Tifft Const. Co." in its architect field; the nomination says the Finton Construction Company were the contractors and only mentions Tifft (of Buffalo) in a footnote, without saying what it did. Both kept as builders; nobody recorded as architect.
- boulevard-diner: the Worcester Lunch Car Company made the diner; recorded as architect, as Wikipedia's side box has it and as the Miss Worcester row already does. A person may prefer it as builder.
- austin-state-hospital-old-main: Charles Payne is from Wikipedia's side box for the 1857 listing; the article's text does not repeat it (Samuel Sloan and others appear only in the Kirkbride navigation box and are not recorded).
- lahave-islands-marine-museum: the Canadian Register calls him "local architect Thomas Hemeon"; the Atlas's St. John Evangelist entry nearby calls a "local carpenter Thomas A. Hemeon" its builder. Probably one man, but no source read here says so, so no line was added to `SAME`.
- old-gray-county-courthouse-cimarron-ks: the nomination says the architect is unknown and only suggests John Opp might have designed it. That is a guess, so the place is recorded as looked.
- massie-wireless-station-east-greenwich: "built by Walter Wentworth Massie", the radio pioneer who owned it, and nobody else is named, so it is recorded as looked.
- overholser-mansion-okc: the Oklahoma Historical Society says Matthews "supervised the construction and furnishing"; Wikipedia says he designed it.

Not checked: lomaland-point-loma-nazarene covers several Theosophist buildings; neither source names an architect for any of them, but a fuller history of Lomaland might.
