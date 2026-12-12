# December 12, 2026: a "leads" session (PROMPTS.md job 3) from the queue (tools/leadq.py), sixteen leads handed out.
# Sources read: National Register records and forms (form.py), Wikipedia read as raw text, the Town of Chase's page,
# Farm Progress (October 2026), Canada's Register of Historic Places, Vancouver Is Awesome, the Tacoma-Pierce County Chamber,
# the Portland Regency's own history page. Pins are address points, each looked at on the aerial (see PIN_NOTES).
from data_b import N
from data_ma import W

BATCH={'key':'leads_tcnk','label':'Leads: Chase stone barn, Tacoma federal building, Portland armory and Vancouver Odd Fellows hall','added':'2026-12-12 07:51'}

def NR(ref,label):
    return ['National Register record: '+label+' ('+ref+')','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]

PLACES=[
N('krause-stone-barn-chase-wi','Daniel E. Krause Stone Barn (Chase Stone Barn)','Chase','wi','landmark','standing',44.71902,-88.17876,'exact','public','drive','','1903',
  'A fieldstone barn of 1903 built for the farmer Daniel E. Krause by the stonemason William (Wilhelm) Mensenkamp, about 100 by 60 feet, with arched entrances at both ends big enough for hay wagons to pass through. The farm left the Krause family in 1920 and had many owners; in the early 1990s the 100-foot north wall began to lean and was pulled back and repaired, and the barn was listed on the National Register in 2000. In 2007 a developer who had bought it sold it to the Town of Chase, which raised money and had it restored by 2014.',
  look='Walls of mixed fieldstones (Farm Progress names granite, quartz, gneiss and gabbro among them) with arched limestone lintels, and the two great wagon arches. Farm Progress quotes the date stone as reading "1903 D.E. Krause architect Wm Mensenkamp mason". The town plans a farm museum in the old stable part; interior not checked.',
  accn='Owned by the Town of Chase, which made the barn the centre of a town park and rents it for weddings, reunions and markets (the town\'s page and Farm Progress, October 2026). 8246 County Road S, Pulaski. A gravel lot lies beside the barn on the aerial. Hours not checked.',
  links=[W('Daniel E. Krause Stone Barn'),NR('00000810','Daniel E. Krause Stone Barn'),['Town of Chase: Stone Barn','https://townofchase.org/?p=1492'],['Farm Progress: Small town steps up to save rare stone-barn treasure (2026)','https://www.farmprogress.com/farm-life/small-town-steps-up-to-save-rare-stone-barn-treasure']],
  th=[44.71832,-88.17923],thn='Gravel lot beside the barn',
  brick='no',arch='Daniel E. Krause',builder='William Mensenkamp',
  archw='Wikipedia: designed by the farmer Daniel E. Krause and built by the stonemason William Mensenkamp; the date stone as quoted by Farm Progress says the same',
  stone='1903 D.E. Krause architect Wm Mensenkamp mason',stonew='Quoted by Farm Progress, October 15, 2026'),
N('federal-building-post-office-tacoma','U.S. Post Office and Federal Building (Court House Square)','Tacoma','wa','civic','standing',47.25299,-122.43745,'exact','open','walk','','1908–1910',
  'Tacoma\'s first federal building, built to hold the post office, the federal court and the custom house. A site was chosen in 1903, but bids were not opened until 1908; William H. Maxwell of Spokane built it of Indiana (Bedford) limestone over a granite base, although local businessmen had wanted local sandstone. Excavation began in August 1908, and the building was formally opened with a public "housewarming" in July 1910, finished four months early. It has been a post office ever since; the Tacoma-Pierce County Chamber says the rest of it, now called Court House Square, has offices, a bar and other tenants.',
  look='A three-storey Second Renaissance Revival block of limestone on a granite basement, with a rusticated ground floor, arched bays, a modillioned cornice and a balustraded parapet. The frieze is cut with the words UNITED STATES POST OFFICE COURT HOUSE AND CUSTOM HOUSE. The post office lobby is open to the public; the rest of the interior not checked.',
  accn='1102 A Street, downtown, at 11th and 12th Streets; a working post office; the rest of the building, Court House Square, is let to tenants. Post office hours were not read from a page of the Postal Service; parking not checked.',
  links=[NR('91000657','US Post Office--Tacoma Downtown Station--Federal Building'),['National Register nomination form (PDF)','https://npgallery.nps.gov/GetAsset/39f0d323-1816-4843-94b5-85193f8c3e18'],['Tacoma-Pierce County Chamber: Court House Square (2023)','https://www.tacomachamber.org/news-and-updates/court-house-square-is-giving-new-life-to-historic-tacoma']],
  brick='no',hours='?',arch='James Knox Taylor',builder='William H. Maxwell',
  archw='National Register record 91000657 names James Knox Taylor; the form says Wm. H. Maxwell of Spokane was the contractor'),
N('portland-armory-milk-street','State of Maine Armory (Portland Regency Hotel)','Portland','mes','hotel','standing',43.65723,-70.25297,'exact','open','walk','','1895',
  'An armory built in 1895 for the Maine National Guard, designed by the Portland architect Frederick A. Tompson, whose big drill hall also served as a civic auditorium (the Maine Music Festival\'s concerts were held there). The Guard left in 1941; the Navy used it as a recreation centre in the Second World War. It was nearly torn down in 1962, was sold and used as a warehouse, and was bought in 1984 and opened as a hotel in 1987.',
  look='A brick building in the Old Port running from its entrance at 20 Milk Street through to Fore Street and Boothby Square. Inside it is a working hotel; its basement lounge is named The Armory. Original interior fabric not checked.',
  accn='A working hotel (the Portland Regency Hotel & Spa), privately owned; the outside is seen from Milk, Market, Silver and Fore Streets. Hours not checked; parking not checked.',
  links=[W('Portland Regency Hotel & Spa'),['Portland Regency: History','https://www.theregency.com/history']],
  brick='?',hours='?',arch='Frederick A. Tompson',archw='Wikipedia: designed by the local architect Frederick A. Tompson'),
N('odd-fellows-hall-vancouver','Independent Order of Odd Fellows Hall','Vancouver','bc','civic','standing',49.28203,-123.11137,'exact','view','walk','','1906',
  'A Romanesque Revival hall of 1906 at Hamilton and West Pender Streets, across from Victory Square, designed by Hooper and Watkins; Canada\'s Register calls it the earliest surviving fraternal meeting hall in Vancouver. The Odd Fellows kept the upper floors, where three lodges met, while the Lyric Theatre opened on the main floor soon after it was built. The lodge sold the building in 1945.',
  look='Two tall storeys and a basement clad in rough-dressed sandstone, with wide voussoirs over the windows and big arched entrances; a cornerstone carved with the date and the Odd Fellows\' three chain links, and the same links on the keystone over the main door. Canada\'s Register says the old lodge room keeps its painted ceiling, wooden floor, wainscoting and Ionic pilasters; Vancouver Is Awesome (2022) says a home-furnishing shop is there now. Interior not checked.',
  accn='505 Hamilton Street, private; look from Hamilton and West Pender Streets and Victory Square.',
  links=[['Canada\'s Register of Historic Places: Independent Order of Odd Fellows Hall','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=6508'],['Vancouver Is Awesome: The Odd Fellows Hall in 1936 and 2020','https://www.vancouverisawesome.com/history/odd-fellows-hall-hamilton-pender-vancouver-photos-5687824']],
  brick='no',arch='Hooper and Watkins',archw='Canada\'s Register of Historic Places: the work of the architects Hooper and Watkins'),
]

PIN_NOTES={
 'krause-stone-barn-chase-wi':'Address point for 8246 County Road S, moved onto the long barn roof seen on the aerial, north of a gravel lot and a playground; the Register list point, by an earlier note, fell on the lot.',
 'federal-building-post-office-tacoma':'Address point for 1102 A Street from the address lookup; the Register list point is about 100 m east.',
 'portland-armory-milk-street':'Address point for 20 Milk Street from the address lookup.',
 'odd-fellows-hall-vancouver':'Address point for 505 Hamilton Street from the address lookup, at the corner of West Pender Street.',
}
