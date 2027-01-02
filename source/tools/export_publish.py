#!/usr/bin/env python3
"""Puts the places' files (tools/export.py) on the release tagged "data", so each has one address that never changes:
    https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/releases/download/data/lost-hidden-atlas-places.csv    (.kml, .geojson)

The owner, January 2, 2027: "I want to put that in a link in any video that I have that uses it ... Automatically publishing it
is a great idea." The site workflow runs this after it has published a build (.github/workflows/site.yml):

    python3 source/tools/export_publish.py <folder with the files> [<the commit they were built from>]

It needs gh, signed in (GH_TOKEN), and GITHUB_REPOSITORY. Three things it is careful about (test: tools/export_publish_test.py):

  1. The release is never GitHub's "latest" release. The Android app asks GitHub for the latest release to learn whether a newer
     app is out (appNewAsk in app.js); if that were this release, no reader would be offered an update. It is made with
     make_latest=false, every change to it says so again, and each run ends by asking GitHub which release is the latest and,
     if it is this one, making the newest app build the latest again.
  2. A link must not break. The new files go up under a second name (".new"); only when all three are up is each old file
     taken away and its new one given the name, in two requests one after the other. A file that will not go up leaves the
     three old files as they were.
  3. The files are replaced when the ones on the release are older than ATLAS_EXPORT_HOURS (20): about once a day, not after
     each of a day's many site builds. 0 replaces them now.

A release the files cannot be put on is a warning on the run and a failed step, never a failed site build: the step is allowed to
fail (continue-on-error).
"""
import datetime, json, os, re, shutil, subprocess, sys, tempfile, time
TAG = 'data'
NAMES = ['lost-hidden-atlas-places.' + x for x in ('csv', 'kml', 'geojson')]
NOTE = 'lost-hidden-atlas-data.md'
TITLE = "The Atlas's places as files: spreadsheet, map file, GeoJSON"
GH = os.environ.get('ATLAS_GH', 'gh')
REPO = os.environ.get('GITHUB_REPOSITORY', '')

