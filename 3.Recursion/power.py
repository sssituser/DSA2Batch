def pow(basenum,pownum):
    if pownum == 0:
        return 1
    elif pownum == 1:
        return basenum
    else:
        return basenum*pow(basenum,pownum-1)

num = 5
p = 2
print(f'{num} to the power of : {p} is {pow(num,p)}')