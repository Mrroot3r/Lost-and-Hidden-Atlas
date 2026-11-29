# November 29, 2026: buildings named in an Old World Exploration video of Ohio favourites (region oh), checked one
# by one against sources. Most of the buildings it names are gone or already on the Atlas; this one was not.
# Sources: the Ohio Masonic Home's own newsletter (The Ohio Beacon, "Your Ohio Masonic Home - Think You Know Us?")
# and the American Legion's memorial register entry for the Ohio Masonic Home Veterans Memorial.
from data_b import N

BATCH = {'key': 'ohiofav_jngj', 'label': 'Ohio favourites (from a video)', 'added': '2026-11-29 17:34'}

PLACES = [
N('bushnell-hall-ohio-masonic-home-springfield', 'Bushnell Hall, Ohio Masonic Home', 'Springfield', 'oh', 'inst',
  'standing', 39.92132, -83.86007, 'area', 'view', 'drive', '', '1892–1895',
  'The first building of the Ohio Masonic Home, a home set up by the Grand Lodge of Ohio after an 1888 campaign led '
  'by William B. Hillman, for Master Masons in need, their wives, widows and orphans. Its cornerstone was laid in '
  '1892 and the first resident came in 1895. The home still runs on the same ground west of Springfield as a '
  'retirement community, one of three campuses of the Ohio Masonic Home.',
  'The home\'s oldest building, called Bushnell. In front of it are three etched stones with plaques, a memorial to '
  'the children raised at the home who served in the two world wars and to Ohio Masons who served in Korea and '
  'Vietnam. Which building on the campus is Bushnell Hall was not confirmed from the aerial: the pin is on the '
  'round garden among the main buildings. What it is built of was not checked. Interior not checked.',
  '', 'A private retirement community at 2655 West National Road, west of Springfield; residents live here. '
  'Look from the campus drives and do not enter the buildings; the public visiting rules were not checked.',
  [['The Ohio Beacon: Your Ohio Masonic Home - Think You Know Us?', 'https://theohiobeacon.com/?p=2712'],
   ['American Legion: Ohio Masonic Home Veterans Memorial',
    'https://legion.org/memorials/united-states/ohio/united-states-ohio-ohio-masonic-home-veterans-memorial']],
  conf='mixed', brick='?'),
]

PIN_NOTES = {
  'bushnell-hall-ohio-masonic-home-springfield': 'The address 2655 West National Road places the campus; the pin '
    'is on the round garden among the main buildings on the aerial, because no source read says which of them is '
    'Bushnell Hall, so the pin marks the area only.',
}
