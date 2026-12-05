# December 5, 2026: a "leads" session (PROMPTS.md job 3), two places from the lead queue. Sources read: the National
# Register record for the Toledo power station, the Holy Toledo History page and the Clio entry on it; Brownstoner's
# Building of the Day and Wikipedia's St. Ann & the Holy Trinity Church for the old St. Ann's in Brooklyn. Pins looked at
# on the aerial.
from data_b import N
from data_ma import W
BATCH={'key':'leads_mefe','label':'Leads: a Toledo power station and old St. Ann\'s, Brooklyn','added':'2026-12-05 04:49'}

def L(t,u): return [t,u]

PLACES=[
N('toledo-traction-power-station','Toledo Traction Company Power Station (Water Street Station, ProMedica headquarters)','Toledo','oh','industry','standing',41.650556,-83.5325,'site','view','walk','','1895–1985',
  'A brick power plant on the Maumee riverfront at Water and Summit Streets, built from 1895 to 1897 for the Toledo Traction Company to designs by D. H. Burnham and Company of Chicago, on the ground of old grain elevators. It made electricity for the streetcars first and for lights and buildings second, and was enlarged six times by 1910. From 1929 it sent steam heat to downtown buildings, nearly 300 of them at its peak in the 1950s, until it was retired in 1985. It stood empty for about thirty years; ProMedica bought it in 2015 and made it its headquarters. It was listed on the National Register in 2003.',
  look='A long arcaded brick power house beside Promenade Park, its round-arched bays facing the river. The Burnham firm\'s other Toledo building, the Second National Bank tower, stands across Summit Street. The inside is offices and was not checked for visitors.',
  accn='Company headquarters (ProMedica): look from Water Street, Summit Street and the riverfront walk in Promenade Park, a city park. Downtown Toledo has metered streets and public garages; their hours and fees were not checked.',
  links=[L('National Register record (03000555)','https://npgallery.nps.gov/AssetDetail/NRIS/03000555'),L('Holy Toledo History: Water Street Station','https://www.holytoledohistory.com/post/water-street-station'),L('Clio: Toledo Traction Company Power Station / ProMedica Headquarters','https://theclio.com/entry/91306')],
  brick='yes',bcol='red',arch='D. H. Burnham and Company',archw='Holy Toledo History: designed by Daniel H. Burnham & Company of Chicago; the National Register record names D. H. Durnham [sic] and Company'),
N('st-anns-church-clinton-street-brooklyn','Old St. Ann\'s Church (Packer Collegiate Institute)','Brooklyn (Brooklyn Heights)','nyc','worship','standing',40.69230,-73.99321,'exact','view','walk','','1867–1878',
  'The third home of St. Ann\'s, Brooklyn\'s oldest Episcopal parish, at Clinton and Livingston Streets: a Gothic church of banded brownstone and sandstone with spires, buttresses and pointed windows of stained glass, designed by James Renwick Jr. of Renwick & Sands. Its dates are not settled: Brownstoner gives 1867–69 and Wikipedia 1877–78. The parish had moved here because its church on Sands Street stood in the way of the Brooklyn Bridge. In 1969 St. Ann\'s joined Holy Trinity on Montague Street and sold this building to the Packer Collegiate Institute next door, which uses it as an auditorium and kept the glass and the outside detail. It is in the Brooklyn Heights Historic District.',
  look='A banded stone Gothic church on the corner, with its spires, buttresses, crockets and tall pointed windows of stained glass. It belongs to a school; the inside was not checked for visitors.',
  accn='Owned by the Packer Collegiate Institute, a private school: look from Clinton and Livingston Streets. Street parking in Brooklyn Heights is scarce; the Borough Hall subway stations are a few blocks east.',
  links=[L('Brownstoner: Building of the Day, 131 Clinton Street','https://www.brownstoner.com/architecture/building-of-the-day-131-clinton-street/'),L('Wikipedia: St. Ann & the Holy Trinity Church (on this older building)','https://en.wikipedia.org/w/index.php?title=St._Ann_%26_the_Holy_Trinity_Church')],
  conf='mixed',brick='?',arch='Renwick and Sands',archw='Brownstoner: architect Renwick & Sands, James Renwick Jr. the main architect; Wikipedia: designed by James Renwick Jr. of Renwick & Sands',
  apart='st-ann-holy-trinity-brooklyn: the parish\'s present church on Montague Street, two blocks away; this is its old building, now a school\'s'),
]

PIN_NOTES={
  'toledo-traction-power-station':'The National Register list point; on the aerial it falls on the long riverfront power house by Promenade Park.',
  'st-anns-church-clinton-street-brooklyn':'ArcGIS address point for 131 Clinton Street, at the Livingston Street corner; on the leaf-off aerial it is on the long gabled church roof at the corner.',
}
