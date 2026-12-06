lst1=[10,20,30]
lst2=[30,40,50,60]
lst3=lst1+lst2
print(lst3)

print("------------------------------")

print(id(lst1))
lst1.extend(lst2)
print(lst1)
print(id(lst1))