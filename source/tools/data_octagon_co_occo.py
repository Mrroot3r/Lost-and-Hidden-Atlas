from data_b import N
from data_ma import W
BATCH={'key':'octagon_co_occo','label':'Octagon houses and many-sided old buildings, Colorado','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('mccreery-hexagon-house-loveland','William H. McCreery House','Loveland','co','house','standing',40.39917,-105.06944,'site','view','drive','',
 'about 1900–',
 "William McCreery remembered an octagon house he had liked in Pittsburgh, so he had its plans sent out to Colorado. What he built from them has six sides. The walls are two bricks thick, under a mansard roof, with a two-story tower to match. He had bought the lots in 1888, and the house was finished by about 1900.",
 'A red-painted six-sided house with a steep mansard roof, a tower and a three-sided porch.',
 'Based on an octagon in Pittsburgh.',
 '746 North Washington Avenue. Private; it has been let out for weddings. Look from the sidewalk.',
 [W('William H. McCreery House'),NR('01000445')],
 brick='no',bcol='painted',arch='William H. McCreery',archw='the National Register form: he designed and built it from sent plans'),
]
PIN_NOTES={
 'mccreery-hexagon-house-loveland':'Published coordinate for the address; trees and shade hide the roof on the aerial.',
}
