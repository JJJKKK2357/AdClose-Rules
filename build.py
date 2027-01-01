import re
import sys
import zlib
from pathlib import Path

host = re.compile(r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}')
lines = Path(sys.argv[1]).read_text(encoding='utf-8-sig').splitlines()
names = {s.strip().lower().removesuffix('.') for s in lines}
domains = sorted(d for d in names if len(d) <= 253 and host.fullmatch(d))
target = Path('block_list.rule')
old = target.read_bytes().count(b'\n') if target.exists() else 0
if len(domains) < max(100000, old * .8, len(lines) * .95):
    sys.exit('Unexpected source size or format')
parts = [[], []]
for d in domains:
    parts[zlib.crc32(d.encode()) % 2].append(d)
data = ''.join('Domain,' + d + '\n' for d in domains)
if len(data) > 10 * 1024**2 or max(map(len, parts)) > 200000:
    sys.exit('AdClose limit exceeded')
target.write_bytes(data.encode())
for i, part in enumerate(parts, 1):
    Path(f'domains-{i}.txt').write_bytes(('\n'.join(part)+'\n').encode())
print(len(lines), len(domains), list(map(len, parts)))
