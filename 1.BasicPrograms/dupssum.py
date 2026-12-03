'''
list = [1,3,4,1,1,3,3,2,2,5,6,7] 1+3+2=>6
1.start
2.declare list ,set, i , j, count, sum
3. for i in list:
    count = 0
    for j in list:
        if i==j:
            count+=1
    if count>1:
    set.add(i)
 4. for i in set:
        sum+=i
 5.print sum
 6.end

'''
i:int
j:int
s=set()
count:int
sum:int = 0
list = [1,3,4,1,1,3,3,2,2,5,6,7]
for i in list:
    count = 0
    for j in list:
        if i == j:
            count+=1
    if count>1:
        s.add(i)
for i in s:
    sum+=i
print(sum)


