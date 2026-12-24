#!/usr/bin/env python3
"""Publishing from a workspace that main has moved past: publish.sh and resync.sh, tried on a scratch copy of the repository.

  python3 tools/publish_test.py [<repo clone>]        (default: the clone the workspace was set up from)

What it guards (December 1, 2026): a research session's branch carried old copies of five record files and of the photo
list, files it had never touched, and would have undone another pull request's mending of them. The way there: publish.sh
found a tool changed on main and stopped, but had already written main's newer data files into the workspace; resync.sh
then took those for the session's own changes ("main changed these files and so did this session ... put your change
in by hand"), and the session, which had changed nothing, put old copies back.

Nothing here touches the real clone or the real workspace: both are copied into a temporary folder.
"""
import os, subprocess, sys, tempfile, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
W0 = os.path.dirname(HERE)
ok = fail = 0


def check(what, cond, more=''):
    global ok, fail
    if cond:
        ok += 1
    else:
        fail += 1
        print('FAIL: ' + what + (('\n      ' + str(more)[-700:]) if more else ''))


def sh(cmd, cwd=None, env=None):
    e = dict(os.environ); e.update(env or {})
    p = subprocess.run(cmd, shell=True, cwd=cwd, env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return p.returncode, p.stdout


def git(repo, args):
    c, o = sh('git -c user.email=nobody -c user.name=test ' + args, cwd=repo)
    if c: sys.exit('git %s failed in %s:\n%s' % (args, repo, o))
    return o.strip()


def rd(p):
    with open(p, 'rb') as f: return f.read()


def add(p, text):
    with open(p, 'ab') as f: f.write(text.encode())


def main():
    clone = sys.argv[1] if len(sys.argv) > 1 else None
    if not clone and os.path.exists(os.path.join(W0, '.repo')): clone = open(os.path.join(W0, '.repo')).read().strip()
    if not clone or not os.path.isdir(os.path.join(clone, '.git')): sys.exit('publish_test.py: give the path of a clone of the repository')
    T = tempfile.mkdtemp(prefix='atlas-publish-test-')
    try:
        run(clone, T)
    finally:
        shutil.rmtree(T, ignore_errors=True)
    print('publish_test.py: %d checks passed, %d failed' % (ok, fail))
    sys.exit(1 if fail else 0)


def run(clone, T):
    up, r, ws = os.path.join(T, 'up'), os.path.join(T, 'r'), os.path.join(T, 'ws')
    # "up" stands in for GitHub. Its main starts where the clone is, with the scripts under test put in.
    git(T, 'clone -q "%s" up' % clone)
    git(up, 'checkout -q -B main')
    for f in ('publish.sh', 'resync.sh', 'setup.sh'): shutil.copy(os.path.join(HERE, f), os.path.join(up, 'source', 'tools', f))
    git(up, 'add -A'); git(up, 'commit -q --allow-empty -m "start: the scripts under test"')
    X = git(up, 'rev-parse HEAD')
    git(T, 'clone -q up r')
    c, o = sh('bash source/tools/setup.sh "%s"' % ws, cwd=r)
    check('the scratch workspace is set up', c == 0 and rd(os.path.join(ws, '.setup_commit')).decode().strip() == X, o)
    os.makedirs(os.path.join(ws, 'dist', 'web'), exist_ok=True); add(os.path.join(ws, 'dist', 'web', 'index.html'), 'x')
    recs = sorted(f for f in os.listdir(os.path.join(up, 'source', 'tools')) if f.startswith(('archs_', 'built_', 'bricks_')) and f.endswith('.py'))
    if len(recs) < 2: sys.exit('publish_test.py: the clone has fewer than two record files to try with')
    rec, rec2 = recs[0], recs[-1]
    wrec, wrec2, wph = os.path.join(ws, 'tools', rec), os.path.join(ws, 'tools', rec2), os.path.join(ws, 'src', 'photos.json')
    old_rec, old_ph = rd(wrec), rd(wph)
    E = {'ATLAS': ws}

    # --- main moves on: another session's record file, the photo list and a tool all change
    add(os.path.join(up, 'source', 'tools', rec), '# changed on main\n')
    add(os.path.join(up, 'source', 'src', 'photos.json'), '\n')
    add(os.path.join(up, 'source', 'tools', 'normals.py'), '# changed on main\n')
    git(up, 'add -A'); git(up, 'commit -q -m "main moves on"')
    Y = git(up, 'rev-parse HEAD')
    new_rec, new_ph = rd(os.path.join(up, 'source', 'tools', rec)), rd(os.path.join(up, 'source', 'src', 'photos.json'))
    # the session's own work
    add(os.path.join(ws, 'tools', 'zz_own.py'), '# a file this session made\n')

    c, o = sh('bash "%s/tools/publish.sh" "%s" t1' % (ws, r), env=E)
    check('publish stops when a tool changed on main', c != 0 and 'STOP' in o and 'normals.py' in o, o)
    check('a publish that stops leaves the workspace as it was: the record file is not half caught up', rd(wrec) == old_rec)
    check('a publish that stops leaves the photo list as it was', rd(wph) == old_ph)
    check('a publish that stops does not move the setup mark', rd(os.path.join(ws, '.setup_commit')).decode().strip() == X)

    git(r, 'checkout -q main')
    # An old-map crop this session made, beside the ten thousand the repository already has, and a git that counts how often
    # it is asked. Until December 21, 2026 resync asked git once for every crop and several times for every file in tools/:
    # some fifteen thousand questions, a quarter of an hour.
    tp = os.path.join(ws, 'build', 'topo'); os.makedirs(tp, exist_ok=True)
    add(os.path.join(tp, 'zz_new_crop.webp'), 'a crop this session made')
    crops = len([f for f in os.listdir(tp) if f.endswith('.webp')])
    binp, cnt = os.path.join(T, 'bin'), os.path.join(T, 'gitcount'); os.makedirs(binp)
    with open(os.path.join(binp, 'git'), 'w') as f: f.write('#!/bin/bash\necho x >> "$GITCOUNT"\nPATH="${PATH#*:}"\nexec git "$@"\n')
    os.chmod(os.path.join(binp, 'git'), 0o755)
    # What this session's builds asked the land-status service and the routing server about its own new pins: kept in build/, which
    # setup.sh refills from main. Until December 22, 2026 a resync threw the answers away and the next build asked again for every pin.
    import json as _json
    pj, dj = os.path.join(ws, 'build', 'padus.json'), os.path.join(ws, 'build', 'drive.json')
    P0 = _json.load(open(pj)); P0['12.34567,-98.76543'] = ['Test Forest', 'State', 'OA']; P0['12.34568,-98.76544'] = None; _json.dump(P0, open(pj, 'w'))
    D0 = _json.load(open(dj)); D0['t']['12.34567,-98.76543'] = [{'alb': [61, 50.0]}, 7]; _json.dump(D0, open(dj, 'w'), separators=(',', ':'))
    c, o = sh('bash "%s/tools/resync.sh" "%s"' % (ws, r), env=dict(E, PATH=binp + ':' + os.environ['PATH'], GITCOUNT=cnt))
    asked = len(open(cnt).read().split()) if os.path.exists(cnt) else 0
    check('resync runs', c == 0 and 'Caught up with main' in o, o)
    P1, D1 = _json.load(open(pj)), _json.load(open(dj))
    check('after resync the land status this session asked about its own pins is still on file, an answer of "no mapped land" too', P1.get('12.34567,-98.76543') == ['Test Forest', 'State', 'OA'] and '12.34568,-98.76544' in P1 and P1['12.34568,-98.76544'] is None, [k for k in P1 if k.startswith('12.3456')])
    check('and so are its drive times', D1['t'].get('12.34567,-98.76543') == [{'alb': [61, 50.0]}, 7])
    check('beside everything main has on file', len(P1) >= len(P0) and len(D1['t']) >= len(D0['t']), (len(P1), len(P0)))
    check('and resync says so', 'land status' in o and 'drive times' in o, o[-400:])
    check('resync asks git a few dozen times, not once for every file and crop (%d crops here)' % crops, 0 < asked < 80, 'git was asked %d times' % asked)
    check('a crop the session made is still in the workspace after resync', os.path.exists(os.path.join(tp, 'zz_new_crop.webp')) and '1 old-map crop(s)' in o, o)
    check('and it is the only crop set aside as the session\'s own', os.listdir(os.path.join(ws, 'mine', 'topo')) == ['zz_new_crop.webp'], os.listdir(os.path.join(ws, 'mine', 'topo'))[:5])
    check('resync asks for no decision about files the session never touched', 'NEEDS A DECISION' not in o, o)
    check('resync says it kept the one file the session made', 'Kept from this session: 1 file(s)' in o, o)
    check('after resync the record file is main\'s', rd(wrec) == new_rec)
    check('after resync the photo list is main\'s', rd(wph) == new_ph)
    check('after resync the session\'s own file is still there', os.path.exists(os.path.join(ws, 'tools', 'zz_own.py')))

    # --- a workspace an older publish.sh left half caught up (main's newer photo list and tool in it, the setup mark still at
    # the start), in which the session also really changed a record file that main changed too. Main's own files, byte for
    # byte, are not the session's work; the record file is, and still needs a person.
    with open(os.path.join(ws, '.setup_commit'), 'w') as f: f.write(X + '\n')
    mine = old_rec + b'# changed by this session\n'
    with open(wrec, 'wb') as f: f.write(mine)
    c, o = sh('bash "%s/tools/resync.sh" "%s"' % (ws, r), env=E)
    asked = o[o.index('NEEDS A DECISION'):] if 'NEEDS A DECISION' in o else ''
    check('a file both changed is named for a decision', c == 0 and ('tools/' + rec) in asked, o)
    check('main\'s own files in a half caught up workspace are not', 'photos.json' not in asked and 'normals.py' not in asked, o)
    check('the workspace then has main\'s version and the session\'s is kept aside', rd(wrec) == new_rec and rd(os.path.join(ws, 'mine', 'tools', rec)) == mine)
    check('the photo list is still main\'s', rd(wph) == new_ph)
    check('the advice says to leave a file you did not change', 'did not change' in asked and 'older copy' in asked, o)

    # --- only data files change on main: publish catches up by itself and goes on, carrying the session's file and nothing else
    add(os.path.join(up, 'source', 'tools', rec), '# changed on main again\n')
    add(os.path.join(up, 'source', 'tools', rec2), '# changed on main\n')
    add(os.path.join(up, 'source', 'tools', 'facts_zzzt.py'), "FACTS={\n}\n")      # a kind of record file added on December 5, 2026: another session's facts
    add(os.path.join(up, 'source', 'tools', 'skip_zzzt.py'), "SKIP={\n}\n")        # and one added on December 23, 2026: listings another session set aside
    git(up, 'add -A'); git(up, 'commit -q -m "two record files change"')
    Z = git(up, 'rev-parse HEAD')
    c, o = sh('bash "%s/tools/publish.sh" "%s" t2' % (ws, r), env=E)
    check('publish catches up the data files by itself, another session\'s facts file among them', 'Caught up by itself: 4 data file(s)' in o and 'STOP' not in o, o)
    check('the facts file is in the workspace', os.path.exists(os.path.join(ws, 'tools', 'facts_zzzt.py')))
    check('and so is the file of listings set aside', os.path.exists(os.path.join(ws, 'tools', 'skip_zzzt.py')))
    check('the caught up files are main\'s', rd(wrec) == rd(os.path.join(up, 'source', 'tools', rec)) and rd(wrec2) == rd(os.path.join(up, 'source', 'tools', rec2)))
    check('the setup mark moves to where main is', rd(os.path.join(ws, '.setup_commit')).decode().strip() == Z)
    staged = git(r, 'diff --cached --name-only origin/main').split()
    check('the branch carries the session\'s own file and nothing else', staged == ['source/tools/zz_own.py'], staged)

    # --- a branch name origin already has (the rocks and caves pass, December 23, 2026) ---
    git(r, 'commit -q -m "t2"')
    # 1. A name whose branch holds commits that are not in main: an earlier pull request's branch. Publishing to it used to go
    #    all the way and end in a push refused as non-fast-forward. It stops at once, before the clone is moved off its branch.
    git(up, 'checkout -q -b used main'); add(os.path.join(up, 'used.txt'), 'x'); git(up, 'add -A'); git(up, 'commit -q -m "an earlier pull request"'); git(up, 'checkout -q main')
    c, o = sh('bash "%s/tools/publish.sh" "%s" used' % (ws, r), env=E)
    check('a branch name origin already has, with commits of its own, stops the publish', c != 0 and 'STOP' in o and 'already has a branch named used' in o, o)
    check('and it says to take a new name and never to force', 'new name' in o and 'force' in o.lower(), o)
    check('nothing was moved: the clone is still on the branch it was on', git(r, 'rev-parse --abbrev-ref HEAD') == 't2')
    # 2. A name made ahead of time, at a commit main has since left more than fifty commits behind, published from a shallow
    #    clone. Fifty commits of history do not reach the old tip, so git could not see that it is behind the new one and
    #    refused the push as "non-fast-forward". Publish now fetches the history between the two first.
    git(up, 'branch early main')
    for k in range(60): git(up, 'commit -q --allow-empty -m "main moves on %d"' % k)
    git(T, 'clone -q --depth=1 "file://%s" r2' % up); r2 = os.path.join(T, 'r2')
    c, o = sh('bash "%s/tools/publish.sh" "%s" early' % (ws, r2), env=E)
    check('a name made ahead of time, which main has since left behind, does not stop the publish', c == 0 and 'STOP' not in o, o)
    check('and the publish says the name was there already', 'already has a branch named early' in o, o)
    git(r2, 'commit -q -m "early"')
    c, o2 = sh('git push origin early', cwd=r2)
    check('the push then goes through without force, from a shallow clone', c == 0, o2)
    check('and origin\'s branch is the session\'s commit', git(up, 'rev-parse early') == git(r2, 'rev-parse HEAD'))


if __name__ == '__main__':
    main()
