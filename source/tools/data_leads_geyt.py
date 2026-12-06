# December 6, 2026: a leads session (tools/leadq.py next 12). Four leads stood up as places:
# the Basilica of the National Shrine in Washington, Rockwood in Wilmington, St. Luke's at Old Bonaventure
# and the Soldiers and Sailors Monument in the Duluth Civic Center.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_geyt','label':'Leads: Washington, Wilmington, Old Bonaventure, Duluth','added':'2026-12-06 12:52'}
PLACES=[
N('basilica-national-shrine-immaculate-conception-dc','Basilica of the National Shrine of the Immaculate Conception','Washington','dc','worship','standing',38.93333,-77.00056,'exact','open','drive','','1920–1959',
  "The largest Catholic church building in North America, raised beside the Catholic University of America to plans by the Boston firm of Maginnis & Walsh in a Byzantine and Romanesque Revival manner. The site was blessed in May 1920 and Cardinal Gibbons blessed the foundation stone on September 23, 1920. Work stopped above the finished Crypt Church in the 1930s and did not start again until November 1954; the Great Upper Church was dedicated on November 20, 1959. It was built like a medieval church, on thick masonry walls and columns rather than a steel frame, and the last piece, the mosaic of the Trinity Dome, was blessed in December 2017.",
  look="The great dome roofed in patterned coloured tiles, the bell tower, and inside the mosaic domes, the Crypt Church with its Pewabic tile arches and many side chapels. Open to everyone daily; guided tours Monday to Saturday.",
  accn='Run by the Basilica (400 Michigan Avenue NE). Free parking during opening hours: the main visitor lot is to the left of the church off Harewood Road NE, with a few spaces by the east side; the Brookland-CUA stop on the Metro Red Line is under half a mile away. Hours, Masses and tours from the Basilica\'s own Hours & Location page.',
  hours='Daily 6 a.m. to 6 p.m.; Sunday Mass 7:30, 9, 10:30, noon, 2:30 (Spanish), 4:30; weekday Mass 7, 8, 12:10, 5:15; tours Mon–Sat 9 a.m. to 3 p.m.',
  links=[W('Basilica of the National Shrine of the Immaculate Conception'),L('Basilica: Hours & Location','https://www.nationalshrine.org/hours-location/')],
  brick='?', arch='Maginnis & Walsh', archw='Wikipedia: by 1919 Shahan and McKenna chose drawings by the Boston firm of Maginnis & Walsh'),
N('rockwood-mansion-wilmington','Rockwood Mansion and Park','Wilmington','de','landmark','standing',39.7725,-75.5208,'exact','open','walk','','1851–1854',
  "A country house in the Rural Gothic manner built between 1851 and 1854 for Joseph Shipley, a Wilmington-born banker who had made his money in Liverpool and came home to retire. He had his English architect, George Williams, design it after his house in England without ever seeing the site. The Bringhurst family lived there from 1891 until 1965; the last of them left it to be enjoyed by the public, and New Castle County took over the mansion and its grounds in 1973 and restored it in 1999. It was listed on the National Register in 1976.",
  look='The Gothic mansion and conservatory in Brandywine blue gneiss, the porter\'s lodge, gardener\'s cottage and barn, stone walls across the estate, the walled garden, and a landscape garden ringed by a ha-ha. The mansion is shown as a museum of the 1890s; its present opening times were not checked.',
  accn='New Castle County park (county trail guide). County parks are open year-round, dawn to dusk; dogs on a leash. The mapped park lot is about 120 m west of the mansion. The county\'s and the museum\'s own web pages could not be opened when this was written, so the mansion\'s tour days and times are not given here: check with the county before going.',
  hours='Grounds daily, dawn to dusk (county park rules); mansion hours not checked',
  links=[W('Rockwood Museum and Park'),L('New Castle County: Rockwood Park trail guide (PDF)','https://delawaregreenways.org/wp-content/uploads/2021/02/Rockwood-Map.pdf')],
  th=[39.77210,-75.52210], thn='Rockwood Park lot',
  brick='no', arch='George Williams', archw='Wikipedia: Shipley had Williams design Rockwood Mansion'),
N('st-lukes-anglican-church-old-bonaventure','St. Luke\'s Anglican Church','Old Bonaventure','nl','worship','standing',48.287066,-53.428482,'site','view','drive','','1890–1892',
  "A small wooden outport church in the Gothic Revival manner, built by the people of Old Bonaventure between 1890 and 1892 after the first St. Luke's blew down in a storm. Wide hemlock boards from England were saved from the old church and used again, and men of the village gave their labour. A tower was added at the back in the mid-1900s. The church has been deconsecrated and holds no services; it was made a Registered Heritage Structure in 2011.",
  look='Narrow wooden clapboard, a steep gable roof that breaks to a lower pitch, pointed-arch windows of clear glass and the tower with its spire. One stained glass window over the altar remembers church members who died in the First World War. Interior not checked.',
  accn='No longer a working church; who owns it now is not stated on the heritage page. Look from the road.',
  links=[L('Heritage Foundation of Newfoundland and Labrador: St. Luke\'s Anglican Church','https://heritagenl.ca/?p=1386')],
  brick='no'),
N('soldiers-sailors-monument-duluth','Soldiers and Sailors Monument','Duluth','mn','curio','standing',46.78322,-92.10612,'site','public','walk','','1919',
  "A war memorial and flagpole in the middle of the public square of the Duluth Civic Center, honouring Duluth's veterans who served overseas. Cass Gilbert, architect of the Minnesota capitol, designed it. Sources differ on the year: SAH Archipedia says it was put up in 1919, Wikipedia about 1921. A fountain was added in front of it in the 1960s.",
  look="The flagpole rising from Gilbert's memorial, with an eagle at each corner and the last two lines of The Star-Spangled Banner around its top, guarded by Paul Wayland Bartlett's armoured figure, \"Patriotism Guards the Flag\".",
  accn='In the middle of the public square of the Duluth Civic Center, between the courthouse, City Hall and the Federal Building (SAH Archipedia); open to walk up to at any time. Pay lots and street parking on the streets round the square.',
  links=[W('Duluth Civic Center Historic District'),L('SAH Archipedia: Duluth Civic Center Historic District','https://sah-archipedia.org/buildings/MN-01-137-0023'),L('Pietist Schoolman: Duluth\'s Soldiers and Sailors Monument','https://pietistschoolman.com/2012/08/13/commemorating-wwi-in-minnesota-part-1/')],
  conf='mixed', brick='?', arch='Cass Gilbert', archw='SAH Archipedia: St. Paul architect Cass Gilbert designed the flagpole and monument',
  apart='st-louis-county-courthouse-duluth: the monument stands on its own in the square in front of the courthouse'),
]
PIN_NOTES={
 'basilica-national-shrine-immaculate-conception-dc':'Position from the Wikipedia article; the aerial shows it on the great dome.',
 'rockwood-mansion-wilmington':'Position from the lead row; the aerial shows it on the mansion. The parking point is the mapped lot inside the park.',
 'st-lukes-anglican-church-old-bonaventure':'Position from the map link on the Heritage NL page for the church; the aerial shows a small building beside the road there.',
 'soldiers-sailors-monument-duluth':'Position from the lead row; the aerial shows it in the middle of the civic square.',
}
