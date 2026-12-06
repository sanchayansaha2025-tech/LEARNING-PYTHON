lst=[10,20,30,40,50,60,70,80]
print(lst[0])
print(lst[1])
print(lst[2])
print(lst[6])
print(lst[3])
print(lst[len(lst)-1])
#print(lst[len(lst)])
print()
print(lst[-1])
print(lst[-2])
print(lst[-5])
print(lst[-8])
print(lst[-len(lst)])
#print(lst[-100])

print("--------------------------------")

lst1=[10,20,30,40,50,60,70,80,90,100]
print(lst1)
print(lst1[::])
print(lst1[5::])
print(lst1[2:9:1])
print(lst1[2:100:1])
print(lst1[:100:1])
print(lst1[8:2:1])
print(lst1[::3])

print("--------------------------------")

lst2=[10,20,30,40,50,60,70,80,90,100]
print(lst2)
print(lst2[::-1])
print(lst2[-1::-1])
print(lst2[:5:-1])
print(lst2[:-7:-1])
print(lst2[-5:-10:-1])
print(lst2[-8:-2:-1])
print(lst2[-1:-100:-1])
print(lst2[-1:-10:-1])
print(lst2[-1:-100:-2])
print(lst2[4:0:-1])
print(lst2[1:-1:-1])

print("--------------------------------")

lst3=[10,20,30,40,50]
print(lst3)
for index in range(len(lst3)):
    print(lst3[index])
print()
for index in range (0,len(lst3)):
                    print (-(index+1),"-->",lst[-(index+1)])

print("--------------------------------")

lst4=["AAA","BBB","CCC","DDD","EEE"]
print(lst4)
for val in lst4:
        print(val)

print("--------------------------------")

print(lst4)
index=0
while index<len(lst4):
    print(index,"-->",lst4[index])
    index+=1
print()
index=-1
while index>= -len(lst4):
    print(index,"-->",lst4[index])
    index-=1