print('stmt-1')
#print(10/0)
print('stmt-3')

print("-----------------------------------------")

print('stmt-1')
try:
    print(10/0)
except ZeroDivisionError:
    print(10/2)
print('stmt-3')
