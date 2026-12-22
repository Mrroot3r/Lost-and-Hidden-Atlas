from data_b import N
BATCH={'key':'lookout_ct_ltct','label':'Fire lookouts, Connecticut','added':'2026-12-22 22:48'}
def F(t,u): return ['Forest Fire Lookout Association: '+t,'https://firelookout.org/lookouts/ct/'+u+'.htm']
PATCH=['Patch: exploring eleven Connecticut observation towers','https://patch.com/connecticut/montville-ct/exploring-eleven-connecticut-observation-towers']
PLACES=[
N('mount-tom-tower-morris','Mount Tom Tower','Morris','ct','landmark','standing',41.693424,-73.273346,'exact','public','hike','','1921–',
 'A gift with strings attached. Charles Senff, a New Yorker and a director of the American Sugar Refining Company, offered Connecticut this mountain for a park in 1911, and died on the very day the state said yes. His widow bought the land from his own estate and handed it over in 1913. The condition was that there must always be a tower on the summit. A wooden platform of 1888, designed by a Columbia professor who summered in Litchfield, was already there. The stone one that keeps the promise was done in 1921. The state used it only as a backup fire lookout, with a telephone line run up in 1925.',
 look='A tapering drum of rough black stone, 34 feet high, quarried on the spot, with slit windows like a fort. Wooden stairs climb inside to an open platform. The view can reach Long Island Sound and the Catskills. Generations of visitors have left their initials.',
 hook='The deed says there must always be a tower here.',
 accn='In Mount Tom State Park, off Route 202. The climb is about 500 feet; the park\'s trail is given as a mile. Reported open from 8 a.m. to sunset, with a fee from May to Labor Day; the state\'s own page was not read.',
 links=[['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/93001247'],F('Mount Tom','litchfield'),PATCH],brick='no'),
N('mohawk-mountain-fire-tower-cornwall','Mohawk Mountain Fire Tower','Cornwall','ct','landmark','standing',41.8213,-73.29643,'exact','view','drive','','1922; present tower later',
 'Connecticut\'s last fire lookout climbed down from here in 1985, and no other tower in the state was working by then. The post began in 1922 with a tower made of logs. The steel one now on the summit is the fourth; when it was built was not found, though government surveyors listed a second Mohawk fire tower in 1971.',
 look='A steel tower of about 66 feet, with a reddish roof on its cab, beside a small building on the summit.',
 hook='The last fire tower to be staffed in Connecticut.',
 accn='In Mohawk State Forest. The tower is closed. Whether the road to the summit is open to cars, and when, was not checked. The ruined stone Cunningham Tower is about a kilometre away.',
 links=[F('Mohawk Mountain','cornwall'),PATCH],conf='mixed',brick='no',
 apart='cunningham-tower: an older stone tower in the woods about a kilometre away'),
N('orenaug-park-fire-tower-woodbury','Orenaug Park Fire Tower','Woodbury','ct','landmark','standing',41.543438,-73.203123,'exact','public','walk','','1911–',
 'Woodbury did not wait for the state. In 1911, eleven years before the log lookout went up on Mohawk Mountain, a steel tower was raised over the town to watch for fires in the Pomperaug valley. It stands in a town park that anyone can walk into.',
 look='A steel tower reported as 80 feet high, painted green, among the trees.',
 hook='A town fire tower of 1911.',
 accn='In Orenaug Park, a town park, which the public-land map shows too. Reported free and open from dawn to dusk, with two trails to the tower. The town\'s own page was not read, so check for posted notices at the foot before going up. Parking was not checked.',
 links=[PATCH],conf='mixed',brick='no'),
]
PIN_NOTES={
'mount-tom-tower-morris':'The coordinate is a national survey mark set in the floor of the tower. The state\'s leaf-off aerial shows the round stone top there.',
'mohawk-mountain-fire-tower-cornwall':'The coordinate is the national survey\'s own for this tower. The aerial shows the steel tower among equipment buildings.',
'orenaug-park-fire-tower-woodbury':'The coordinate comes from OpenStreetMap, where a fire tower is mapped. The state\'s leaf-off aerial shows a small square top among the trees at the pin.',
}
