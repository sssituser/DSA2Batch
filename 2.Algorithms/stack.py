
'''
insert,append
pop, remove , sort, reverse
count
'''
li = list()

while True:
        try:
            choice = int(input('1.Push\n2.Pop\n3.No Elements\n4.Top\n5.show\nEnter Your choice : '))
            match choice:
                case 1:
                    num = int(input('Enter a value : '))
                    li.append(num)
                case 2:
                    if li:
                        print(f'Delete element is  : {li.pop()}')
                    else:
                        print('Stack is Empty')
                case 3:
                    if li:
                        print(f'Total elements in the list : {li.count()}')
                    else:
                        print('Stack is Empty')
                case 4:
                    if li:
                        print(f'Top Element in the Stack : {li[-1]}')
                    else:
                        print('Stack is Empty')
                case 5: 
                    if li:
                        for i in range(-1,-(len(li)+1),-1):
                            print(li[i])
                    else:
                        print('Stack is Empty')
                case _:
                    print("Invalid choice")
        except:
            print("Error")
