from collections import defaultdict
from itertools import groupby

# Group words by first letter
def group_by_first(words):
    groups = defaultdict(list)
    for word in words:
        groups[word[0].lower()].append(word)
    return dict(groups)

words = ["apple", "ant", "banana", "cherry", "avocado", "blueberry"]
print(group_by_first(words))

# Find all pairs summing to target
def find_pairs(lst, target):
    seen, pairs = set(), []
    for n in lst:
        if target - n in seen:
            pairs.append((target - n, n))
        seen.add(n)
    return pairs

print(find_pairs([2, 4, 3, 7, 1, 5], 6))

# Merge two dicts with combined values
d1 = {"a": 1, "b": 2, "c": 3}
d2 = {"b": 4, "c": 5, "d": 6}
merged = {k: d1.get(k, 0) + d2.get(k, 0) for k in set(d1) | set(d2)}
print(merged)

# Sort and group list of dicts
students = [
    {"name": "Alice", "grade": "A", "age": 20},
    {"name": "Bob",   "grade": "B", "age": 22},
    {"name": "Carol", "grade": "A", "age": 21},
]
sorted_s = sorted(students, key=lambda x: (x["grade"], x["age"]))
for grade, group in groupby(sorted_s, key=lambda x: x["grade"]):
    print(f"Grade {grade}: {[s['name'] for s in group]}")