class Refused(Exception): pass
def gh(*a):
    r = subprocess.run([GH] + list(a), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode: raise Refused((r.stderr or r.stdout).strip()[-300:] or 'gh ended with %d' % r.returncode)
    return r.stdout
def api(path, method='GET', **f):
    """one request to GitHub; None when it answers 'not found'"""
    a = ['api'] + (['-X', method] if method != 'GET' else []) + ['repos/%s/%s' % (REPO, path)]
    for k, v in f.items(): a += ['-F' if str(v).startswith('@') or isinstance(v, bool) else '-f', '%s=%s' % (k, str(v).lower() if isinstance(v, bool) else v)]
    try: out = gh(*a)
    except Refused as e:
        if 'HTTP 404' in str(e): return None
        raise
    return json.loads(out) if out.strip() else {}
def warn(t): print('::warning::' + t)
def age_h(t): return (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.strptime(t, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc)).total_seconds() / 3600

def not_latest():
    """the release must never be the one GitHub calls the latest: the app reads that to find a newer app"""
    try:
        top = api('releases/latest')
        if not top or top.get('tag_name') != TAG: return
        rels = api('releases?per_page=100') or []
        apps = sorted((r for r in rels if re.fullmatch(r'app-\d+', r.get('tag_name') or '') and not r.get('draft') and not r.get('prerelease')), key=lambda r: int(r['tag_name'][4:]))
        if apps:
            api('releases/%s' % apps[-1]['id'], 'PATCH', make_latest='true')
            warn('The "data" release had become the latest release, which the app reads to find a newer app: %s is the latest again.' % apps[-1]['tag_name'])
        else:
            api('releases/%s' % top['id'], 'PATCH', prerelease=True, make_latest='false')      # no app build to point at: a pre-release is never the latest
            warn('The "data" release had become the latest release and there is no app build to put in its place: it is marked a pre-release.')
    except Refused as e: warn('Could not check which release is the latest: %s' % e)

def main():
    if len(sys.argv) < 2 or not REPO: print(__doc__); return 2
    folder = sys.argv[1]; sha = sys.argv[2] if len(sys.argv) > 2 else ''
    every = float(os.environ.get('ATLAS_EXPORT_HOURS', '20') or 20)
    lack = [n for n in NAMES if not os.path.isfile(os.path.join(folder, n)) or os.path.getsize(os.path.join(folder, n)) < 1000]
    if lack: warn('The places\' files were not put on the release: %s missing from %s.' % (', '.join(lack), folder)); return 1
    note = os.path.join(folder, NOTE)
    try:
        rel = api('releases/tags/' + TAG)
        if rel:
            on = {x['name']: x for x in rel.get('assets', []) if x.get('state', 'uploaded') == 'uploaded'}
            if all(n in on for n in NAMES) and every > 0 and max(age_h(on[n]['updated_at']) for n in NAMES) < every:
                print('The files on the release are %.0f hours old: left as they are (replaced when older than %g hours).' % (max(age_h(on[n]['updated_at']) for n in NAMES), every))
                not_latest(); return 0
        else:
            f = {'tag_name': TAG, 'name': TITLE, 'make_latest': 'false'}
            if sha: f['target_commitish'] = sha
            if os.path.isfile(note): f['body'] = '@' + note
            rel = api('releases', 'POST', **f)
            print('Made the release "%s".' % TAG)
        rid = rel['id']
        # anything left under a second name by a run that was cut off
        for x in rel.get('assets', []):
            if x['name'].endswith('.new'): api('releases/assets/%s' % x['id'], 'DELETE')
        # 1. all three up, under a second name
        tmp = tempfile.mkdtemp(prefix='atlas-export-up-')
        try:
            for n in NAMES:
                shutil.copyfile(os.path.join(folder, n), os.path.join(tmp, n + '.new'))
                gh('release', 'upload', TAG, os.path.join(tmp, n + '.new'), '--repo', REPO)
                os.remove(os.path.join(tmp, n + '.new'))
        except Refused as e:
            for x in (api('releases/tags/' + TAG) or {}).get('assets', []):
                if x['name'].endswith('.new'):
                    try: api('releases/assets/%s' % x['id'], 'DELETE')
                    except Refused: pass
            warn('The places\' files were not replaced on the release (the ones there stay): %s' % e); not_latest(); return 1
        finally: shutil.rmtree(tmp, ignore_errors=True)
        # 2. each old file away and its new one under the name, one request after the other
        now = {x['name']: x for x in (api('releases/tags/' + TAG) or {}).get('assets', [])}
        for n in NAMES:
            if n + '.new' not in now: raise Refused('%s did not arrive' % n)
        for n in NAMES:
            if n in now: api('releases/assets/%s' % now[n]['id'], 'DELETE')
            for go in range(4):
                try: api('releases/assets/%s' % now[n + '.new']['id'], 'PATCH', name=n); break
                except Refused:
                    if go == 3: raise
                    time.sleep(2 * go + 1)
        print('Put %d files on the release "%s".' % (len(NAMES), TAG))
        # 3. the tag on the commit they were built from, and the note about them
        if sha:
            try:
                if api('git/refs/tags/' + TAG, 'PATCH', sha=sha, force=True) is None: raise Refused('no such tag')
            except Refused as e: print('The tag "%s" was not moved to %s (%s); the files are replaced all the same.' % (TAG, sha[:7], e))
        f = {'name': TITLE, 'make_latest': 'false'}
        if os.path.isfile(note): f['body'] = '@' + note
        api('releases/%s' % rid, 'PATCH', **f)
    except Refused as e:
        warn('The places\' files were not put on the release: %s' % e); not_latest(); return 1
    not_latest(); return 0
if __name__ == '__main__': sys.exit(main())
