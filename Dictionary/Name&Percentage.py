d={}
n=int(input("Enter the number of students: "))
i=1
while i<=n:
    name = input('Enter Student name:')
    marks =int(input('Enter percentage marks of the student: '))
    d[name]=marks
    i+=1
    print("Name","\t","Percentage of marks")
    for std in d:
        print(std,'\t',d[std])