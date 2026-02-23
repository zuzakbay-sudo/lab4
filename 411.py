import json

source = json.loads(input())
patch = json.loads(input())

def apply_patch(src, pat):
    for key, value in pat.items():
        if value is None:
            # remove the key if it exists
            src.pop(key, None)
        elif key in src and isinstance(src[key], dict) and isinstance(value, dict):
            # recursively patch nested dictionaries
            apply_patch(src[key], value)
        else:
            # add or replace the key
            src[key] = value
    return src

result = apply_patch(source, patch)
print(json.dumps(result, sort_keys=True, separators=(',', ':')))
