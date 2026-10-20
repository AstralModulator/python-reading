def myfunc(n: int):
    return lambda x : x * n

mydoubler = myfunc(2)
mytrippler = myfunc(3)

if __name__ == "__main__":
    print(mydoubler(4))
    print(mytrippler(4))
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(list(map(mydoubler, numbers)))
    print(list(filter(lambda x: x % 2 == 0, numbers)))
    words = ['Dip', 'Kiran', 'Limbu', 'Is', 'An', 'Idiot']
    print(list(sorted(words, key = lambda x: len(x), reverse = True)))