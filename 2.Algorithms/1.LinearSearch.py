
'''
1.start
2.declare list key low high mid
3.sort the list
4. while low <= high
      mid = low+high//2
      if list[mid] == key:
        print key found and mid locatin
        break
      elif if key>list[mid]
        low = mid+1
      else
        high = mid-1
   else:
    print key not found
5.end


'''
li=[10,40,30,70,80,90,50,20,60]
li.sort()
low = 0
high = len(li)-1
key = int(input('Enter Element to be searched : '))
while low <=high:
    mid = (low+high)//2
    if li[mid]==key:
        print(f'{key} found at {mid} location')
        break
    elif key>li[mid]:
        low = mid+1
    else:
        high = mid-1
else:
    print(f'{key} not found ')

