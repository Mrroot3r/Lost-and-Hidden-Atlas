#!/bin/bash
# Bring a workspace back in step with main after somebody else's work was merged, keeping this session's own new work:
# its new and changed files in tools/ and src/, the old-map crops it cut for new places, and its LiDAR verdicts.
#   ATLAS=<workspace> bash tools/resync.sh <path-to-repo-clone> [<commit the work started from>]
# publish.sh tells you when this is needed. Afterwards build (tools/all.sh) and publish again.
# The second argument is only for work that exists as a branch and no longer as a workspace: set the workspace up from
# that branch first, then give the commit where the branch left main (git merge-base <branch> origin/main).
set -e
W="${ATLAS:-/home/claude/atlas}"; REPO="$(cd "$1" && pwd)"
[ -d "$REPO/.git" ] || { echo "usage: resync.sh <repo clone> [<start commit>]"; exit 1; }
cd "$REPO"
[ -z "$(git status --porcelain)" ] || { echo "The clone has uncommitted changes. Commit them on their branch (or discard them) first."; exit 1; }
SC="${2:-$(cat "$W/.setup_commit" 2>/dev/null || true)}"
git cat-file -e "$SC^{commit}" 2>/dev/null || { echo "Cannot tell where this workspace started (no $W/.setup_commit, or that commit is not in this clone)."; echo "Give the starting commit as the second argument, or start again with source/tools/setup.sh and copy your new files in by hand."; exit 1; }
git fetch --depth=50 origin main -q
# 1. set this session's own work aside: every file in tools/ and src/ that is new or differs from where the workspace started.
# git is asked once for each list, never once for each file. The loops that stood here asked it for every file in tools/ and
# for each of ten thousand old-map crops, some fifteen thousand questions, and a resync took a quarter of an hour
# (December 21, 2026; test: tools/publish_test.py counts the questions).
rm -rf "$W/mine"; mkdir -p "$W/mine/tools" "$W/mine/src" "$W/mine/topo"
python3 - "$W" "$SC" <<'PY'
import glob,os,shutil,subprocess,sys
W,SC=sys.argv[1:3]
def git(*a,inp=None): return subprocess.run(('git',)+a,input=inp,stdout=subprocess.PIPE,check=True).stdout
def tree(rev):
    """{path: blob id} of the files in source/tools and source/src at that commit"""
    out={}
    for rec in git('ls-tree','-z',rev,'source/tools/','source/src/').split(b'\0'):
        if rec:
            meta,path=rec.split(b'\t',1)
            if meta.split()[1]==b'blob': out[path.decode('utf-8','surrogateescape')]=meta.split()[2].decode()
    return out
files=[(d,f) for d in ('tools','src') for f in sorted(glob.glob(os.path.join(W,d,'*'))) if os.path.isfile(f)]
ids=git('hash-object','--no-filters','--stdin-paths',inp=''.join(f+'\n' for d,f in files).encode()).decode().split() if files else []
if len(ids)!=len(files): sys.exit('resync.sh: git named %d of the workspace\'s %d files; nothing was set aside'%(len(ids),len(files)))
then,now=tree(SC),tree('origin/main')
for (d,f),h in zip(files,ids):
    rel='source/%s/%s'%(d,os.path.basename(f))
    if then.get(rel)==h: continue      # as it was when the workspace was set up: not this session's work
    # A file that is main's own, byte for byte, is not this session's work either: it is another session's file that reached
    # this workspace ahead of the setup mark (an older publish.sh took data files in and then stopped). Step 2 brings it anyway.
    # Kept aside as "yours" it was named below as changed by both, and old copies were put back by hand (December 1, 2026).
    if now.get(rel)==h: continue
    shutil.copy(f,os.path.join(W,'mine',d))
PY
# The small files tools keep beside themselves (tools/.legos_key and the like: which file this workspace writes its answers to)
# begin with a dot, so the list above does not hold them and setup.sh would delete them. Until November 28, 2026 a correction made
# after a resync went into a second file for that reason.
mkdir -p "$W/mine/dot"; for f in "$W"/tools/.[!.]*; do [ -f "$f" ] && cp "$f" "$W/mine/dot/"; done
touch "$W/mine/.taken"      # anything in the workspace newer than this was written while this script worked (a helper finishing a list)
python3 - "$W" "$SC" <<'PY'
import os,shutil,subprocess,sys
W,SC=sys.argv[1:3]; T=os.path.join(W,'build','topo')      # the old-map crops this session made: the ones the starting commit does not have
had={p.decode('utf-8','surrogateescape') for p in subprocess.run(['git','ls-tree','-z','--name-only',SC,'topo/'],stdout=subprocess.PIPE,check=True).stdout.split(b'\0') if p}
for f in (sorted(os.listdir(T)) if os.path.isdir(T) else []):
    if f.endswith('.webp') and 'topo/'+f not in had: shutil.copy(os.path.join(T,f),os.path.join(W,'mine','topo'))
