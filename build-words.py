import json
from pathlib import Path
src=Path('words.js')
words=json.loads(src.read_text().split('=',1)[1].strip()[:-1])
images=dict(words['en'])
header,*rows=[line.split() for line in Path('lexicon.tsv').read_text().splitlines()]
assert all(len(row)==len(header) for row in rows)
for i,l in enumerate(header[1:],1):
 items=[[r[i].upper() if l!='el' else r[i], images[r[0]]] for r in rows if r[i]!='-' and len(r[i])<=6]
 assert len(dict(items))==len(items)
 words[l]=items
print(sum(len(words[l]) for l in header[1:]))
src.write_text('const vocabulary='+json.dumps(words,ensure_ascii=False,indent=1)+';\n')
