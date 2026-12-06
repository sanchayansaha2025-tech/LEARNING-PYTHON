lst1=[10,20,30,40,50]
lst2=lst1
print(id(lst1))
print(id(lst2))

print("--------------------------------------")

lst2[2]=999
print(lst1)