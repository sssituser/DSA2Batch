'''
unique sum of the elements in the list
1.Start
2.Declare variables list, sum , i , j , count
3. for i in list: 
       count = 0
       for j in list:
           if i==j:
              count+=1
    if count == 1
        sum+=i
4.Print sum
5.end      
dups sum of the elements in the list
1.Start
2.Declare variables list, sum , i , j , count
3. for i in list: 
       count = 0
       for j in list:
           if i==j:
              count+=1
    if count == 2
        sum+=i
4.Ater removie the element rom the  list        
5.Print sum
6.end     

'''
i:int
j:int
sum:int = 0
count:int
list=[11,22,33,11,45,48,22]   # 11+22=
for i in list:
    count = 0
    for j in list:
        if i==j:
            count+=1
    if count==1:
        sum+=i
print(sum)

i:int
j:int
sum:int = 0
count:int
list=[22,33,11,45,48,22,11]   # 11+22=
for i in list:
    count = 0
    for j in list:
        if i==j:
            count+=1
    if count>1:
        sum+=i
        list.remove(i)
print(sum)


