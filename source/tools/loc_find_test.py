#!/usr/bin/env python3
"""Test of tools/loc_find.py: which of the Library of Congress's survey photographs may be offered for a place.
   python3 tools/loc_find_test.py        (made-up answers; the Library is not asked)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loc_find as L, photo_find as pf
fails = []
def ok(name, cond, extra=''):
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(extra)[:500]))
    if not cond: fails.append(name)
S = {'id': 'watervliet-arsenal-building-1', 'name': 'Watervliet Arsenal, Building No. 1', 'town': 'Watervliet', 'reg': 'alb'}
def res(pk, title): return {'pk': pk, 'title': title, 'call_number': 'HABS NY,1-WAVL,1/1--1', 'image': {'full': 'https://tile.loc.gov/storage-services/service/pnp/habshaer/ny/ny1500/ny1534/photos/%sr.jpg' % pk.split('.')[-1], 'thumb': 'x'}, 'links': {'item': 'https://www.loc.gov/pictures/collection/hh/item/%s/' % pk}}
TAIL = ' - Watervliet Arsenal, Building No. 1, Mettler Road between Dalliba Avenue & Bricker Lane, Watervliet, Albany County, NY'
R = [res('ny1534.photos.114790p', '1.  EAST FRONT AND NORTH SIDE' + TAIL),
     res('ny1534.photos.114804p', '15.  Photograph of line drawing in possession of the Watervliet Arsenal Museum, New York. BASEMENT PLAN' + TAIL),
     res('ny1534.photos.114805p', '16.  Photocopy of photograph (original print in the arsenal museum), ca. 1890' + TAIL),
     res('ny1534.sheet.00001a', 'Sheet 1: plans' + TAIL),
     res('oh0001.photos.000001p', '1.  SOUTH FRONT - Watervliet Arsenal, Building No. 1, Main Street, Watervliet, Lucas County, OH'),
     res('ny0999.photos.000002p', '2.  GENERAL VIEW - Erie Canal Lock 2, Broadway, Watervliet, Albany County, NY')]
C = L.candidates(R, S)
ok('a survey photograph of the place, in its town and state, is offered', [c['pk'] for c in C] == ['ny1534.photos.114790p'], [c['pk'] for c in C])
ok('a copy of somebody else\'s drawing or photograph is not: the Library says those may be restricted', not any(c['pk'].endswith(('114804p', '114805p')) for c in C))
ok('nor a measured drawing, a place of the same name in another state, or another place in the same town', len(C) == 1)
c = C[0]
ok('the larger copy of the picture is the one asked for, and the page is the item\'s own', c['img'].endswith('114790pv.jpg') and c['page'] == 'https://www.loc.gov/pictures/item/ny1534.photos.114790p/', c)
ok('the credit is the survey\'s name', c['by'] == 'Historic American Buildings Survey' and L.survey('HAER PA,2-PITBU,65-') == 'Historic American Engineering Record' and L.survey('HALS CA-1') == 'Historic American Landscapes Survey', c['by'])
# A survey also copies old photographs without saying "photocopy" (a bridge builder's album of 1896, a newspaper's picture of 1907), and files
# views of other, unnamed structures under a record's name. Neither is the survey's own photograph of this place (December 6, 2026).
R2 = [res('ny1534.photos.200001p', 'CLEAR FORK OF THE BRAZOS SUSPENSION BRIDGE, CIRCA 1896, SHOWING INCLINED STAY CABLES.  3/4 VIEW FROM BELOW.' + TAIL),
      res('ny1534.photos.200002p', '3.  Historic American Buildings Survey Photograph by New Harmony Register 1907 WEST (FRONT) ELEVATION' + TAIL),
      res('ny1534.photos.200003p', 'UNIDENTIFIED CATENARY SUSPENSION BRIDGE ON RIVETED METAL PIERS, SHOWING HOWE PIPE TRUSS RAILING' + TAIL),
      res('ny1534.photos.200004p', '2.  HISTORIC AMERICAN BUILDINGS SURVEY. HOMER FAUNTLEROY PHOTOGRAPHER. APRIL 7, 1934. VIEW FROM SOUTHWEST.' + TAIL),
      res('ny1534.photos.200005p', '4.  VIEW OF EXTERIOR 1946' + TAIL),
      res('ny1534.photos.200006p', '7.  WEST ELEVATION, HEADFRAME, c. 1977 APPEARANCE' + TAIL)]
C2 = [c['pk'][-7:] for c in L.candidates(R2, S)]
ok('a view dated before the surveys began (1933) is somebody else\'s photograph, copied: not offered', '200001p' not in C2 and '200002p' not in C2, C2)
ok('nor a view the survey itself calls unidentified', '200003p' not in C2, C2)
ok('a view dated 1934 or later, or one that names an earlier and a later year, still is', C2 == ['200004p', '200005p', '200006p'], C2)
ok('look can start further down a long list: the first shown is the one asked for', L.page(list(range(1, 24)), 11) == (11, list(range(11, 21))) and L.page(list(range(1, 24)), 0) == (1, list(range(1, 11))) and L.page([1, 2], 9) == (1, [1, 2]), [L.page(list(range(1, 24)), 11)])
row = L.row(c, 1024, 819, '2026-12-05')
ok('and the row it writes passes the Atlas\'s own check', pf.row_problem(row) == '' and row[7] == 'loc' and row[4] == 'Public domain', [row, pf.row_problem(row)])
ok('what the Library is asked is the place\'s name and its town', 'Watervliet Arsenal' in L.query(S) and 'Watervliet' in L.query(S) and len(L.query(S)) < 90, L.query(S))
ok('a "none" for the Library is told from a "none" for Commons', L.is_loc_none(('', '2026-12-05', 'Library of Congress: three views, all of the wrong wing', 3)) and not L.is_loc_none(('', '2026-12-05', 'nothing on Commons', 3)))
SS = [{'id': 'a'}, {'id': 'b'}, {'id': 'c'}, {'id': 'd'}]
ok('the queue counts only places still on the map, with no picture and no "none" for the Library', L.waiting(SS, {'b': ['x']}, {'c': ('', '2026-12-05', 'Library of Congress: wrong wing', 3), 'd': ('', '2026-12-05', 'nothing on Commons', 3)}, {'a': 2, 'b': 1, 'c': 3, 'd': 1, 'gone-place': 4}) == 2)
print('%d FAILED' % len(fails) if fails else 'loc_find test passed'); sys.exit(1 if fails else 0)
