class Test:
    def __init__(self,name):
        self.name = name

class Demo:
    def __init__(self,name):
            self.name = name

t= Test('TTT')
d= Demo ('DDD')

print(t.name)
t.__init__('Sachin')
print(t.name)

print(d.name)
d.__init__('Virat')
print(d.name)