PY
cp "$W/build/topo/meta.json" "$W/mine/topo-meta.json" 2>/dev/null || true
# What this session's builds asked the land-status service and the routing server about its own new pins. setup.sh refills build/
# from main, which has not heard of those pins: until December 22, 2026 the answers went with it, and the next build asked for every
# one of them again (a research pass found padus.py asking for all its new pins after each resync).
cp "$W/build/padus.json" "$W/mine/padus.json" 2>/dev/null || true
cp "$W/build/drive.json" "$W/mine/drive.json" 2>/dev/null || true
# 2. a clean workspace from today's main (the LiDAR ledger is folded together, not replaced)
git checkout -q --detach origin/main
bash source/tools/setup.sh "$W" | grep -v "^NOTE\|^  \|Workspace ready" || true
# 2b. the answers this session's builds had for pins main does not know: put back beside main's (main's own answer for a pin wins)
ASKED="$(python3 - "$W" <<'PY'
import json,sys
W=sys.argv[1]
def load(p):
    try: return json.load(open(p))
    except Exception: return None
n=d=0
m=load(W+'/mine/padus.json'); b=load(W+'/build/padus.json')
if isinstance(m,dict) and isinstance(b,dict):
    for k,v in m.items():
        if k not in b: b[k]=v; n+=1
    if n: json.dump(b,open(W+'/build/padus.json','w'))
m=load(W+'/mine/drive.json'); b=load(W+'/build/drive.json')
if isinstance(m,dict) and isinstance(b,dict) and isinstance(m.get('t'),dict) and isinstance(b.get('t'),dict) and m.get('hubs')==b.get('hubs'):      # made with the same list of start cities
    for k,v in m['t'].items():
        if k not in b['t']: b['t'][k]=v; d+=1
    if d: json.dump(b,open(W+'/build/drive.json','w'),separators=(',',':'))
print('%d %d'%(n,d))
PY
)"
# 3. put this session's work back. A file that main changed too is not overwritten: it is left in mine/ and named.
BOTH=""; LATER=""
for d in tools src; do
  for f in "$W/mine/$d"/*; do
    [ -f "$f" ] || continue; rel="source/$d/$(basename "$f")"
    b="$(basename "$f")"; t="$W/$d/$b"
    # Somebody wrote this file after setup.sh refilled the folder (helpers work side by side in one workspace): theirs is the newer
    # state, and the copy taken at the start must not go back over it. A file setup.sh put there is the repository's, byte for byte.
    if [ -e "$t" ] && ! { git cat-file -e "origin/main:$rel" 2>/dev/null && git show "origin/main:$rel" | cmp -s - "$t"; }; then LATER="$LATER $d/$b"; continue; fi
    if git cat-file -e "$SC:$rel" 2>/dev/null && ! git diff --quiet "$SC" origin/main -- "$rel"; then BOTH="$BOTH $d/$b"; else cp "$f" "$W/$d/"; fi
  done
done
# A file written between the copy taken at the start and setup.sh emptying the folder: setup.sh moved it to stray/ if the repository
# does not have it. Where it is newer than the copy and differs from it, it is the later state of a list somebody was still writing.
for f in "$W"/stray/*; do
  [ -f "$f" ] && [ "$f" -nt "$W/mine/.taken" ] || continue; b="$(basename "$f")"
  case " $LATER " in *" tools/$b "*) continue;; esac
  if [ ! -e "$W/mine/tools/$b" ] || ! cmp -s "$f" "$W/mine/tools/$b"; then cp "$f" "$W/tools/$b"; LATER="$LATER tools/$b"; fi
done
for f in "$W"/mine/dot/.[!.]*; do [ -f "$f" ] && [ ! -e "$W/tools/$(basename "$f")" ] && cp "$f" "$W/tools/"; done
N=0; for f in "$W"/mine/topo/*.webp; do [ -e "$f" ] || continue; cp "$f" "$W/build/topo/"; N=$((N+1)); done
python3 - "$W" <<'PY'
import json,sys,os
W=sys.argv[1]; a=os.path.join(W,'mine','topo-meta.json'); b=os.path.join(W,'build','topo','meta.json')
if os.path.exists(a) and os.path.exists(b):
    mine=json.load(open(a)); now=json.load(open(b)); add={k:v for k,v in mine.items() if k not in now and os.path.exists(os.path.join(W,'build','topo',k+'.webp'))}
    now.update(add); json.dump(now,open(b,'w'))
PY
echo "Caught up with main. Kept from this session: $(ls "$W/mine/tools" "$W/mine/src" 2>/dev/null | grep -v ':' | grep -c . ) file(s) in tools/ and src/, $N old-map crop(s), and the LiDAR ledger."
[ "${ASKED:-0 0}" != "0 0" ] && echo "Also kept: what this session's builds had asked about its own pins: land status for ${ASKED% *} pin(s), drive times for ${ASKED#* }."
if [ -n "$LATER" ]; then echo "Written while this ran, and kept as they now are (not the copy taken at the start):"; for f in $LATER; do echo "  $f"; done; fi
if [ -n "$BOTH" ]; then
  echo "NEEDS A DECISION: main changed these files and so did this session. The workspace now has main's version; yours is in $W/mine/:"; for f in $BOTH; do echo "  $f"; done
  echo "Put your change into the workspace copy by hand, then build."
  echo "If you did not change one of these yourself, do nothing with it: main's version is the right one. Never put an older copy back over it."
fi
echo "Anything you added to GUIDE.md, LEADS.md or CLAUDE.md on an unmerged branch must be added again after publish.sh makes the new branch."
echo "Next:  ATLAS=$W bash $W/tools/all.sh   then publish.sh to a NEW branch name."
