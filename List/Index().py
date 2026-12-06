lst = [10,20,30,40,50,10,10,40]
print(lst.index(10))
#print(lst.index(400))

x=int(input("Enter some number to find index:"))
if x in lst:
    print(f'{x} is present at { lst.index(x)}')
else:
    print(f'{x} is not present in the list')