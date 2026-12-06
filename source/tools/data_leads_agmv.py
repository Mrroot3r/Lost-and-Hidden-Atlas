# Leads queue, December 6, 2026: five places from the leads list and the notes, each from sources read for it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_agmv','label':'Leads: a printing plant, a campus library, a school turned brewery, two Island buildings','added':'2026-12-06 15:50'}

PLACES=[
N('gpo-building-1903-washington','Government Printing Office building (1903)','Washington','dc','industry','standing',38.89992,-77.00947,'site','view','walk','','1899–1903',
  'The federal government\'s printing plant has stood at North Capitol and H streets since 1861; none of the buildings that stood on the block before 1902 survive. The present main building was dug from 1899 and finished in 1903, to plans by the Washington architect James G. Hill, with construction overseen by Captain John S. Sewell of the Army engineers. It is one of the few big red brick government buildings in a city built mostly of marble and granite, and the agency, renamed the Government Publishing Office in 2014, still works there.',
  look='The 1903 block fronts North Capitol Street and runs west along G Street: red brick walls with red sandstone and terra cotta trim, on a steel frame. A later addition is joined to its north side. Interior not checked.',
  accn='A working federal building of the Government Publishing Office; look from the public sidewalks of North Capitol, G and H streets. Union Station is two blocks south-east. No visitor hours were found on the agency\'s pages.',
  links=[W('United States Government Publishing Office'),
         ['GPO: A Short History (the building of 1899–1903)','https://www.govinfo.gov/content/pkg/GPO-AShortHistoryofGPO/text-submitted/GPO-AShortHistoryofGPO.txt'],
         ['Streets of Washington: the GPO in Swampoodle','https://streetsofwashington.substack.com/p/government-printing-office-in']],
  brick='yes',bcol='red',arch='James G. Hill',archw='GPO, A Short History of GPO: "A local architect, James G. Hill, was chosen"; construction supervised by Capt. John S. Sewell, U.S. Army Corps of Engineers'),

N('doheny-memorial-library-usc','Edward L. Doheny Jr. Memorial Library','Los Angeles','ca','civic','standing',34.0201,-118.2838,'site','open','walk','','1932',
  'The main library at the heart of the University of Southern California\'s campus, given by the oil man Edward L. Doheny in memory of his son and opened in 1932. Ralph Adams Cram designed the outside and Samuel Lunden of Pasadena the interiors and the final working drawings. Its round arches, pale brick and limestone were meant to recall the Romanesque of northern Italy; a wing added about 1960 doubled its shelf space.',
  look='Brick walls with limestone trim and round arches (Wikipedia calls the brick pale; photographs on Wikimedia Commons show it a warm red-orange), statues of Shakespeare and Dante at the main entrance and a carved scene of a teacher with two students over the front doors. The gardens were laid out by A. E. Hanson. Inside, the library\'s page names the Los Angeles Times Mirror Reference Room, the rotunda, the Treasure Room exhibits and a tea house.',
  accn='USC Libraries: the general public may use the libraries for academic and research purposes when they are not in use or reserved for the USC community; only USC people and sponsored guests may be in after 9 p.m. or before 7 a.m. The library\'s page offers a self-guided tour. Hours change with the semester and between terms.',
  hours='Fall semester 2026: Monday to Thursday 9 a.m. to 8 p.m., Friday 9 to 5, Sunday noon to 8 p.m., closed Saturday',
  links=[W('Doheny Library'),
         ['USC Libraries: Doheny Memorial Library','https://libraries.usc.edu/locations/doheny-memorial-library'],
         ['USC Libraries: visiting','https://libraries.usc.edu/visiting-usc-libraries'],
         ['USC Libraries: fall 2026 hours (PDF)','https://libraries.usc.edu/sites/default/files/hours/2026-06/Fall%20hours%202026.pdf']],
  brick='yes',bcol='red',arch='Ralph Adams Cram; Samuel Lunden',archw='Wikipedia (Doheny Library): exterior by Ralph Adams Cram; interiors and final working drawings by Samuel Lunden'),

N('ivywild-school-colorado-springs','Ivywild School','Colorado Springs','co','civic','standing',38.81104,-104.82744,'site','open','drive','','1916–2009',
  'Ivywild\'s elementary school began in 1901 in two bungalows; the brick building went up in 1916 and is among the works of the Colorado Springs architect Thomas MacLaren. Declining enrollment closed it in 2009. The owners of Bristol Brewing bought it, and it reopened in August 2013 as a mix of brewery, pub, bakery, shops and offices, still called Ivywild School.',
  look='From outside the blond brick building still reads as a school. Inside, the original brick walls and wooden ceilings were opened up, and the old gymnasium keeps its stage and its painted court lines.',
  accn='Privately owned and open as a brewery, pub and shops at 1604 South Cascade Avenue. Opening hours were not found on the brewery\'s own pages.',
  hours='?',
  links=[W('Ivywild, Colorado'),
         ['National Trust: the former elementary school','https://savingplaces.org/stories/youll-want-to-get-sent-to-the-principals-office-in-this-former-elementary-school'],
         ['Gazette: Bristol Brewing moves into Ivywild','https://gazette.com/?p=1211080'],
         ['Gazette: Thomas MacLaren and his buildings','https://gazette.com/?p=1822665'],
         ['Bristol Brewing Company','https://www.bristolbrewing.com/']],
  brick='no',bcol='buff',arch='Thomas MacLaren',archw='Colorado Springs Gazette, on Thomas MacLaren: "His body of work includes ... Ivywild School"'),

N('institute-hall-alberton','Institute Hall','Alberton','pe','civic','standing',46.81298,-64.06386,'site','view','drive','','1877–1879',
  'John Keefe, a pioneer merchant and landowner of Alberton, had this hall built from 1877 to 1879. It served for many years as the village\'s town hall and as the place for its social gatherings; later the Hardy brothers used it as a warehouse for their department store on Main Street.',
  look='A long rectangular wooden building with a gable roof, clad in wood shingles, with scalloped shingles in the gable end. The register says it has lately stood empty apart from seasonal businesses. Interior not checked.',
  accn='Private building at 524 Church Street, on the south-west corner of Church and Central streets, about 200 m from the town centre; look from the street.',
  links=[['Canada\'s Historic Places: Institute Hall','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=16482']],
  brick='no',bcol='none',apart='zetland-masonic-lodge-alberton: the Masonic lodge is a separate building about 150 m away'),

N('knutsford-school-pei','Knutsford School No. 40','Knutsford','pe','civic','standing',46.69784,-64.27737,'site','view','drive','','1875–1974',
  'The district\'s first school of 1869 was called unfit to teach in by 1874, and this one-room schoolhouse was built between 1875 and 1879. A central hall, washrooms and a concrete foundation were added in 1948, and it taught children until the schools were consolidated in 1974. It is now a community centre.',
  look='A well-kept one-room country school, shingled and painted white, with its original school sign under the eave of the front.',
  accn='Community centre at 2777 O\'Leary Road (Route 142); look from the road. Opening times not checked.',
  links=[['Canada\'s Historic Places: Knutsford School','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=1673']],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'gpo-building-1903-washington':'Address point for 732 North Capitol Street NW from the ArcGIS geocoder, checked on the aerial.',
 'doheny-memorial-library-usc':'Coordinate from the Wikipedia article, checked on the aerial.',
 'ivywild-school-colorado-springs':'Address point for 1604 South Cascade Avenue from the ArcGIS geocoder, checked on the aerial.',
 'institute-hall-alberton':'The Church and Central streets crossing from the ArcGIS geocoder; the register puts the hall on its south-west corner. Checked on the aerial.',
 'knutsford-school-pei':'Address point for 2777 O\'Leary Road from the ArcGIS geocoder, checked on the aerial.',
}
