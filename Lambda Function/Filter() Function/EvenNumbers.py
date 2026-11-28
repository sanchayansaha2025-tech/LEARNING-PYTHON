def isEven(x):
    if x%2==0:
        return True
    else:
        return False
lst=[0,5,10,15,20,25,30]
l=list(filter(isEven,lst))
print(l)

print("------------------------------------")

lst=[0,5,10,15,20,25,30]
even= list(filter(lambda n:n%2==0,lst))
odd= list(filter(lambda n:n%2!=0,lst))
print(even)
print(odd)

print("------------------------------------")

print(list(filter(lambda n:n%2==0,[0,5,10,15,20,25,30])))