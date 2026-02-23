import json
import re

data = json.loads(input())
q = int(input())
queries = [input() for _ in range(q)]

# Regex to split keys and indices: matches either key or [index]
pattern = re.compile(r'([a-zA-Z_]\w*)|\[(\d+)\]')

for query in queries:
    current = data
    not_found = False
    for key, idx in pattern.findall(query):
        try:
            if key:
                current = current[key]
            elif idx:
                current = current[int(idx)]
        except (KeyError, IndexError, TypeError):
            not_found = True
            break
    if not_found:
        print("NOT_FOUND")
    else:
        print(json.dumps(current, separators=(',', ':')))
