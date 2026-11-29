"""
Factorial of a positive integer -- https://en.wikipedia.org/wiki/Factorial
"""

def factorial(number: int) -> int:
    """
        Calulates the factorial of a given number.

        >>> factorial(0)
        1

        >>> factorial(1)
        1
        
        >>> factorial(5)
        120

        >>> factorial(0.1)
        Traceback (most recent call last):
            ...
        ValueError: factorial() only accepts integral values

        >>> factorial(-1)
        Traceback (most recent call last):
            ...
        ValueError: factorial() not defined for negative values

    """
    
    if not isinstance(number, int):
        raise ValueError("factorial() only accepts integral values")
    if number < 0:
        raise ValueError("factorial() not defined for negative values")

    if number <= 0:
        return 1
    fact = 1
    for i in range(2, number + 1):
        fact = fact * i
    return fact

def factorial_recurrsive(number: int) -> int:
    """
        Calulates the factorial_recurrsive of a given number.

        >>> factorial_recurrsive(0)
        1

        >>> factorial_recurrsive(1)
        1
        
        >>> factorial_recurrsive(5)
        120

        >>> factorial_recurrsive(0.1)
        Traceback (most recent call last):
            ...
        ValueError: factorial_recurrsive() only accepts integral values

        >>> factorial_recurrsive(-1)
        Traceback (most recent call last):
            ...
        ValueError: factorial_recurrsive() not defined for negative values

    """

    if not isinstance(number, int):
        raise ValueError("factorial_recurrsive() only accepts integral values")
    if number < 0:
        raise ValueError("factorial_recurrsive() not defined for negative values")

    if number <= 0:
        return 1
    return number * factorial_recurrsive(number - 1)

if __name__ == '__main__':
    import doctest
    doctest.testmod()

    print(f"The factorial of 5 is {factorial(5)}")
    



