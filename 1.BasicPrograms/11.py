'''
For the given the date of birth find the  lucky number.
'10-Oct-2026'

Example :
'10-Oct-2020'
10 + 10+2020
2040=>2+0+4+0=> 6 is the lucky number

function Name : getluckynumber  paramter : string :dob
split the date month year
date = 10
month = Oct--->getmonth()=>10
year = 2020
Add date month year
sum > 9 digitSum

'''
def getmonth(month:str): # Jbnuary 
    months =['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']
    month = month.lower()
    for m in months:
        if month.__contains__(m):
            return months.index(m)+1
    return 0
  
def digitsum(num:int): # 456
    sum = 0
    while num>0:
        sum +=num%10
        num//=10
    return sum

def getluckynum(dob:str):
    res = dob.split('-')
    date = int(res[0])
    month = getmonth(res[1])
    year = int(res[2])
    sum = date+month+year
    if sum>9:
        sum = digitsum(sum)
    return sum


print(getmonth('march'))
print(digitsum(345))
dob = "10-Oct-2020"
print(f'Given date of birth :{dob} lucky number is :{getluckynum(dob)}')
