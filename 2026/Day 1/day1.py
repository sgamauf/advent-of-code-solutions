"""Find the most common IDs and multiply their value."""

from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
file = input_path.read_text()

lines = file.splitlines()

# count IDs
ids = {}
for _id in lines:
    if _id not in ids:
        ids[_id] = 1
    else:
        ids[_id] += 1

# sort IDs by count
desc = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=True)}
asc = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1])}

# get the product of the 3 id with highest/lowest counts
res = 1
for key in list(desc)[:3]:
    res *= int(key)

print(f"Product of the 3 most common IDs: {res}")

res = 1
for key in list(asc)[:3]:
    res *= int(key)

print(f"Product of the 3 least common IDs: {res}")
