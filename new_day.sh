#!/usr/bin/env bash
# Usage: ./new_day.sh <day number>

set -euo pipefail

template="templates/day.py"

if [[ $# -ne 1 || ! $1 =~ ^[0-9]+$ ]]; then
    echo "Usage: $0 <day number>" >&2
    exit 1
fi

if [[ ! -f $template ]]; then
    echo "Template $template not found" >&2
    exit 1
fi

# 10# forces base 10, so inputs like "08" don't get read as octal
day_num=$((10#$1))
day_padded=$(printf "%02d" "$day_num")
file="src/day_${day_padded}.py"

if [[ -e $file ]]; then
    echo "$file already exists, not overwriting" >&2
    exit 1
fi

sed "s/^DAY = 0$/DAY = ${day_num}/" "$template" > "$file"
echo "Created $file"

# Empty input files; touch leaves an existing file's contents untouched
for dir in data/real data/test; do
    mkdir -p "$dir"
    touch "$dir/${day_padded}.txt"
    echo "Created $dir/${day_padded}.txt"
done