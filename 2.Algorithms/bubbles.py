li =[5,3,8,2,1]

print(f'list before bubble sort : {li}')
n = len(li)
for i in range(n):
    for j in range(0,n-i-1):
        if li[j]>li[j+1]:
            li[j],li[j+1] = li[j+1],li[j]
print(f'list after bubble sort : {li}')
