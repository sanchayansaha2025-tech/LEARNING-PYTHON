subjects=['CSE','ECE','EE']
print('CSE'in subjects)
print('ME'in subjects)

print("---------------------------------------")

s='Python Programming'
print('Python'in s)
print('Java'in s)
print('p'in s)

print("---------------------------------------")

nums=(10,20,30,40)
print(20 in nums)
print(50 in nums)

print("---------------------------------------")

student={'name':'John','age':22,'dept':'CSE'}
print('name'in student)
print('John'in student)

print("---------------------------------------")

subjects=['CSE','ECE','EE']
print('ME' not in subjects)
print('ECE'not in subjects)

print("---------------------------------------")

s='Machine Learning'
print('AI'not in s)
print('Machine'not in s)

print("---------------------------------------")

nums=(100,200,300)
print(400 not in nums)
print(200 not in nums)

print("---------------------------------------")

student={'roll':'101','name':'Rahul'}
print('age'not in student)
print('roll'not in student)