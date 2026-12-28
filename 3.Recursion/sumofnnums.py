def sum(num):
    if num==0:
        return 0
    elif num==1:
        return 1
    else:
        return num+sum(num-1)
num = 5
print(f'sum of {num} numbers is : {sum(num)}')

num = 6
print(f'sum of {num} numbers is : {sum(num)}')