'''
start
declare variable num
Read num or Input num
Find the Remainder
rem = num%2 
if rem == 0 
print num is even
else
print num is odd
end
'''
num:int
num = int(input('Enter num : '))
if num%2 == 0:
    print(f'{num} is even')
else:
    print(f'{num} is odd')