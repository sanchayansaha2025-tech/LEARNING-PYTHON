class Student:
    '''THis is a class for demo'''
    def __init__(self,name,roll,marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def talk(self):
        print(f"Hello My name is{self.name}")
        print(f"Hello My roll is{self.roll}")
        print(f"Hello My marks is {self.marks}")

s1=Student('AAA',111,90)
s2=Student('BBB',22,95)

print(f"Student 1: {s1.name} {s1.roll} {s1.marks}")
print(f"Student 2:{s2.name} {s2.roll} {s2.marks}")

s1.talk()
s2.talk()