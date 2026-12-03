'''
start
declare variabes num1 ,  num2, num3  max
Read num1 or input num1
Read num2 or Input num2
Read num3 or input num3 
max = num1 
if num2>max  
max = num2   
if num3>max
max = num3
print max
End

'''
num1:int
num2:int
num3:int
max:int
num1 = int(input('Enter num1 : '))
num2 = int(input('Enter num2 : '))
num3 = int(input('Enter num3 : '))
max = num1
if(num2>max):
    max = num2
if(num3>max):
    max = num3
print(max)
