matrix=[[10,20,30,],[40,50,60],[70,80,90]]
print(matrix)
print(len(matrix))

print('elements by row wise:')
for r in matrix:
    print(r)
print()

print('Element by matrix stye:')
for r in matrix:
    for c in r:
        print(c ,end='')
    print(" ")
print(" ")

print('Element By Matrix Style:')
for r in range (len (matrix)):
    for  c in range(len(matrix[r])):
        print(matrix[r] [c],end='')
    print(" ")