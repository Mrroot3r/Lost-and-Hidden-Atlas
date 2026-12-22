# December 22, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: the St. James Hotel (Walnut Square), Philadelphia; the Warner Hollywood (Hollywood Pacific) Theatre,
# Los Angeles; Vernon Center green, New York; the Dial-Goza House, Madison, Florida; the William Brinton 1704 House,
# Chadds Ford, Pennsylvania; the Clyde Iron Works marker, Clyde, New York.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_gpjk','label':'Leads settled: a Trumbauer hotel, a Hollywood movie palace, a 1704 stone house and a village green','added':'2026-12-22 22:54'}

PLACES=[
N('st-james-hotel-philadelphia','St. James Hotel (Walnut Square Apartments)','Philadelphia','pae','hotel','standing',39.94884,-75.16195,'site','view','walk','','1901; 1904',
  "A twelve-storey hotel on Walnut Street designed by Horace Trumbauer and built in 1901 as the St. James Hotel, with an addition of 1904, Wikipedia and the National Register record say. It later became the Walnut Square Apartments, and was listed on the National Register in 1976.",
  look="A tall early-1900s block at 1226 to 1232 Walnut Street, a few doors from 13th Street. What survives inside was not checked.",
  hook='Horace Trumbauer\'s 1901 hotel, two blocks from the Bellevue.',
  accn="A private apartment building: look from the sidewalk of Walnut Street. Street parking and garages in Center City.",
  links=[W('St. James Hotel (Philadelphia)'),L('National Register record 76001671','https://npgallery.nps.gov/AssetDetail/NRIS/76001671')],
  brick='?',arch='Horace Trumbauer',archw='National Register record (architect Trumbauer, Horace) and Wikipedia'),

N('warner-hollywood-theatre-los-angeles','Warner Hollywood Theatre (Hollywood Pacific Theatre)','Los Angeles','ca','theatre','standing',34.10200,-118.33060,'site','view','walk','','1927–1928',
  "Built for Warner Bros. on Hollywood Boulevard at Wilcox Avenue and designed by the theatre architect G. Albert Lansburgh, it cost about $2 million, $750,000 over budget, and was Hollywood's first movie theatre designed for sound, Wikipedia says. It was meant to open in 1927 with The Jazz Singer but opened on April 26, 1928, with Al Jolson as master of ceremonies; radio station KFWB had a studio in the building, with two masts on the roof. It became the Warner Cinerama in 1953 and the Hollywood Pacific in 1968, and closed as a cinema in 1994 after damage from the Northridge earthquake and from subway building. A church used it from 2008 to 2013, and Wikipedia says it has stood empty since, its owner calling a restoration not viable.",
  look="A Spanish Renaissance front with ornate grillwork and Churrigueresque detail between tall pilasters, Wikipedia says, on the corner of Hollywood Boulevard and Wilcox Avenue; the 1928 radio masts are part of the building's history. The theatre is closed and the inside was not checked.",
  hook='Hollywood\'s first theatre built for talking pictures, empty since 2013.',
  accn="Privately owned (Robertson Properties Group, Wikipedia) and closed: look from the sidewalks of Hollywood Boulevard and Wilcox Avenue. A Los Angeles Historic-Cultural Monument (1993). Metro B Line at Hollywood/Wilcox nearby; paid parking in the area.",
  links=[W('Hollywood Pacific Theatre'),L('National Register record 85000704','https://npgallery.nps.gov/AssetDetail/NRIS/85000704')],
  brick='?',arch='G. Albert Lansburgh',archw='Wikipedia: designed by G. Albert Lansburgh'),

N('vernon-center-green','Vernon Center green (Vernon Center Green Historic District)','Vernon Center','cny','town','standing',43.05222,-75.50194,'site','public','walk','','1798 on',
  "A six-acre village green of the New England kind laid out in 1798, which Wikipedia calls a rare survivor in central New York. On May 10, 1822 the landowners round it signed a deed giving up any claim to it, to remain a public square for public use forever. Around it stand the Parkside United Methodist Church and its parsonage and the Vernon Center Presbyterian Church, and on it a gazebo of 1901; the green was listed on the National Register as a historic district in 1985.",
  look="The open green with its 1901 gazebo, which the Register nomination called a distinctive example of late Victorian park architecture (as Wikipedia quotes it), and the two churches facing it. The churches' dates were not found; their insides were not checked.",
  hook='A New England green deeded for public use forever in 1822.',
  accn="The green is a public square; the churches are seen from the street. Street parking round the green.",
  links=[W('Vernon Center Green Historic District'),L('National Register record 85002431','https://npgallery.nps.gov/AssetDetail/NRIS/85002431')],
  brick='?'),

N('dial-goza-house-madison-fl','Dial-Goza House','Madison','fl','mansion','standing',30.47030,-83.41479,'area','view','walk','','about 1880',
  "A late Victorian mansion built about 1880 for Major William H. Dial (1830-1905), a Confederate veteran and surveyor who had come to Madison from South Carolina in the 1850s, says the state historical marker put up in front of it in 1995. The marker calls it one of the finest Italianate houses in north Florida. It was listed on the National Register in 1973.",
  look="Bay windows, a cupola on the roof and an unusual bowed porch across the front, with bracketed cornices, pedimented windows and much late-1800s millwork, the marker says. The Florida historical marker stands in front.",
  hook='Italianate millwork and a bowed porch in north Florida.',
  accn="A private house at 105 NE Marion Street: look from the street. Who owns it now and whether it ever opens were not checked. Street parking.",
  links=[W('Dial-Goza House'),L('Florida Historical Marker: Dial-Goza House','https://markers.flheritage.com/home/details/458'),L('National Register record 73000585','https://npgallery.nps.gov/AssetDetail/NRIS/73000585')],
  brick='?',hours=''),

N('william-brinton-1704-house','William Brinton 1704 House','Chadds Ford Township','pae','house','standing',39.89639,-75.56111,'site','open','drive','','1704',
  "A stone house built in 1704 by William Brinton the younger, which one family lived in for more than 150 years, Wikipedia says; it was sold out of the family in 1860, and a serpentine stone wing was added in 1881. Brinton descendants bought it back in 1947, and in the 1950s the architect G. Edwin Brumbaugh restored it to its first form, taking off the 1881 wing and other Gothic additions. It stood in the ground of the Battle of Brandywine in 1777, Thomas Eakins painted it in 1878, and it was made a National Historic Landmark in 1967.",
  look="A rectangular house of local stone laid in courses of uneven height, with a steep roof and pent eaves over the first-floor windows; its leaded diamond-paned windows are reproductions, Wikipedia says. A museum shown by its own association; what else is inside was not checked.",
  hook='A 1704 Quaker stone house put back to how it was built.',
  accn="A house museum of the Brinton association at 21 Oakland Road, West Chester (south of Brinton's Bridge Road). Admission $10 an adult, $5 a child 12 and under, by its own site; out-of-season visits by arrangement. Brinton Run Preserve is across the road.",
  links=[W('William Brinton 1704 House'),L('William Brinton 1704 House Museum','https://www.brintonfamily.org')],
  brick='no',hours='May to October: Saturdays and Sundays 1 to 5 p.m.'),

N('clyde-iron-works','Clyde Iron Works (marker)','Clyde','cny','industry','marker',43.08244,-76.86789,'site','public','walk','','about 1831–1954',
  "An iron works set up here about 1831 that made farm implements and later boilers and traction and portable steam engines; it closed in 1954, says the Pomeroy Foundation's marker of 2018.",
  look="The marker on Ford Street. Whether any of the works' buildings stands was not found.",
  hook='Steam engines made in a canal village until 1954.',
  accn="The marker is on the south side of Ford Street, about 0.1 mile west of Genesee Street (Route 31), at 44 Ford Street. The ground behind it is private. The marker stands by the public street. Street parking.",
  links=[L('HMdb: Iron Works marker','https://www.hmdb.org/m.asp?m=157125')],
  brick='?'),
]

PIN_NOTES={
 'st-james-hotel-philadelphia':'Address point for 1226 Walnut Street from the ArcGIS geocoder, on a tall building on the aerial.',
 'warner-hollywood-theatre-los-angeles':'Wikipedia\'s point, on the large building at the north-west corner of Hollywood Boulevard and Wilcox Avenue on the aerial.',
 'vernon-center-green':'Wikipedia\'s point for the district, in the middle of the oval green on the aerial.',
 'dial-goza-house-madison-fl':'The ArcGIS geocoder\'s street-line point for 105 NE Marion Street, on the street; Wikipedia\'s point is about 190 m east, in a yard among trees, and the aerial does not show which house it is, so the pin marks the area only.',
 'william-brinton-1704-house':'Wikipedia\'s point, on a clump of trees on the east side of Oakland Road; the buildings of the place stand just south of it on the aerial, and which is the house was not settled.',
 'clyde-iron-works':'The marker\'s position as given on HMdb, on Ford Street beside small buildings; the large works buildings west of it on the aerial were not matched to the iron works.',
}
