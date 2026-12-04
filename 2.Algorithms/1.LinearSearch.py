list=[10,40,60,80,70,50,90]
key = int(input("Enter Element to Search: "))
for i in range(len(list)):
    if list[i]==key:
        print(f'{key} found at {i} index')
        break
else:
    print(f'{key} is not found')

