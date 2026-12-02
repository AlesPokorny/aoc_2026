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


test_file="test/test_all.py"
if [[ ! -f $test_file ]]; then
    echo "$test_file not found, skipping test cases" >&2
elif ! grep -q '^    \],$' "$test_file"; then
    echo "Couldn't find the end of the test case list in $test_file, skipping" >&2
else
    tmp_test=$(mktemp)
    awk -v d="$day_num" '
        !done && /^    \],$/ {
            print "        (" d ", 1, True, 1),"
            print "        (" d ", 1, False, 1),"
            print "        (" d ", 2, True, 1),"
            print "        (" d ", 2, False, 1),"
            done = 1
        }
        { print }
    ' "$test_file" > "$tmp_test"
    mv "$tmp_test" "$test_file"
    echo "Added test cases for day $day_num to $test_file"
fi


# Empty input files; touch leaves an existing file's contents untouched
for dir in data/real data/test; do
    mkdir -p "$dir"
    touch "$dir/${day_padded}.txt"
    echo "Created $dir/${day_padded}.txt"
done

# Download the real input, but only if the file is still empty (acts as a local cache)
input_file="data/real/${day_padded}.txt"
if [[ -s $input_file ]]; then
    echo "$input_file already has content, not downloading"
elif [[ -z ${AOC_TOKEN:-} ]]; then
    echo "AOC_TOKEN is not set, skipping input download" >&2
elif [[ -z ${AOC_EMAIL:-} ]]; then
    echo "AOC_EMAIL is not set, skipping input download" >&2
else
    tmp_file=$(mktemp)
    if curl --silent --show-error --fail \
        --cookie "session=${AOC_TOKEN}" \
        --user-agent "new_day.sh by ${AOC_EMAIL}" \
        "https://adventofcode.com/2026/day/${day_num}/input" \
        --output "$tmp_file"; then
        mv "$tmp_file" "$input_file"
        echo "Downloaded input to $input_file"
    else
        rm -f "$tmp_file"
        echo "Input download failed (puzzle not released yet, or AOC_TOKEN expired?)" >&2
    fi
fi
