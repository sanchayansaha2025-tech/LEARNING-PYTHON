from functools import*
lst=[10,20,30,40,50]
print(reduce(lambda x,y:x+y,lst))