#!/usr/bin/env bash
# Short connection tests with debug output, to see where an upload hangs. Env: H U P D.
set -u
D="${D:-.}"; mkdir -p /tmp/diag; echo "diag $(date -u)" > /tmp/diag/probe.txt
run() {  # $1 = label, $2 = lftp commands, 75 second limit
  echo; echo "##### $1"
  timeout 75 lftp -u "$U","$P" -e "set ftp:ssl-force true; set ssl:check-hostname no; set net:max-retries 2; set net:timeout 20; set cmd:fail-exit true; debug 3; $2; bye" "$H" 2>&1 | sed -E 's/(PASS ).*/\1***/' | tail -n 40
  echo "exit: ${PIPESTATUS[0]}"
}
run "1 connect and list top level" "cls $D | head -n 15"
run "2 count entries in img" "cls $D/img | wc -l"
run "3 count entries in art" "cls $D/art | wc -l"
run "4 list art (first 5)" "cls $D/art | head -n 5"
run "5 make a new folder in art" "mkdir -p -f $D/art/_diag_test"
run "6 put one small file into it" "put -O $D/art/_diag_test /tmp/diag/probe.txt"
run "7 put one small file into img" "put -O $D/img /tmp/diag/probe.txt"
run "8 remove the test files" "rm -f $D/art/_diag_test/probe.txt; rmdir $D/art/_diag_test; rm -f $D/img/probe.txt"
