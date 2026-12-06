# December 6, 2026: the daily inbox run. Two places from the twelve form submissions taken this run. The Washington Park
# Lake House in Albany was sent twice from the owner's own phone on December 6, 2026 (tools/inbox.py: "SIGNED by the
# owner's phone"), as "Washington park playhouse", standing and open to the public; that it stands there and can be
# reached is taken as his report from the ground. Its history is from Wikipedia's article on the Washington Park Historic
# District (read as raw text with tools/wiki_raw.py) and The Cultural Landscape Foundation's page on the park (web fetch
# tool). Christ Church United Methodist in Troy is a reader's point sent December 5, 2026 with the single word "Church";
# OpenStreetMap names the building at 35 State Street, and its history is from the Troy Irish Genealogy Society's page on
# the church (web fetch tool; page.py got HTTP 403). Not checked: the Lake House's architect and builder, whether the
# Lake House is ever open inside, the church's service times (no page of the church's own was found), and pictures of
# either (the pictures job does that).
from data_b import N
def L(t,u): return [t,u]
BATCH={'key':'alb_inbox_qmzr','label':'Albany and Troy: places readers sent in','added':'2026-12-06 20:47'}
WPHD=L('Wikipedia: Washington Park Historic District (Albany, New York)','https://en.wikipedia.org/wiki/Washington_Park_Historic_District_(Albany,_New_York)')
TCLF=L('The Cultural Landscape Foundation: Washington Park, Albany','https://www.tclf.org/washington-park-albany')
WPC=L('Washington Park Conservancy: Features & Structures (park hours)','https://www.washingtonparkconservancy.org/?p=24696')
TIGS=L('Troy Irish Genealogy Society: Christ Church – United Methodist','https://troyirish.org/?p=395')
PLACES=[
N('washington-park-lake-house-albany','Washington Park Lake House','Albany','alb','landmark','standing',42.65612,-73.77196,'exact','public','drive','','1929',
  'The building on the shore of Washington Park Lake. The park\'s first lake house, of 1876, was a wooden Stick Style building; in 1929 the city replaced it with this one, which Wikipedia calls a "modern" brick building and The Cultural Landscape Foundation a Spanish Revival boat house. The other early park buildings, the log shelters, pavilion, wellhouse and croquet shelter, are all gone. For more than twenty years the Park Playhouse has staged its summer shows on the ground in front of the Lake House, with a 900-seat amphitheater facing it. A plan by the city to make it a restaurant and banquet hall with boat, ski and skate rentals came to nothing for want of a business to run it. The owner of the Atlas visited on December 6, 2026 and reported it standing and open to the public.',
  'From the lakeshore path or the amphitheater lawn: the 1929 lake house at the water\'s edge, under its red roof, with the open-air theater seating in front of it. Interior not checked.',
  'A 1929 boat house on Washington Park Lake, where Albany watches its summer musicals.',
  'In Washington Park, a city park, open sunrise to sunset every day (Washington Park Conservancy). The address is 35 Willett Street; park on the park roads or the surrounding streets where the signs allow. The Lake House itself is used for events; when it is open inside was not checked.',
  [WPHD,TCLF,WPC],brick='?',tip='2026-12-06'),
N('christ-church-united-methodist-troy','Christ Church United Methodist (State Street Methodist Episcopal Church)','Troy','troy','worship','standing',42.73002,-73.68847,'exact','view','drive','','1871',
  'A Gothic church of blue limestone at 35 State Street, built for the State Street Methodist Episcopal Church, whose congregation grew from Troy\'s first Methodist meetings of 1793 and was formed in 1808. It had outgrown its brick church of 1827, and the new one, designed by Woollett & Ogden and costing $125,000, a very large sum then, was dedicated by Bishop Matthew Simpson on March 30, 1871. It seats 900 and its steeple rises 175 feet from the sidewalk to the finial. Mergers followed: Third Street in 1879; Fifth Avenue and the German Methodist Episcopal church in 1925, as Fifth Avenue-State Street; and Trinity Methodist in 1965, when it took the name Christ Church United Methodist. A chapel was built inside with objects brought from Trinity\'s building. A reader marked it on the map on December 5, 2026.',
  'From State Street and Fifth Avenue: the blue limestone walls and the 175-foot steeple. Inside, the genealogy society lists a portrait of Bishop Francis Asbury in the narthex and memorial stained glass. Interior not checked.',
  'An 1871 blue-limestone Gothic church with a 175-foot steeple.',
  'A United Methodist church at 35 State Street, Troy. See it from the sidewalk; whether and when services are held was not checked (no page of the church\'s own was found). Park on the street where the signs allow.',
  [TIGS],brick='no',tip='2026-12-05',arch='Woollett & Ogden',archw='Troy Irish Genealogy Society: "Architects: Woollett & Ogden"'),
]
PIN_NOTES={
 'washington-park-lake-house-albany':'On the Lake House roof, between OpenStreetMap\'s building for the Washington Park Lakehouse, 35 Willett Street (42.65604, -73.77197), and the owner\'s point from his phone (42.65629, -73.77193, about 20 m north); on the aerial the pin is on the red-roofed building at the lake\'s edge.',
 'christ-church-united-methodist-troy':'OpenStreetMap\'s building for Christ Church United Methodist, 35 State Street; the reader\'s point (42.73003, -73.68809) is about 30 m east, at the corner of Fifth Avenue; checked on the aerial.',
}
