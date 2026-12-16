#!/bin/bash
# 92-07: prvi upis svih parova (parovi.txt), VACUUM nakon svakih 10
cd "$(dirname "$0")"
echo "vacuum public.katalog_antworten_text" > vac.sql
n=0
while read -r p; do
  [ -z "$p" ] && continue
  node generiraj.ts "$p" --upis 2>&1 | grep -v -i "warning\|reparsing\|eliminate\|trace-warn"
  n=$((n+1))
  if [ $((n % 10)) -eq 0 ]; then (cd ../.. && npx supabase db query --remote --yes -f _tmp/razlikovna/vac.sql >/dev/null 2>&1); echo "vacuum nakon $n"; fi
done < parovi.txt
(cd ../.. && npx supabase db query --remote --yes -f _tmp/razlikovna/vac.sql >/dev/null 2>&1); echo "gotovo $n"
