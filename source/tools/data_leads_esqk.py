# December 6, 2026: three places from the leads queue: the Wyandotte Building in Columbus, Ohio; the original
# Henry Ford Hospital buildings in Detroit; and the lone stone chimney in Willowbrook Park, Staten Island.
from data_b import N
from data_ma import W

BATCH={'key':'leads_esqk','label':'Leads (December 6, 2026)','added':'2026-12-06 05:50'}

def NR(ref,label):
    return [label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]

PLACES=[
N('wyandotte-building-columbus','Wyandotte Building','Columbus','oh','civic','standing',39.9619,-83.00134,'exact','view','drive','','1897–1898',
  'An eleven-storey office building of 1897–1898 on West Broad Street, designed by the Chicago firm of D. H. Burnham and Company and counted as Columbus\'s first skyscraper and first steel-frame tower. John G. Deshler of the Deshler National Bank commissioned it and named it for the Wyandot people. It was a commercial failure and was sold to the State of Ohio in 1916 for offices; the state moved out in 1974 and the building was thoroughly renovated in 1979. Huntington Bank bought it in 2014 and announced in January 2023 that it would sell it.',
  look='A Chicago School front with vertical rows of bay windows, built to be fireproof, and arched entries trimmed in terra cotta; the interior had rich wood and marble finishes. What it is used for now was not checked; interior not checked. Across Broad Street from the Ohio Statehouse grounds.',
  accn='Privately owned office building; see it from the sidewalk on West Broad Street. Downtown street and garage parking.',
  links=[W('Wyandotte Building'),NR('72001013','National Register record')],
  brick='?',arch='D. H. Burnham and Company',archw='National Register record: "Burnham, Daniel, & Co."; Wikipedia: designed by Daniel Burnham\'s firm'),
N('henry-ford-hospital-detroit','Henry Ford Hospital, the original buildings','Detroit','mi','inst','standing',42.36703,-83.08431,'site','view','drive','','1912–1921',
  'A hospital begun in 1912 by a Detroit association to plans by William Stratton; when its money ran short Henry Ford took the project over in 1914, and the first seven buildings opened to patients on October 1, 1915. The main hospital, designed by Albert Wood of the Ford Motor Company and built by Albert A. Albrecht, was interrupted by the First World War, when the hospital served as U.S. Army General Hospital No. 36 until November 1919; it was finished in December 1921. The campus, still the working flagship of Henry Ford Health, was listed on the National Register in 2013 as a district.',
  look='The main hospital: six storeys of brick with a large octagonal central tower and symmetrical wings (the top two floors of the wings were added in 1957 to match). East of the 1950s clinic tower, a little below today\'s grade, is the M Unit, the first patient building: two and a half storeys of red brick with limestone trim and a red tile roof, like a Georgian house. The Clara Ford Nurses\' Home is red brick Georgian Revival. Interior not checked.',
  accn='A working hospital owned by Henry Ford Health; see the buildings from West Grand Boulevard and the public streets round the campus. Visitor parking is the hospital\'s own and is for patients and visitors.',
  links=[W('Henry Ford Hospital'),NR('13000671','National Register record')],
  brick='yes',bcol='red',arch='William Stratton; Albert Wood',builder='Albert A. Albrecht',archw='National Register form: the first buildings to plans by William Stratton; the main hospital by Albert Wood, Ford Motor Company, architect, Albert A. Albrecht, builder'),
N('willowbrook-park-stone-chimney','Stone chimney in Willowbrook Park','Staten Island','nyc','curio','ruins',40.59683,-74.15429,'site','public','walk','','',
  'A lone stone chimney and hearth standing in the woods of Willowbrook Park. NYC Parks says it is probably what is left of a mill on John J. Corson\'s farm: accounts from the early 1900s place it in a building beside Corson\'s "Great Wheel" on Corson\'s Brook, which has since been filled in. The Corsons were among Staten Island\'s first settlers; Cornelius Corson appears on two land patents of 1680. No source gives the year it was built.',
  look='A tall chimney with its hearth, alone among the trees beside the White Trail, about ten minutes\' walk into the park. A naturalist quoted by Forgotten New York says its stones are not local but were carried here by an Ice Age glacier.',
  accn='Willowbrook Park, run by NYC Parks; follow the White Trail. Park parking and hours not checked.',
  links=[['NYC Parks: Willowbrook Park highlights','https://www.nycgovparks.org/parks/willowbrook-park/highlights/19899'],['Forgotten New York: Willowbrook Park','https://forgotten-ny.com/?p=113456']],
  conf='mixed',brick='no'),
]

PIN_NOTES={
 'wyandotte-building-columbus':'The coordinates in the Wikipedia article, at 21 West Broad Street; the aerial shows the pin on the tower at that corner.',
 'henry-ford-hospital-detroit':'The coordinates in the Wikipedia article; the aerial shows the pin on the octagonal tower of the main hospital.',
 'willowbrook-park-stone-chimney':'The OpenStreetMap point mapped as "Historic Stone Chimney", inside Willowbrook Park; the leaf-off aerial shows only woods, and the chimney itself was not picked out.',
}
