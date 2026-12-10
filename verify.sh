#!/bin/sh
# Verify this entry: two runs must be byte-identical, and the entry must
# pass the bounty gate — UTF-8, exactly one line, 1-160 characters, not
# only whitespace.
set -e
cd "$(dirname "$0")"

python3 main.py /tmp/printer-verify-run1.txt
python3 main.py /tmp/printer-verify-run2.txt

cmp /tmp/printer-verify-run1.txt /tmp/printer-verify-run2.txt
echo "deterministic: two runs byte-identical"

python3 -c "
text = open('/tmp/printer-verify-run1.txt', encoding='utf-8').read()
print('entry:', repr(text))
print('characters:', len(text))
assert '\n' not in text, 'entry must be a single line'
assert 1 <= len(text) <= 160, 'entry must be 1-160 characters'
assert text.strip(), 'entry must not be only whitespace'
print('gate OK: one line, 1-160 chars, not blank')
"

rm -f /tmp/printer-verify-run1.txt /tmp/printer-verify-run2.txt
