"""Validate the quantum report's topic citations and provisional assembly map."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent.parent
mapping = json.loads((root / '06_references/citation_map.json').read_text())
rows = mapping['mappings']
errors = []
expected = []
for path in mapping['assembly_order']:
    source = root / path
    if not source.is_file():
        errors.append(f'missing source: {path}')
        continue
    text = source.read_text()
    if re.search(r'\[@[^]]+\]', text):
        errors.append(f'author-year token: {path}')
    for token in re.findall(r'\[\[([^]]+)\]\]\(ref\.md#[^)]+\)', text):
        if not token.isdigit():
            errors.append(f'unsupported citation locator or number: {path}: {token}')
    if re.search(r'(?<!\[)\[\d+\](?!\])', text):
        errors.append(f'unlinked numeric citation: {path}')
    seen = []
    for number, key in re.findall(r'\[\[(\d+)\]\]\(ref\.md#([^)]+)\)', text):
        pair = (int(number), key)
        if pair not in seen:
            seen.append(pair)
    if [n for n, _ in seen] != list(range(1, len(seen) + 1)):
        errors.append(f'local first-use order: {path}: {seen}')
    reference = source.with_name('ref.md')
    for number, key in seen:
        if not reference.is_file() or not re.search(r'^#{2,3}\s+'+re.escape(key)+r'\s*\n+\['+str(number)+r'\]', reference.read_text(), re.M):
            errors.append(f'local reference mismatch: {path} {number} {key}')
        expected.append((path, key, number))
actual = [(r['source_path'], r['key'], r['local_number']) for r in rows]
if actual != expected:
    errors.append('citation map does not match current content and order')
first = {}
for row in rows:
    first.setdefault(row['key'], len(first) + 1)
    if row['final_number'] != first[row['key']]:
        errors.append(f'incorrect final number: {row}')
bibliography = (root/'06_references/content.md').read_text()
entry_text = {int(n): body for n, body in re.findall(r'^\[(\d+)\] (.+)$', bibliography, re.M)}
for row in rows:
    reference = (root / row['reference_path']).read_text()
    match = re.search(r'^#{2,3}\s+'+re.escape(row['key'])+r'\s*\n+\['+str(row['local_number'])+r'\]\s+(.+)$', reference, re.M)
    if match and match.group(1) != entry_text.get(row['final_number']):
        errors.append(f'local bibliography metadata differs: {row}')
entries = re.findall(r'^\[(\d+)\] ', bibliography, re.M)
if list(map(int, entries)) != list(range(1, len(first) + 1)) or len(first) != mapping['source_count']:
    errors.append('bibliography entries do not match cited identities')
known = set(mapping['assembly_order']) | {'06_references/content.md'}
for p in root.rglob('content.md'):
    if str(p.relative_to(root)) not in known:
        errors.append(f'new content not included in assembly order: {p}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'OK: {len(rows)} topic mappings, {len(first)} unique sources, {len(known)-1} ordered content files')
