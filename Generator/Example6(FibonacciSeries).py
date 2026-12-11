def fib():
    a,b=0,1
    while True:
        yield a
        a,b=b,a+b
for a in fib():
    if a<100:
        print(a)
    else:
        break