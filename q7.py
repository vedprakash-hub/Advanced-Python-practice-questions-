#  Print Fibonacci series up to N terms. 
def fibonacci(n):
    fib_series = []
    a, b = 0, 1
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series
n_terms = 10
fib_series = fibonacci(n_terms)
print(f"Fibonacci series up to {n_terms} terms: {fib_series}")
