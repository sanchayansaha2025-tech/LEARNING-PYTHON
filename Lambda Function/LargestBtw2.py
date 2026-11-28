bigger = lambda num1,num2:num1 if num1>num2 else num2
num1= int(input('Enter first number:'))
num2= int(input('Enter second number:'))
print(f'The bigger of {num1} and {num2} is {bigger(num1,num2)}')