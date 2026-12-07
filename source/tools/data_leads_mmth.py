# December 7, 2026: leads from the queue (tools/leadq.py), three of them names taken from videos about Davenport, Spokane
# and Pittsburgh (the videos were tips only; nothing in these entries comes from them). Sources opened: Wikipedia as raw
# text, the National Register record for St. Mary's, Spokane Historical, the Pacific Coast Architecture Database and the
# Spokane church's own page.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_mmth','label':'Leads: Davenport, Spokane, Pittsburgh','added':'2026-12-07 07:50'}
PLACES=[
N('st-marys-catholic-church-davenport-ia','St. Mary\'s Catholic Church (former)','Davenport','ia','worship','standing',41.52546,-90.59451,'site','view','walk','','1867–',
  'The church of a parish founded in 1867 in the west end of Davenport; Bishop John Hennessy laid the cornerstone on July 21, 1867, and the church cost $25,000. A rectory followed ten years later, and a school and convent across Fillmore Street were finished in 1901 to designs by the Davenport firm Clausen & Burrows. A fire from a faulty smoke stack did about $50,000 of damage on Christmas Eve 1947. The parish was merged into St. Anthony\'s downtown in July 2020, and that December the whole complex was bought by Humility Homes & Services, a nonprofit run by the Congregation of the Humility of Mary that houses people who are homeless.',
  look='A Romanesque Revival church of dark red brick on a rectangular plan, with corbelling, brick pilasters framing tall narrow round-arched windows, and a central bell tower about 135 feet high, most richly worked near its top. The rectory beside it and the school across the street are red brick too; the convent has been covered in vinyl siding. Wikipedia says the religious furnishings were to be taken out and the church turned into a centre where people setting up a home get household goods free; what is inside now was not checked.',
  hook='A 135-foot brick tower over the west end, and a church that now furnishes homes.',
  accn='Owned by Humility Homes & Services since December 2020 (Wikipedia); no longer a parish church, so no services. The church and rectory are at Fillmore and West Sixth streets, the former school and convent across Fillmore. Seen from the street; parking not checked.',
  links=[W('St. Mary\'s Catholic Church (Davenport, Iowa)'),L('National Register record: St. Mary\'s Roman Catholic Church Complex','https://npgallery.nps.gov/AssetDetail/NRIS/84001558')],
  brick='yes', bcol='red',
  arch='Victor Hout; Clausen & Burrows',
  archw='National Register record for St. Mary\'s Roman Catholic Church Complex, which lists both as architects of the complex; Wikipedia names Clausen & Burrows for the 1901 school and convent'),
N('first-presbyterian-church-spokane-wa','First Presbyterian Church','Spokane','wa','worship','standing',47.65283,-117.43288,'site','open','walk','','1910–',
  'Spokane\'s first Presbyterian congregation was founded in 1883 and met in halls and an opera house before building on Monroe and Riverside, a lot it sold to the Spokesman-Review three years later. The Great Spokane Fire of 1889 destroyed its belongings, and it built again at Second and Jefferson in 1890. In 1910 it made its last move, to this Gothic Revival church at Fourth and Cedar designed by Loren Leighton Rand. A gym, classrooms and a kitchen were added in 1952.',
  look='A Gothic Revival church with large stained glass windows modelled on those of the Sainte-Chapelle in Paris (the Willet studios of Philadelphia repaired them in 1993) and one of the largest pipe organs in the city. Spokane Historical says the outside has kept nearly all of its original character, apart from the 1952 addition on one side. The walls are a pale tan in photographs; whether they are brick or stone was not checked. The inside can be seen at the Sunday service.',
  hook='Sainte-Chapelle glass in downtown Spokane.',
  accn='An active Presbyterian church at 318 South Cedar Street, near the Maple Street exit of Interstate 90. Sunday worship at 10 a.m. and church office Monday to Thursday 8:30 a.m. to 1:30 p.m., from the church\'s own page. Parking not checked.',
  links=[L('Spokane Historical: The First Presbyterian Church','https://spokanehistorical.org/items/show/493'),L('Pacific Coast Architecture Database: First Presbyterian Church, Spokane','https://pcad.lib.washington.edu/building/14586'),L('First Presbyterian Church: About','https://earthworm-heptagon-nkb9.squarespace.com/about')],
  brick='no', bcol='maybe', hours='Sunday worship 10 a.m.',
  arch='Loren Leighton Rand',
  archw='Spokane Historical: "Designed by architect Loren Leighton Rand"; the Pacific Coast Architecture Database gives the same'),
N('h-j-heinz-company-complex-pittsburgh','H. J. Heinz Company complex (Heinz Lofts)','Pittsburgh','paw','industry','standing',40.45444,-79.99083,'site','view','walk','','1907–1937',
  'The food company founded by Henry J. Heinz in 1876 built its main works here on the north bank of the Allegheny, in the Troy Hill neighbourhood. Some twenty earlier wooden buildings went up from 1888; from 1906 to 1930 they were replaced in steel and concrete behind Romanesque Revival fronts, Heinz\'s own taste, kept even after his death in 1919. Several were pulled down in the 1950s. By 2001 most of the old buildings had stood empty for years and Heinz sold them to a developer; the complex was listed on the National Register in 2002.',
  look='Nine contributing buildings of 1907 to 1937: the Administration Building of 1907, Beaux-Arts in terra cotta, stone and brick; its 1937 annex in blond brick; and the Bean, Power, Shipping, Meat, Cereal, Reservoir and Service and Auditorium buildings, all red brick and stone in the Romanesque Revival style. A sign reading "HEINZ LOFTS" spans between the Meat and Cereal buildings. Two buildings are not counted as historic: a 1958 research building and a guard booth.',
  hook='Pickle money in Romanesque brick.',
  accn='Private. The Cereal, Bean, Meat and Reservoir buildings have been Heinz Lofts apartments since 2005 (the Shipping Building is their garage), and the Service and Auditorium Building has been apartments since 2014, now The Preserve at Heinz; the Administration Building and its annex were sold to another developer in 2016 (Wikipedia). Seen from the public streets; no public access inside. Parking not checked.',
  links=[W('H. J. Heinz Company complex')],
  brick='yes', bcol='red'),
]
PIN_NOTES={
 'st-marys-catholic-church-davenport-ia':'The building OpenStreetMap maps as Saint Marys Church, about 40 m north of Wikipedia\'s point for the complex. On the aerial the church cannot be told for certain from the other buildings of the complex, so the pin marks the complex rather than the church itself.',
 'first-presbyterian-church-spokane-wa':'Address lookup of 318 South Cedar Street, Spokane.',
 'h-j-heinz-company-complex-pittsburgh':'Wikipedia\'s point for the complex, in Troy Hill on the north bank of the Allegheny.',
}
