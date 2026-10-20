import functools

def change_cases(n: int):
    def change_case(func):
        @functools.wraps(func)
        def my_inner(*args, **kwargs):
            if n == 1:
                return func(*args, **kwargs).upper()
            else:
                return func(*args, **kwargs).lower()
        return my_inner
    return change_case

@change_cases(1)
def love_letters(name: str) -> str:
    """Returns a love letter"""
    return f"Hello {name} I've always loved you and I always will."

if __name__ == "__main__":
    print(love_letters("Darlie"))