def first_n(num):
    n=1
    while n<=num:
        yield n
        n+=1
gen=first_n(5)
print(gen)
for x in gen :
    print(x)
