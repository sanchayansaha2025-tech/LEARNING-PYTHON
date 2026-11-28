class Test:
    def __init__(self,name):
        self.name = name

t= Test('AAA')
print(t.name)

t.__init__('BBB')
print(t.name)