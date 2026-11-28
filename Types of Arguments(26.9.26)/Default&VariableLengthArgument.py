def add(*n,a=10):
    print("a=",a )
    print("n=",n )
add (10,20,30)

print("----------------------------")

def add(a=10,*n):
    print("a=",a )
    print("n=",n )
add (10,20,30)