# December 4, 2026: four places taken from the leads queue (three names heard in walk-through videos and one note's
# lead), each checked in sources opened for this batch: the Park Service's record and Register form and the Wisconsin
# Club's own preservation page for the Mitchell mansion; the Oregon Encyclopedia, Cinema Treasures and the Park
# Service's record for the Elgin Opera House; Historic Buildings of Connecticut, Connecticut Public, NBC Connecticut
# and the Capital Region Development Authority for the Fuller Brush factory; the state Department of Military and
# Veterans Affairs, the Erie County Historical Society blog, a local magazine and HMdb markers for the Erie home and
# the Wayne Blockhouse. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_jphc','label':'Leads: a mansion club, an opera house, a brush factory and a veterans home','added':'2026-12-04 13:50'}

PLACES=[
N('alexander-mitchell-house-milwaukee','Alexander Mitchell House (the Wisconsin Club)','Milwaukee','wi','landmark','standing',43.03953,-87.92378,'site','view','drive','','c. 1848–1877',
  "The house of Alexander Mitchell, a Scottish-born banker and president of the Chicago, Milwaukee and St. Paul Railroad. It began as a house of about 1848; in 1876–77 the architect E. Townsend Mix remodelled and enlarged it into a Second Empire mansion with a five-storey entrance tower and mansard roofs, and Mitchell bought out his neighbours until his grounds filled the whole block. After his death the family rented it from 1895 to the Deutscher Club, a club of German-American businessmen whose clubhouse had burned; the club added a long brick wing in 1905 and, renamed the Wisconsin Club, still owns and uses it. The Register form calls it the finest Second Empire mansion left in Milwaukee.",
  look="A rambling two-and-a-half-storey brick mansion, painted white (Register form, 1986), with slate mansard roofs, the tall mansard entrance tower facing Wisconsin Avenue, elaborate window caps, bays, dormers and porches, and the 1905 club wing to the west. The block is ringed by the iron fence on carved limestone posts that Mitchell put up in 1871, and the form describes an ornate wooden Victorian summer house on the grounds. The club's preservation fund lists recent restoration of the belvedere. Inside is a private club: interior not checked.",
  hook="A railroad banker's Second Empire mansion that a German club has used since 1895.",
  accn="Owned by the Wisconsin Club, a private members' club, at 900 West Wisconsin Avenue (Register form; the club's own page). Look from the public sidewalks of Wisconsin Avenue and North 9th and 10th Streets; the club offers tours to people thinking of joining. Street parking, not checked.",
  links=[L('National Register record: Mitchell, Alexander, House','https://npgallery.nps.gov/AssetDetail/NRIS/86003852'),
         L('Wisconsin Club: Mitchell Mansion Preservation','https://www.wisconsinclub.com/mitchell-mansion-preservation')],
  conf='',brick='no',bcol='painted',hours='',
  arch='Edward Townsend Mix',archw="National Register record (architect: Mix, Edward Townsend); the form says Mitchell employed E. T. Mix to enlarge and remodel the house in 1876–77.",
  th=None,thn=None),
N('elgin-opera-house-oregon','Elgin City Hall and Opera House','Elgin','or','civic','standing',45.56574,-117.91775,'exact','open','drive','','1912–',
  "A two-storey brick and stone building put up by the town of Elgin in the Blue Mountains to hold both its city hall and a theatre. John L. Slater of La Grande designed it, it cost $15,000, and it was dedicated on July 4, 1912, with the Declaration of Independence read aloud and a speech by Walter Pierce, later governor (Oregon Encyclopedia). It showed vaudeville, travelling shows and, from 1918, films, and held the town's graduations and rallies. After the 1950s it fell into disrepair; the library left in 1979 and the movies stopped. A restoration begun in 1985 by Russell Ford of the Elgin Arts Council brought back the tin and plaster ceilings and the orchestra pit, and it shows films and stage shows again.",
  look="A colonial revival brick and stone front at Albany and North Eighth Streets. Inside, the Oregon Encyclopedia describes the restored pressed-tin and plaster relief ceilings, box seats, tall wooden columns, the orchestra pit and painted mythological figures on the walls; Cinema Treasures says an original painted canvas backdrop, signed by touring performers, was found above the screen in 1987.",
  hook="A 1912 city hall with a full theatre inside, showing films again in a town of 1,700.",
  accn="A town-built theatre at 100 North Eighth Street, used for films and live shows; go in when there is a showing or a performance. No page read gives its show times or opening hours, so check before you go. Street parking, not checked.",
  links=[W('Elgin Opera House'),L('Oregon Encyclopedia: Elgin Opera House','https://oregonencyclopedia.org/articles/elgin_opera_house/'),
         L('Cinema Treasures: Elgin Opera House','https://cinematreasures.org/theaters/14899'),
         L('National Register record: Elgin City Hall and Opera House','https://npgallery.nps.gov/AssetDetail/NRIS/80003383')],
  conf='',brick='?',hours='?',
  arch='John L. Slater',archw="Oregon Encyclopedia: 'Architect John L. Slater of La Grande designed the two-story, colonial revival brick and stone structure'; the National Register record gives Slater, John.",
  th=None,thn=None),
N('fuller-brush-factory-hartford','Fuller Brush Company factory (Bristle & Main)','Hartford','cthv','industry','standing',41.79985,-72.66128,'site','view','drive','','1922–',
  "The main factory and headquarters of the Fuller Brush Company, the door-to-door brush firm Alfred C. Fuller started in 1906. It was built at 3580 Main Street in Hartford's North End in 1922–23; on March 31, 1923, near completion, a 56,000-gallon water tank fell through four concrete floors of its tower and killed ten people, and the tower was rebuilt (Historic Buildings of Connecticut). Brushes were made here from the 1920s to the 1960s. Afterwards the state Department of Social Services and other offices used it. In 2023 work began to turn three of the buildings on the 12-acre site into about 155 flats called Bristle & Main.",
  look="A large early-1920s factory complex of about ten buildings on North Main Street, with the rebuilt tower. Whether the flats are finished was not checked: the news of December 2023 said they should be ready in about two years.",
  hook="The Fuller Brush Man's home factory, where a water tank fell through the tower in 1923.",
  accn="Private property being converted to flats by a developer (NBC Connecticut, Connecticut Public, the Capital Region Development Authority). Look from Main Street; no public access inside. Street parking, not checked.",
  links=[L('Historic Buildings of Connecticut: Fuller Brush Factory (1922)','https://historicbuildingsct.com/?p=13649'),
         L('Connecticut Public: factory redevelopment in Hartford\'s North End (2023)','https://www.ctpublic.org/news/2023-12-06/factory-redevelopment-in-hartfords-north-end-to-transform-community-by-creating-new-housing'),
         L('CRDA: Bristle & Main (Fuller Brush)','https://crdact.net/project/housing/bristle-main/'),
         W('Fuller Brush Company')],
  conf='',brick='?',hours='',
  th=None,thn=None),
N('wayne-blockhouse-soldiers-sailors-home-erie','Wayne Blockhouse and the Pennsylvania Soldiers\' and Sailors\' Home','Erie','paw','fort','standing',42.14008,-80.07437,'exact','ask','walk','forts,cemeteries','1880',
  "The Pennsylvania Soldiers' and Sailors' Home on East Third Street is the oldest of the state's six veterans' homes; it opened in 1886 on Garrison Hill, in a Marine Hospital the state had built in the 1860s and never used for that purpose (state Department of Military and Veterans Affairs; Erie County Historical Society). Its grounds take in the site of the American Fort Presque Isle, where General Anthony Wayne died on December 15, 1796. In 1880 the state built a copy of the fort's blockhouse over his rediscovered first grave; the original blockhouse had burned in 1852. Behind the home is a four-acre veterans' cemetery with more than 1,300 burials going back to the Civil War, the only one kept by a Pennsylvania veterans' home.",
  look="The 1880 blockhouse, with a historical marker over its door, at the bluff edge north of the home; the veterans' cemetery, which the Old Time Erie blog says can be seen from the Bayfront Connector near the railroad crossing; and the Civil War cannon and flags on the grounds. Whether the 1860s hospital building still stands was not checked.",
  hook="A replica blockhouse over the spot where Mad Anthony Wayne was first buried.",
  accn="State-run veterans' home at 560 East Third Street, run by the Pennsylvania Department of Military and Veterans Affairs; people live here. The HMdb marker page describes a walk from the home past the cemetery's south edge on a gravel service road to the blockhouse, and the home's page speaks of visitors to the grounds, but no page read gives visiting rules: ask at the home first. Parking, not checked.",
  links=[L('Pennsylvania DMVA: PA Soldiers\' and Sailors\' Home','https://www.pa.gov/agencies/dmva/pa-veterans-homes/veterans-homes-locations/pa-soldiers-and-sailors.html'),
         L('Erie County Historical Society: Long Life & Happiness to All Its Residents','https://eriehistory.org/blog/long-life-and-happiness-to-all-its-residents-18'),
         L('HMdb: General Anthony Wayne Blockhouse','https://www.hmdb.org/m.asp?m=21420'),
         L('Old Time Erie: Soldiers and Sailors Home','https://oldtimeerie.blogspot.com/2013/11/soldiers-and-sailors-home-in-erie.html')],
  conf='',brick='?',hours='',
  th=None,thn=None),
]

PIN_NOTES={
 'alexander-mitchell-house-milwaukee':'Address lookup for 900 West Wisconsin Avenue, the address on the Register form; the house fills the block.',
 'elgin-opera-house-oregon':'Address lookup for 100 North Eighth, 6 m from the Register list point.',
 'fuller-brush-factory-hartford':'Address lookup for 3580 Main Street, 40 m from the Register list point; the complex covers 12 acres.',
 'wayne-blockhouse-soldiers-sailors-home-erie':'The blockhouse as mapped on OpenStreetMap, 4 m from the position on its HMdb marker page.',
}
