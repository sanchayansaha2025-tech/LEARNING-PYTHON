lst1=[ x for x in  range(1,11)]
print(lst1)

print("--------------------------------------")

lst2=[x for x in range(1,11) if x%2==0]
lst3=[x for x in range(2,12,2)]
print(lst2)
print(lst3)

print("--------------------------------------")

lst4=[x+100 for x in range (1,11) if x%2==0]
print(lst4)

print("----------------Q1---------------")

lst5=[x*x for x in range(1,11)]
print(lst5)

print("----------------Q2---------------")

lst6=[2**x for x in range (1,11)]
print(lst6)

print("----------------Q3---------------")

words=['Paul','Yuvraj','Tilekratne','Hansie','Olie','Nick']
lst7=[w[0] for w in words]
print(lst7)

print("----------------Q4---------------")

words2=['Python','Java','Django','JavaScript']
lst8=[w2.upper() for w2 in words2 if len(w2)%2==0]
print(lst8)

print("----------------Q5---------------")

lst9=[10,20,30,40]
lst10=[30,40,50,60]
lst11=[x for x in lst9 if x not in lst10 ]
print(lst11)

print("----------------Q6---------------")

lst12=[x for x in lst9 if x in lst10]
print(lst12)

print("----------------Q7---------------")

str='the quick brown fox jumps over the lazy dog'
words3=str.split()
lst13=[[w.upper(),len(w)] for w in words3]
print(lst13)

print("----------------Q8---------------")

vowel=['a','e','i','o','u']
word4=input("Enter some words to search for vowel:")
found=[]
for letter in word4:
    if letter in vowel:
        if letter not in found:
            found.append(letter)
found.sort
print(found)
