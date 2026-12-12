#!/bin/bash
# Sculpture lane push: bash scripts/sculpture/push.sh "<commit message>"
# Takes upstream's app/*.json (other lanes change them), re-adds every sculpture that has notes in src/notes/sculpt*.py,
# regenerates tags/galleries, validates, commits only this lane's files and pushes.
set -e
cd "$(git rev-parse --show-toplevel)"
git checkout -q -- app
git fetch -q --depth=1 origin main && git reset -q --hard origin/main
B=$(ls src/notes/sculpt*.py | xargs -n1 basename | sed 's/\.py$//' | tr '\n' ' ')
IDS=$(python3 -c "
import glob,importlib.util
for f in sorted(glob.glob('src/notes/sculpt*.py')):
    s=importlib.util.spec_from_file_location('n',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);print(' '.join(m.N))")
python3 scripts/sculpture/add.py $IDS
python3 src/tools/merge.py $B
python3 scripts/tag.py >/dev/null && python3 scripts/galleries.py >/dev/null
python3 src/tools/strip_sources.py --flag | tail -1
python3 -c "
import json;print('notes',len(json.load(open('app/notes.json'))),'library',len(json.load(open('app/library.json'))['paintings']))"
python3 scripts/validate_library.py | tail -3
python3 scripts/check_collections.py --new | tail -5
git add scripts/sculpture src/notes/sculpt*.py app/notes.json app/library.json app/tags.json app/galleries.json
for i in $IDS; do git add data/museum/$i.json library/img/$i.jpg library/thumb/$i.jpg; done
git commit -qm "$1

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01ABUn8EsPUxcpqMqfb6gK9d"
git -c push.negotiate=true push -q origin HEAD:main
git ls-remote origin main | cut -c1-8; git rev-parse HEAD | cut -c1-8
