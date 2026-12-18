#!/bin/bash
# table S
for spec in "A300506 0,1,3,4" "A300888 0,1,3,4,5" "A300944 0,1,3,4,6" "A301498 0,1,3,4,5,6"; do
  set -- $spec
  for k in 2 3 4; do
    echo "== $1 k=$k" ; python3 prove.py $k $2 hva
  done
done
