def doubleIt(x):
    return 2*x
lst=[1,2,3,4,5,6]
print(list(map(doubleIt,lst)))

print("------------------------------------------------------")


lst=[1,2,3,4,5,6]
print(list(map(lambda x :x*2,lst)))

print("------------------------------------------------------")

print(list(map(lambda x :x*2,[1,2,3,4,5,6])))
