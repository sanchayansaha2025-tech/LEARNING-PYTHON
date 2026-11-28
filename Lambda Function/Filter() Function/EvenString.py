lst=('how','to','use','filter','function','is','a','easy','concept')
print(list(filter(lambda str:len(str)%2==0,lst)))