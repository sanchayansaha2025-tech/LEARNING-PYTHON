lst=[10,20,30,40,50,10,40,10,50]
print(lst)
lst.remove(30)
print(lst)

print("--------------------------------")
lst.remove(10)
print(lst)

print("--------------------------------")

x=int(input("Enter the number you want to remove from the list: "))
while True:
    if x in lst:
        lst.remove(x)
    else:
        break
print(lst)

print("--------------------------------")
#lst.remove(200)
#print(lst)
