larger = lambda num1,num2,num3:num1 if num1>num2 and num1>num3 else num2  if num2>num3 else num3
num1= int(input('Enter first number:'))
num2= int(input('Enter second number:'))
num3= int(input('Enter third number:'))
print(f'The bigger of {num1},{num2} and {num3} is {larger(num1,num2,num3)}')