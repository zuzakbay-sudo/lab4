import json

# Read JSON objects
a = json.loads(input())
b = json.loads(input())

diffs = []

def deep_diff(obj1, obj2, path=""):
    # Collect all keys from both objects
    keys = set(obj1.keys()) | set(obj2.keys())
    for key in keys:
        key_path = f"{path}.{key}" if path else key
        val1 = obj1.get(key, "<missing>")
        val2 = obj2.get(key, "<missing>")
        
        # If both values are dictionaries, recurse
        if isinstance(val1, dict) and isinstance(val2, dict):
            deep_diff(val1, val2, key_path)
        # If values differ or missing
        elif val1 != val2:
            val1_json = json.dumps(val1, separators=(',', ':')) if val1 != "<missing>" else "<missing>"
            val2_json = json.dumps(val2, separators=(',', ':')) if val2 != "<missing>" else "<missing>"
            diffs.append(f"{key_path} : {val1_json} -> {val2_json}")

# Run the diff
deep_diff(a, b)

# Print results
if diffs:
    for line in sorted(diffs):
        print(line)
else:
    print("No differences")
