cd "$(git rev-parse --show-toplevel)"
python3 scripts/tag.py >/dev/null && python3 scripts/galleries.py >/dev/null
python3 src/tools/strip_sources.py --flag | tail -1
python3 -c "
import json;print(len(json.load(open('app/notes.json'))),len(json.load(open('app/library.json'))['paintings']))"
git add src/notes/$1.py app/notes.json app/library.json app/tp/more.json app/tags.json app/galleries.json
git commit -qm "$2

$3"
git stash -q 2>/dev/null; git pull -q --rebase; git stash pop -q 2>/dev/null; git -c push.negotiate=true push -q origin HEAD:main; git ls-remote origin main | cut -c1-8; git rev-parse HEAD | cut -c1-8; git status --short | grep -v pycache
