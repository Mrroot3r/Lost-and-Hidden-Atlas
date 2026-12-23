from data_b import N
from data_ma import W
BATCH={'key':'barn_ma_rbma','label':'Round barns, Massachusetts','added':'2026-12-23 03:47'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('round-stone-barn-hancock-shaker-village','Round Stone Barn, Hancock Shaker Village','Hancock','berk','landmark','standing',42.43048,-73.33663,'exact','open','drive','',
 '1826; rebuilt after the fire of 1864',
 "Nathaniel Hawthorne and Herman Melville ran a footrace inside this barn. The Shakers built it in 1826, after fire took their earlier barns, and made it round because it worked: 52 cows faced a hay mow in the middle, wagons drove in at the top, circled the mow and left by the same door, and manure went through trap doors to the cellar. Fire gutted it in 1864 and it was rebuilt; the twelve-sided wooden upper story came about 1870. In 1968 the cracked walls were taken down and put back with the original stones. It is the only round barn the Shakers ever built, and the earliest known in the country.",
 'A ring of stone walls about 95 feet across, with a yellow-trimmed wooden story of windows above it and a small cupola on top.',
 'Hawthorne and Melville raced in it.',
 'In Hancock Shaker Village, on US 20 at the Pittsfield line (1843 West Housatonic Street). A museum with an admission charge, closed in winter; parking is at its visitor center.',
 [W('Hancock Shaker Village'),['Hancock Shaker Village: the Round Stone Barn','https://hancockshakervillage.org/?p=1146'],['National Park Service: Hancock Shaker Village','https://www.nps.gov/places/hancock-shaker-village.htm'],['Historic Buildings of Massachusetts: Round Stone Barn','https://mass.historicbuildingsct.com/?p=5900']],
 brick='no',hours='Closed for the winter; see the village\'s page for its season',
 apart='hancock-shaker-village: that entry is the whole village; this is the round barn itself, about 200 yards to the east'),
N('roundhouse-franklin-county-fairgrounds-greenfield','The Roundhouse, Franklin County Fairgrounds','Greenfield','pv','amuse','standing',42.58025,-72.61092,'exact','view','drive','',
 '1899–',
 "A newspaper warned in August 1899 that the new hall would turn \"nasty with mud\" if it had no floor. Frank Orrin Wells had drawn the building and paid for it that year, a show hall for the county fair on the plan of a round barn. Its boards were bent round posts made of whole logs and nailed in place. It has been a dining hall and a summer theatre as well, and it is still the fair's best-known building.",
 'A round hall 72 feet across and two stories high, with a cone of a roof, a lantern on top, 24 square windows and a gallery inside.',
 'A round barn for shows, not cows.',
 'In the fairgrounds, 85 Wisdom Way. The county fair is in September; at other times look from the street and ask the fair office. Hours were not found.',
 [W('Franklin County Fairgrounds'),NR('11000359')],
 brick='no',arch='Frank Orrin Wells',archw='National Register form: he designed the building and paid for it'),
]
PIN_NOTES={
 'round-stone-barn-hancock-shaker-village':"On the round roof with its raised twelve-sided middle, plain on the state's leaf-off aerial.",
 'roundhouse-franklin-county-fairgrounds-greenfield':"On the round roof inside the fairgrounds, plain on the state's leaf-off aerial.",
}
