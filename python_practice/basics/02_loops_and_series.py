# Multiplication Table
n = 7
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

# Sum of digits
num = 1234
total = sum(int(d) for d in str(abs(num)))
print(f"Sum of digits of {num} = {total}")

# Fibonacci series
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()

fibonacci(10)
