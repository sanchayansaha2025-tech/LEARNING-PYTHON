class Test:
    def __init__(self):
        self.a=10
        self.b=20
    def m1 (self):
        self.c=30

t=Test()
t.m1()
t.d=40
t.e=50

t2=Test()
t2.d=60
print(t.__dict__)
print(t2.__dict__)