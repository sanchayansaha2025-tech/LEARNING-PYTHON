def my_gen():
    n = 1
    print('This is printed first')
    yield n

    n=n+1
    print('This is printed second')
    yield n

    n=n+1
    print('This is printed Third')
    yield n

a=my_gen()
print(next(a))
print(next(a))
print(next(a))