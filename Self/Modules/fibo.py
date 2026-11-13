def fib(n: int) -> int:
    """Prints Fibonaci Sequence upto the n'th term"""
    a, b = 0, 1
    print(a, b)
    for _ in range(n):
        c = a
        a = b 
        b = c + b 
        print(b)
    print()


