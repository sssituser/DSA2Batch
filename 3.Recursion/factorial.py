def fact(num):
    if num==0 or num==1:
        return 1
    else:
        return num*fact(num-1)

num = 5
print(f'{num}! is {fact(num)}')

num = 4
print(f'{num}! is {fact(num)}')

num = 6
print(f'{num}! is {fact(num)}')

