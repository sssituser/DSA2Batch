'''
start
declare num sum i
Read num or input num
set i = 1
set sum = 0
repeat while i <= num
       sum = sum+i
       i+=1
print sum
end
'''
num:int
sum:int 
i:int
num = int(input('Enter a number : '))
i = 1
sum = 0
while i<=num:
    sum = sum+i
    i+=1
print(sum)
