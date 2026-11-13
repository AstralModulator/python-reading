def fib(n: int) -> int:
    """Prints Fibonaci Sequence upto n"""
    a, b = 0, 1
    while a < n:
        c = a
        a = b 
        b = b + c 
        print(b)

if __name__ == '__main__':
    import sys 
    print(fib(int(sys.argv[1])))




