import json
import glob
import re

issues = []
for f in sorted(glob.glob('data/solutions/algo/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    for qid, sol in d['solutions'].items():
        if r'\text{\"' in sol or r'\"' in sol:
            issues.append((f, qid, 'quote in math/text'))

print(f"Total issues found: {len(issues)}")
for it in issues:
    print(it)
