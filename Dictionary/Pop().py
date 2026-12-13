d1={111:'CSE',222:'ECE',333:'EIE',444:'ME'}
print(d1)
print(d1.pop(333))
print(d1)
#print(d1.pop(555))

print("------------------------------------------")

d2={111:'CSE',222:'ECE',333:'EIE',444:'ME'}
print(d2.pop(111,'MCA'))
print(d2.pop(555,'MCA'))
print(d2.pop('ECE','MCA'))

print("---------------------------------------------")

d3={111:'CSE',222:'ECE',333:'EIE',444:'ME'}
print(d3)
print(d3.popitem())
print(d3)

print("----------------------------------------")

d4={}
#print(d4.popitem())