# Second largest without sorting
def second_largest(lst):
    first = second = float('-inf')
    for n in lst:
        if n > first:
            second, first = first, n
        elif n > second and n != first:
            second = n
    return second

print(second_largest([3, 1, 4, 1, 5, 9, 2, 6]))  # 6

# Remove duplicates preserving order
def remove_dupes(lst):
    seen = set()
    return [x for x in lst if not (x in seen or seen.add(x))]

print(remove_dupes([1, 2, 3, 2, 1, 4]))  # [1, 2, 3, 4]

# Flatten nested list
def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

print(flatten([1, [2, [3, [4]], 5]]))  # [1, 2, 3, 4, 5]

# Rotate list right
def rotate_right(lst, k):
    k = k % len(lst)
    return lst[-k:] + lst[:-k]

print(rotate_right([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]
