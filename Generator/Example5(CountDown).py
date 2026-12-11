def countdown(num):
    print('Start Countdown')
    while num>0 :
        yield num
        num-=1
gen = countdown(10)
for x in gen:
    print(x)