#!/bin/bash
# usage: bash scripts/batch/nga_push.sh "<commit message>" "<attribution lines>"
# Commits the NGA lane's own files (notes src/notes/nga*.py, images, records) plus the generated app/*.json, rebases on origin/main
# (regenerating app/*.json from the NGA sources when they conflict, as docs/painting-batch-process.md describes), and pushes.
cd "$(git rev-parse --show-toplevel)"
regen() {
  python3 scripts/museum/add.py $(ls data/museum | grep '^NGA' | sed 's/\.json$//') >/dev/null
  python3 scripts/museum/nga_fix.py
  python3 src/tools/merge.py $(ls src/notes | grep '^nga.*\.py$' | sed 's/\.py$//') | tail -1
  python3 scripts/tag.py >/dev/null && python3 scripts/galleries.py >/dev/null
}
python3 scripts/tag.py >/dev/null && python3 scripts/galleries.py >/dev/null
python3 src/tools/strip_sources.py --flag | tail -1
python3 -c "
import json;print(len(json.load(open('app/notes.json'))),len(json.load(open('app/library.json'))['paintings']))"
git add src/notes/nga*.py app/notes.json app/library.json app/tags.json app/galleries.json data/museum/NGA*.json library/img/NGA*.jpg library/thumb/NGA*.jpg scripts/museum/nga_*.py scripts/batch/nga_push.sh
git commit -qm "$1

$2"
git checkout -- $(git ls-files -m | grep __pycache__) 2>/dev/null; git fetch -q origin main
if ! git rebase origin/main >/dev/null 2>&1; then
  for f in app/library.json app/notes.json app/tags.json app/galleries.json; do git checkout --ours -- $f 2>/dev/null; done   # during a rebase 'ours' is upstream
  git status --short | grep -E '^(UU|AA)' | grep -v -E 'app/(library|notes|tags|galleries)\.json'   # any other conflict: stop and look
  regen
  git add app/notes.json app/library.json app/tags.json app/galleries.json
  GIT_EDITOR=true git rebase --continue >/dev/null 2>&1 || { echo REBASE-PROBLEM; git status --short | head; exit 1; }
fi
git -c push.negotiate=true push -q origin HEAD:main || { echo PUSH-REJECTED; exit 1; }
git ls-remote origin main | cut -c1-8; git rev-parse HEAD | cut -c1-8
python3 scripts/validate_library.py | tail -2
python3 -c "
import json;print('notes',len(json.load(open('app/notes.json'))),'library',len(json.load(open('app/library.json'))['paintings']))"
