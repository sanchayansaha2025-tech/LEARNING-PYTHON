def my_gen():
    yield 'A'
    yield 'B'
    yield 'C'

gen=my_gen()
print(type(gen))

print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
