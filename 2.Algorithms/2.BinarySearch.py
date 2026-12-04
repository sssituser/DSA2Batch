list=[10,40,60,80,70,50,90]

''' 
1.start
2.Delare the list , key,low, high,mid
3.sort the list
4. low = 0  high = len(list)-1
5. mid term = low+high//2
6. compre if li[mid]==key
7.print key found mid location
8. if key > mid value
  low = mid+1
9. other wise
   high=  mid -1
10. Other wise print key not found

'''
list=[10,40,60,80,70,50,90,20,30] 
key = int(input("Enter key to be searched : "))
list.sort()
low = 0  # 0
high = len(list)-1 # 8
while low<=high: 
    mid = (low+high) 
    if list[mid]==key:
        print(f'{key} found at {mid} location')
        break
    elif key>list[mid]:
        low = mid+1 
    else:
        high=mid-1 
else:
    print(f'{key} not found')
        
    