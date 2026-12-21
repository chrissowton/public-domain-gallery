#!/usr/bin/env bash
# Upload only the changed files (list from scripts/deploy_plan.py) to the FTP account.
# The list is cut into chunks, sent one connection at a time (the host hangs on parallel connections), each its own lftp session with a
# time limit and 2 tries. After every chunk is up, deploy-manifest.json and version.json
# are sent last, so the live site only claims to be current once everything is there.
# Usage: ftp_upload.sh SITE_DIR CHANGED.txt
# Env: H (host) U (user) P (password) D (remote dir). Optional: CHUNK (files per session),
#      FTP_TLS=false for a plain test server.
set -u
SITE="${1:-_site}"; LIST="${2:-changed.txt}"; CHUNK="${CHUNK:-100}"; PAR="${PAR:-1}"; D="${D:-.}"
TLS="${FTP_TLS:-true}"
export SITE D CHUNK TLS H U P CHUNK_TIMEOUT

upload_chunk() {  # $1 = file with one relative path per line
  local f="$1" cmds n
  cmds=$(mktemp)
  {
    echo "set ftp:ssl-force $TLS; set ssl:check-hostname no; set net:max-retries 5; set net:reconnect-interval-base 5"
    echo "set net:persist-retries 3; set net:timeout 20; set net:idle 20; set cmd:fail-exit true; debug 3"
    # make each folder once, then put each file
    grep '/' "$f" | sed 's|/[^/]*$||' | sort -u | while read -r d; do echo "mkdir -p -f \"$D/$d\""; done
    while read -r p; do
      dir=$(dirname "$p"); echo "put -O \"$D/$dir\" \"$SITE/$p\""
    done < "$f"
    echo "bye"
  } > "$cmds"
  for n in 1 2; do
    if timeout "${CHUNK_TIMEOUT:-300}" lftp -u "$U","$P" -e "source $cmds" "$H" >"$f.out" 2>&1; then rm -f "$cmds"; return 0; fi
    echo "  $(basename "$f") try $n failed"; sleep 5
  done
  echo "---- chunk $(basename "$f") failed twice; last lines of its log (first file: $(head -n 1 "$f")) ----"; sed -E 's/(PASS ).*/\1***/' "$f.out" | tail -n 12
  # Fall back to one file per connection, so one bad file cannot hold up the rest and we learn which one it is.
  local bad=0 p dir
  while read -r p; do
    dir=$(dirname "$p")
    if timeout 90 lftp -u "$U","$P" -e "set ftp:ssl-force $TLS; set ssl:check-hostname no; set net:max-retries 2; set net:timeout 30; set cmd:fail-exit true; $( [ "$dir" != . ] && echo "mkdir -p -f \"$D/$dir\";" ) put -O \"$D/$dir\" \"$SITE/$p\"; bye" "$H" >/dev/null 2>&1; then :; else
      echo "FAILED_FILE $p ($(stat -c %s "$SITE/$p") bytes)"; bad=$((bad+1))
    fi
  done < "$f"
  echo "  $(basename "$f"): $bad files could not be uploaded one by one"
  [ "$bad" -eq 0 ]
}
export -f upload_chunk

total=$(grep -c . "$LIST" || true)
echo "== uploading $total changed files in chunks of $CHUNK ($PAR at a time)"
work=$(mktemp -d); split -l "$CHUNK" -d -a 4 "$LIST" "$work/c_"
if [ "$total" -gt 0 ]; then
  ls "$work"/c_* | xargs -P "$PAR" -I{} bash -c 'upload_chunk {} && echo "chunk $(basename {}) ok" || { echo "::warning::chunk $(basename {}) failed"; exit 1; }' ; rc=$?
  [ "$rc" -eq 0 ] || { echo "::error::some chunks failed; not publishing the manifest, so the next run redoes them"; exit 1; }
fi
echo "== publishing manifest and version marker"
printf 'deploy-manifest.json\nversion.json\n' > "$work/last"
upload_chunk "$work/last" || { echo "::error::could not upload the manifest"; exit 1; }
echo "done"
