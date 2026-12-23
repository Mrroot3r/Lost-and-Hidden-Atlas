from data_b import N
from data_ma import W
BATCH={'key':'lookout_la_ltla','label':'Fire lookouts, Louisiana','added':'2026-12-23 00:20'}
NG=['National Geodetic Survey marks (map service)','https://services2.arcgis.com/C8EMgrsFcRFL6LrL/arcgis/rest/services/NGS_Datasheets_Feature_Service/FeatureServer/1']
WL=W('List of fire lookout towers in Louisiana')
PLACES=[
N('woodworth-fire-tower-woodworth','Woodworth Fire Tower','Woodworth','la','landmark','standing',31.138757,-92.472934,'exact','view','drive','',
 'tower here by 1934; this one by 1969',
 'At 175 feet it is taller than any other fire tower known in the United States, and the town of Woodworth believes it is the tallest in the world. It rises over the workshops of Alexander State Forest, which Louisiana began in 1923. Surveyors noted a state fire tower here in 1934 and fixed the position of the present one in 1969; when it was built was not found.',
 'A very tall, thin steel tower with a cab at the top, best seen from a distance over the pines.',
 'Billed as the tallest fire tower anywhere.',
 'It stands in the headquarters yard of Alexander State Forest, which belongs to the state and is at work. Look from the public road. No source read says that visitors may enter the yard or climb.',
 [['Town of Woodworth: the fire tower','https://townofwoodworth.com/?p=6518'],['Forest fire lookout trivia','https://firelookout.com/trivia.html'],NG,W('Alexander State Forest')],
 brick='no'),
N('gardner-lookout-tower-gardner','Gardner Lookout Tower','Gardner','la','landmark','standing',31.23223,-92.69105,'exact','public','walk','',
 'by March 1935',
 'A photograph taken on March 16, 1935, shows this tower with the watchman\'s cabin at its foot. Men of Camp F-3 of the Civilian Conservation Corps took it. The Corps put up 18 fire towers on the Kisatchie National Forest: three in 1932, and ten of them by the end of 1934.',
 'A steel tower alone in the pines, 100 or 110 feet high; the old photograph is labelled both ways. No cabin shows beside it now.',
 '',
 'Kisatchie National Forest, Evangeline unit, a short way south of a sandy forest road. National forest land is open to walk on. Whether the stairs are sound or open was not found, so stay on the ground.',
 [['Southern Forest Heritage Museum: Gardner lookout tower','https://hub.catalogit.app/southern-forest-heritage-museum/folder/entry/gardner-look-out-tower'],['US Forest Service: the CCC on the Kisatchie','https://www.fs.usda.gov/media/228531'],WL],
 conf='mixed',brick='no'),
N('kisatchie-lookout-tower-kisatchie','Kisatchie Lookout Tower','Kisatchie','la','landmark','standing',31.455638,-93.181314,'exact','view','drive','',
 'by 1954; still in use',
 'This one is still at work. It is among the few towers in Louisiana listed as in active use, and it went on the national register of historic lookouts in February 2011. Government surveyors had fixed its place by 1954. The year it was built was not found.',
 'A steel tower in a small clearing, with a building beside it and a loop of drive.',
 '',
 'Kisatchie National Forest, owned by the US Forest Service. As a working lookout it is not listed as open to visitors. Look from the forest road.',
 [WL,['Forest Fire Lookout Association: Louisiana report, 2011 (PDF)','https://firelookout.org/wp-content/uploads/2024/11/cr-la-2011.pdf'],NG],
 brick='no'),
N('natchitoches-fire-tower-long-leaf','Natchitoches Fire Tower','Long Leaf','la','landmark','standing',31.0068,-92.5583,'site','open','drive','',
 'moved to the museum by 2012',
 'Louisiana meant to scrap this tower at its forestry headquarters in Natchitoches, and gave it to a museum of lumbering instead. Only the top two sections and the cab were put up again at Long Leaf, so the lookout sits near the ground. The fire finder, the sighting table used to take bearings, did not make the move, and in 2012 the museum was looking for one.',
 'A cut-down steel tower by the Aermotor company with a one-room cab, among the sheds and old machines of a sawmill town.',
 'Its top two sections, saved from scrap.',
 'Southern Forest Heritage Museum, 77 Long Leaf Road. In 2012 the museum hoped to let visitors up; ask at the desk whether they can.',
 [['Forest Fire Lookout Association: Louisiana report, 2012 (PDF)','https://firelookout.org/wp-content/uploads/2024/11/cr-la-2012.pdf'],['Southern Forest Heritage Museum: driving guide, 2022 (PDF)','https://forestheritagemuseum.org/sites/default/files/sfhmautodrivebrochure2022.pdf'],['Explore Louisiana: Southern Forest Heritage Museum','https://www.explorelouisiana.com/museums/southern-forest-heritage-museum']],
 brick='no',builder='Aermotor Company (steel)',archw='Forest Fire Lookout Association report for Louisiana, 2012: an Aermotor tower',hours='Wed–Sat 9–4; closed on major holidays'),
]
PIN_NOTES={
 'woodworth-fire-tower-woodworth':'On the foot of the tower; its long shadow crosses the yard on satellite pictures, and a government survey mark is at the same point.',
 'gardner-lookout-tower-gardner':'On the tower, which shows among the trees on satellite pictures.',
 'kisatchie-lookout-tower-kisatchie':'On the tower, which shows on satellite pictures; a government survey mark is at the same point.',
 'natchitoches-fire-tower-long-leaf':'On the museum grounds; which small structure is the tower could not be told from above.',
}
