'''
1.start
2.declare list i j
3.for i in range(len(li)): # i = 0,1,2,3,4,5
    for j in range(i+1,len(li)-1): j = 1,2,3,4,5
    if li[i]>li[j]:
      li[i],li[j]==li[j],li[i]
4.prin the list
'''
list = [10,5,9,7,6,1,2,4,3,8]
print(list)
for i in range(len(list)):
    for j in range(i+1,len(list)):
        if list[i]>list[j]:
            list[i],list[j]=list[j],list[i]
print(list)
        
        