d1={}
d2=dict()
d3={'A':'Apple','B':'Ball','C':'Cat'}
#print(d3['E'])
print(d3['A'])
key=input("Enter the key to search in dictionary: ")
if key in d3:
    print(d3[key])
else:
    print("Key not found in dictionary")