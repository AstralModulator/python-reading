from timeit import Timer 
from collections.abc import Iterator, Callable
from functools import cache
import numpy as np
from numpy import ndarray


"""
    Contains different functions that print the fibonaci sequence upto nth index(starting from 0).
"""

def fibo_yield(n: int) -> Iterator[int]:
    """
        Returns an generator object that prints the fibonaci sequence upto the n-th index.

        >>> list(fibo_yield(0))
        [0]
        >>> tuple(fibo_yield(4))
        (0, 1, 1, 2, 3)
        >>> list(fibo_yield(-1))
        Traceback (most recent call last):
            ...
        ValueError: n is negative
    """

    if n<0:
        raise ValueError('n is negative')

    a, b = 0, 1
    yield a 
    for _ in range(n):
        yield b
        a, b = b, a+b

def fibo(n: int) -> list[int]:
    """
        Returns an generator object that prints the fibonaci sequence upto the n-th index.

        >>> fibo(0)
        [0]
        >>> fibo(4)
        [0, 1, 1, 2, 3]
        >>> fibo(-1)
        Traceback (most recent call last):
            ...
        ValueError: n is negative
        >>> fibo(1)
        [0, 1]
    """
    if n<0:
        raise ValueError('n is negative')
    if n == 0:
        return [0]
    f = [0, 1]
    for _ in range(n - 1):
        f.append(f[-1] + f[-2])
    return f

def fibo_recurrsive(n: int) -> Iterator[int]:

    """
        Returns an generator object that prints the fibonaci sequence upto the n-th index.

        >>> list(fibo_recurrsive(0))
        [0]
        >>> tuple(fibo_recurrsive(4))
        (0, 1, 1, 2, 3)
        >>> list(fibo_recurrsive(-1))
        Traceback (most recent call last):
            ...
        ValueError: n is negative
    """
    def return_nth_fibo(i: int) -> int:
        """
            Returns the nth term of a fibonaci sequence.

            >>> return_nth_fibo(0)
            0
            >>> return_nth_fibo(4)
            3
            >>> return_nth_fibo(-1)
            Traceback (most recent call):
                ...
            ValueError: n is negative 
        """
        if i < 0: 
            raise ValueError('n is negative')
        if i < 2:
            return i
        return return_nth_fibo(i-1) + return_nth_fibo(i-2)



    if n<0:
        raise ValueError('n is negative')
    for i in range(n+1):
        yield return_nth_fibo(i)

def fibo_recurrsive_cache(n: int) -> Iterator[int]:
    """
        Returns an generator object that prints the fibonaci sequence upto the n-th index.

        >>> list(fibo_recurrsive_cache(0))
        [0]
        >>> tuple(fibo_recurrsive_cache(4))
        (0, 1, 1, 2, 3)
        >>> list(fibo_recurrsive_cache(-1))
        Traceback (most recent call last):
            ...
        ValueError: n is negative
    """

    @cache
    def return_nth_fibo(i: int) -> int:
        """
            Returns the nth term of a fibonaci sequence.

            >>> return_nth_fibo(0)
            0
            >>> return_nth_fibo(4)
            3
            >>> return_nth_fibo(-1)
            Traceback (most recent call):
                ...
            ValueError: n is negative 
        """
        if i < 0: 
            raise ValueError('n is negative')
        if i < 2:
            return i
        return return_nth_fibo(i-1) + return_nth_fibo(i-2)



    if n<0:
        raise ValueError('n is negative')
    for i in range(n+1):
        yield return_nth_fibo(i)

def fibo_matrix_mul(n: int) -> list[int]:
    """
        Returns a list of fibo sequence upto the n-th index starting from zero.

        >>> fibo_matrix_mul(0)
        [0]
        >>> fibo_matrix_mul(5)
        [0, 1, 1, 2, 3, 5]
        >>> fibo_matrix_mul(-1)
        Traceback (most recent call last):
            ...
        ValueError: n is negative
    """
    def matrix_mul(m: ndarray, power: int) -> int:
        """
            Returns the nth term of a fibonaci sequence via matrix multiplication.

        """
        result = np.array([[1,0], [0,1]], dtype = int)
        base = m.copy()
        if power < 0:
            raise ValueError('Power is zero')
        while power:
            if power % 2 == 1:
                result = np.dot(result, base)
            base = np.dot(base, base)
            power //= 2
        return int(result[0, 1])
    
    if n < 0:
        raise ValueError('n is negative')
    seq = [0]
    m = np.array([[1,1], [1,0]], dtype = int)
    for i in range(1, n + 1):
        seq.append(matrix_mul(m, i))
    return seq
        

     
            

    


sizes = [10, 100, 10_000]
funcs = [fibo, fibo_yield, fibo_recurrsive_cache, fibo_matrix_mul]

def time_per_call(func: Callable[[int], Iterator[int]], size: int, repeat: int = 5):
    """
        Times the function per call in micro seconds
    """
    timer = Timer(lambda: list(func(size)))
    number, _ = timer.autorange()
    best = min(timer.repeat(number = number, repeat = repeat))
    return best/number * 1_000_000

def benchmark():
    for size in sizes:
        print(f"n = {size:,}")
        for func in funcs:
            print(f"{func.__name__:<25} took {time_per_call(func, size):>12.2f} micro sec per call")


if __name__ == '__main__':
    import doctest
    doctest.testmod()
    benchmark()




