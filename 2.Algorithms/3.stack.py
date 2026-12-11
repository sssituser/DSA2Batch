'''
1.start
2.declare i , list,ch
3.print 1.push 2.pop 3.peek 4.count 5. Diaply 
4.input choice
5.Accoring to the choice write operation in mach case
6.end
'''
li = list()
while True:
    try:
        ch = int(input("1.Push 2.Pop 3.Peek 4.Count 5.Search 6.Display Enter Your choice : "))
        match ch:
            case 1:
                e = int(input('Enter Your Element : '))
                li.append(e)
                print(f'{e} Added Successfully')
            case 2:
                if li:
                    print(f'Deleted Element is : {li.pop()}')
                else:
                    print('Stack Is Empty')
            case 3:
                if li:
                    print(f'Top of the Stack is : {li[-1]}')
                else:
                    print('Stack is Empty')
            case 4:
                if li:
                    print(f"Elements in the Stack is : {len(li)}")
                else:
                    print(f'Stack is Empty')
            case 5:
                if li:
                    e =int(input('Enter Element to be Searched : '))
                    if e in li:
                        print(f'{e} found at index : {li.index(e)}')
                    else:
                        print(f'{e} Not Found in the Stack')
                else:
                    print("Stack is Empty")
            case 6:
                if li:
                    for i in range(len(li)-1,-1,-1):
                        print(li[i])
                else:
                    print('Stack is Empty')
            case _:
                print("Invalid Choice.......")
    except Exception as ex:
        print(ex)