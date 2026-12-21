#!/usr/bin/env bash
# Upload _site/ to the FTP account in small batches, so one dropped connection
# only costs one batch. Each batch is its own lftp session with its own
# timeout and retries. Only files whose size differs are sent.
# Env: H (host) U (user) P (password) D (remote dir). Optional: BATCH (files per batch).
set -u
SRC="${1:-_site}"; BATCH="${BATCH:-300}"; D="${D:-.}"
failed=0; done_batches=0

run_lftp() {  # $1 = lftp commands; retries 3 times, 12 minutes max per try
  local cmds="$1" n
  for n in 1 2 3; do
    if timeout 720 lftp -u "$U","$P" -e "set ftp:ssl-force true; set ssl:check-hostname no; set net:max-retries 5; set net:reconnect-interval-base 5; set net:persist-retries 3; set net:timeout 20; set net:idle 20; set cmd:fail-exit true; $cmds; bye" "$H" >/tmp/lftp.out 2>&1; then
      return 0
    fi
    echo "  try $n failed: $(tail -n 2 /tmp/lftp.out | tr '\n' ' ')"; sleep 10
  done
  return 1
}

# Upload the entries (files, and folders with everything in them) of $1 to remote $2
# in batches of $BATCH. With flat=1 only plain files are sent (no sub-folders).
batch_dir() {
  local dir="$1" remote="$2" flat="${3:-0}" list chunk i=0 total rec=""
  [ "$flat" = 1 ] && rec="--no-recursion"
  list=$(cd "$dir" && find . -mindepth 1 -maxdepth 1 ${rec:+-type f} -printf '%f\n' | sort)
  total=$(printf '%s\n' "$list" | grep -c . || true)
  echo "== $remote: $total files in batches of $BATCH"
  while :; do
    chunk=$(printf '%s\n' "$list" | sed -n "$((i*BATCH+1)),$(((i+1)*BATCH))p")
    [ -z "$chunk" ] && break
    # regex of exact file names (dots escaped)
    local re; re=$(printf '%s\n' "$chunk" | sed 's/[.[\*^$()+?{|]/\\&/g' | paste -sd'|')
    if run_lftp "mirror -R --ignore-time $rec -i '^($re)(/|\$)' \"$dir\" \"$remote\""; then
      done_batches=$((done_batches+1))
    else
      echo "::warning::batch $i of $remote failed"; failed=$((failed+1))
    fi
    i=$((i+1)); [ $((i % 10)) -eq 0 ] && echo "  $remote: $((i*BATCH)) of $total checked"
  done
}

batch_dir "$SRC/img" "$D/img" 1
[ -d "$SRC/img/th" ] && batch_dir "$SRC/img/th" "$D/img/th" 1
for sub in art artists sculpt cut; do
  [ -d "$SRC/$sub" ] && batch_dir "$SRC/$sub" "$D/$sub"
done
# Everything else at the top level, and any other sub-folders (small).
echo "== rest of the site"
if run_lftp "mirror -R --exclude-glob .nojekyll --exclude-glob img/ --exclude-glob art/ --exclude-glob artists/ --exclude-glob sculpt/ --exclude-glob cut/ \"$SRC\" \"$D\""; then
  done_batches=$((done_batches+1))
else failed=$((failed+1)); fi
echo "batches ok: $done_batches, failed: $failed"
[ "$failed" -eq 0 ]
