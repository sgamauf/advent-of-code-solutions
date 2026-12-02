"""Find the next matching letter and count the distance"""

from collections import Counter
from pathlib import Path

input_path = Path(__file__).with_name("input.txt")
file = input_path.read_text(encoding="utf-8").strip()


PATTERN = "roygbv"

i = 0 # current position
j = 0 # target position
highest_distance = 0
total_distance = 0
new_pattern = ""

# reorder pattern to the maximize distance
remaining = Counter(file)
for char in file:
    j = 0
    highest_distance = 0
    # get one of remaining characters with the highest distance to current position
    while j < len(PATTERN):
        if remaining[PATTERN[j]] > 0:
            distance = (j - i) % len(PATTERN)
            if distance == 0:
                distance = len(PATTERN)
            highest_distance = max(distance, highest_distance)
        j += 1
    i = (i + highest_distance) % len(PATTERN)
    new_char = PATTERN[i]
    remaining[new_char] -= 1
    new_pattern += new_char
    total_distance += highest_distance

print(f"Optimal Distance: {total_distance}")
print(f"Optimal Pattern: {new_pattern}")

# calculate the distance for the general pattern
i = 0
total_distance = 0
distance = 0
for char in file:
    if char == PATTERN[i]:
        distance += 1
        i = (i + 1) % len(PATTERN)
    while char != PATTERN[i]:
        if char != PATTERN[i]:
            distance += 1
        i = (i + 1) % len(PATTERN)
    total_distance += distance
    distance = 0

print(f"Total distance: {total_distance}")
