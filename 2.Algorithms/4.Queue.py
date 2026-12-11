li = []
while True:
    try:
        ch =int(input('1.Enque 2.Deque 3.Top  4.Count  5.Show  Enter Your choice : '))
        match ch:
            case 1:
                num = int(input('Enter Element : '))
                li.append(num)
                print(f'{num} added to the Queue Successfully')
            case 2:
                if li:
                    print(f'Deleted elements is : {li.pop(0)}')
                else:
                    print('Queue is Empty') 
            case 3:
                if li:
                    print(f'Top Element in the Queue is : {li[0]}')   
                else:
                    print('Queue is Empty')
            case 4:
                if li:
                    print(f'No of elements in the Queue : {len(li)}')
                else:
                    print('Queue is Empty')
            case 5:
                if li:
                    print('--------Elements in the Queue are-----')
                    for i in range(-1,-(len(li)+1),-1):
                        print(li[i],end=" ")
                    print()
                else:
                    print('Queue is Empty')
            case _:
                print('Invalid Choice......')                
    except:
        print("Error")
