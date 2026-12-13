d1={111:'AAA',222:'BBB',333:'CCC',444:'DDD',555:'EEE'}
print(d1.get(111))
print(d1.get(666))

print("---------------------------------")
print(d1[111])
#print(d1[666])

print("----------------------")

print(d1.get(444,"Guest 1"))
print(d1.get(666,"Guest2"))