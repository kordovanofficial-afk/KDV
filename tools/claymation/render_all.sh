#!/bin/bash
# resumable full render: shot:frames, 4 parallel workers split per shot by frame ranges
cd "$(dirname "$0")"
OUT=${OUT:-/tmp/samples/film}
RES="${RES:-854 480}"; SAMP=${SAMP:-20}
render() { # shotfile shotdir a b
  for ((f=$3; f<=$4; f++)); do
    p=$(printf "%s/%s/%04d.png" "$OUT" "$2" $f)
    [ -s "$p" ] && continue
    python3 $1 -- --range $f $f --res $RES --samples $SAMP --out "$OUT/$2" >/dev/null 2>&1
  done
}
export -f render; export OUT RES SAMP
jobs=""
for spec in 01_street:60 02_friends:72 03_kodo:72 04_cottage:84 05_store:96 06_rain:96 07_jacket:84 08_map:84 09_hero:72; do
  n=${spec%%:*}; fr=${spec##*:}; file=$(ls shot$n*.py)
  mkdir -p "$OUT/$n"
  h=$((fr/2))
  echo "$file $n 1 $h"; echo "$file $n $((h+1)) $fr"
done | xargs -P 4 -L 1 bash -c 'render "$0" "$1" "$2" "$3"'
echo ALLDONE > "$OUT/DONE"
