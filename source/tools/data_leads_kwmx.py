from data_b import N
from data_ma import W

BATCH={'key':'leads_kwmx','label':'Leads settled (Fort Wayne, Paducah, Lexington GA)','added':'2026-12-22 07:52'}

PLACES=[
N('old-fort-park-well-fort-wayne','Old Fort Park and the old fort well','Fort Wayne','in','fort','marker',41.08160,-85.13410,'site','public','walk','forts','1794–1819',
  "A scrap of city park beside Fire Station No. 1 on East Main Street, the oldest park in Fort Wayne: the city bought the ground in 1863. "
  "It stands on the ground of the later American forts; Major John Whistler built the third one here in 1815–16, it served as a military post until April 1819, and its last building was pulled down in 1852. "
  "The park keeps a well from the fort days: Wikipedia calls it the original well of the first fort of 1794, while the Allen County genealogy society's history places the park on the site of the second and third forts and quotes an 1875 newspaper on the well dug under General Wayne's direction. "
  "The well was dedicated as a monument on September 12, 1960.",
  look="The well head and a Daughters of the American Revolution plaque by a large tree, just east of Fire Station No. 1, on Main Street west of Clay Street under the raised Nickel Plate tracks. The first fort's own marker is a block south, at Berry and Clay streets. The fort replica on Spy Run Avenue is a 1976 copy, not this site.",
  accn="A city park of about a fifth of an acre (the city bought the ground in 1863, Wikipedia says), open ground on the public street. Street parking on East Main Street and nearby. No hours were found on a city page.",
  links=[W('Old Fort Park'),W('Fort Wayne (Indiana fort)'),
         ['Allen County genealogy society: Old Fort Park','https://www.acgsi.org/genweb/fort-wayne/old-fort-park-fort-wayne-indiana.html'],
         ['Allen County genealogy society: the 1816 fort','https://www.acgsi.org/genweb/fort-wayne/1816-fort-wayne-indiana.html'],
         ["HMdb: Whistler's Fort marker",'https://www.hmdb.org/m.asp?m=231040']],
  conf='mixed',brick='?'),

N('elks-home-paducah-ky',"Elks Home (The Grand Lodge on Fifth)",'Paducah','ky','lodge','standing',37.08674,-88.59981,'exact','view','drive','',
  '',
  "The Elks' home on North Fifth Street in downtown Paducah. The 1982 National Register form for the Paducah Downtown Commercial District lists 121 North Fifth as owned by the Elks' Lodge, and the city's historic audio tour names it the Elks Home. "
  "It is now The Grand Lodge on Fifth, an event hall that Paducah's visitor bureau describes as a historic setting with hardwood floors. When it was built was not found in any source read.",
  look="The building at 121 North Fifth Street, inside the downtown Register district. It opens for booked events only; interior not checked beyond the visitor bureau's mention of hardwood floors.",
  accn="Privately run event hall: look from the street. Downtown street parking.",
  links=[['Paducah Downtown Commercial District, Register form (1982)','https://npgallery.nps.gov/GetAsset/12aac24e-a638-41c9-a5c5-e1bab2dd376e'],
         ['Paducah historic audio tour (city visitor bureau)','https://assets.simpleviewinc.com/simpleview/image/upload/v1/clients/paducah/historical_paducah_audio_tour_2021_06_11_1623419775_copy_8b522908-712f-4fd2-bf02-8a4610f2115a.pdf'],
         ['Paducah visitor bureau: meeting spaces','https://www.paducah.travel/meetings/top-10-meeting-spaces/']],
  brick='?'),

N('lexington-presbyterian-church-ga','Lexington Presbyterian Church (Beth-Salem)','Lexington','ga','worship','standing',33.87010,-83.10880,'site','view','drive','',
  '1893',
  "The congregation was organized as Beth-Salem on December 20, 1785, a few miles from here, the first of a chain of Presbyterian churches the Presbytery of South Carolina set up in north Georgia; its first minister, John Newton, served until his death in 1797. "
  "It moved to Lexington (1822, the city's walking tour says) and was chartered by the legislature on December 20, 1827. "
  "The present church was built in 1893 by the city's walking tour and Vanishing Georgia; a note on the marker's photograph gives 1896, replacing an 1822 building. "
  "In 1828 its minister Thomas Goulding taught the first class of Georgia's first Presbyterian seminary in the manse down the street.",
  look="The church and its cemetery on East Church Street, with the 1958 state marker to the left of the church. The walking tour lists burials of the Rev. John Newton, Francis Meson, Governor George R. Gilmer, Stephen Upson and Judge Lewis J. Deupree. The congregation is down to a few members (Vanishing Georgia); interior not checked.",
  accn="An active church on a town street in the Lexington Historic District: look from the street. No service times were found on a page of the church's own. Street parking.",
  links=[['Lexington walking tour (City of Lexington)','https://lexingtonga.org/wp-content/uploads/2016/09/walkingbrochure2.pdf'],
         ['HMdb: Beth-Salem Presbyterian Church marker','https://www.hmdb.org/m.asp?m=26059'],
         ['Vanishing Georgia: Lexington Presbyterian Church, 1893','https://vanishinggeorgia.com/2021/06/11/lexington-presbyterian-church-1893-oglethorpe-county/']],
  conf='mixed',brick='?',hours='?'),
]

PIN_NOTES={
 'old-fort-park-well-fort-wayne':'The ArcGIS geocoder\'s point for Old Fort Park; Wikipedia gives 41.08139, -85.13389, about 25 m away. The aerial shows a small treed lawn just east of the fire station, under the raised railway, as the sources describe.',
 'elks-home-paducah-ky':'The ArcGIS geocoder\'s address point for 121 North Fifth Street; it falls on a downtown building on the aerial.',
 'lexington-presbyterian-church-ga':'The position HMdb gives for the state marker, which its photograph shows just left of the church. On the aerial it falls in the churchyard among trees beside a building, so it marks the site.',
}
