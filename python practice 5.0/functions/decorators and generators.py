import time

# Timer decorator
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

slow_sum(1_000_000)

# Infinite prime generator
def prime_gen():
    def is_prime(n):
        if n < 2: return False
        for i in range(2, int(n**0.5)+1):
            if n % i == 0: return False
        return True
    n = 2
    while True:
        if is_prime(n): yield n
        n += 1

gen = prime_gen()
print("First 10 primes:", [next(gen) for _ in range(10)])

# Function pipeline
from functools import reduce

def pipeline(*funcs):
    def execute(value):
        return reduce(lambda v, f: f(v), funcs, value)
    return execute

process = pipeline(lambda x: x*2, lambda x: x+10, lambda x: x**2)
print("Pipeline result:", process(3))  # 256
