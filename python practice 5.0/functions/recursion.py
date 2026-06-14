# Memoize decorator
def memoize(func):
    cache = {}
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

@memoize
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

print([fib(i) for i in range(15)])

# Tower of Hanoi
def hanoi(n, source, target, aux):
    if n == 1:
        print(f"Move disk 1: {source} -> {target}")
        return
    hanoi(n-1, source, aux, target)
    print(f"Move disk {n}: {source} -> {target}")
    hanoi(n-1, aux, target, source)

hanoi(3, 'A', 'C', 'B')

# Binary search recursive
def binary_search(arr, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid+1, high)
    else:
        return binary_search(arr, target, low, mid-1)

arr = [1, 3, 5, 7, 9, 11, 13]
print(f"Index of 7: {binary_search(arr, 7, 0, len(arr)-1)}")  # 3
