class Queue:
    li=list()
    def enque(self):
        num = int(input('Enter number :'))
        self.li.append(num)
        print(f'{num} is added Successfully')
    def deque(self):
        if self.li:
            print(f'Delete element is : {self.li.pop(0)}')
        else:
            print(f'Queue is Empty')
    def peek(self):
        if self.li:
            print(f'Top element in the queue : {self.li[0]}')
        else:
            print('Queue is Empty')

    def show(self):
        if self.li:
            for i in range(-1,-(len(self.li)+1),-1):
                print(self.li[i],end=" ")
            print()
        else:
            print(f'Queue is Empty')
    def count(self):
        if self.li:
            print(f"No Of Elememnts in the Que : {len(self.li)}")
        else:
            print(f'Queue is Empty')


queue = Queue()
while True:
    try:
        ch = int(input('1.Enque 2.Deque 3.Peek  4.Count  5.Show Enter Your choice : '))
        match ch:
            case 1:
                queue.enque()
            case 2:
                queue.deque()
            case 3:
                queue.peek()
            case 4:
                queue.count()
            case 5:
                queue.show()
            case _:
                print('Invalid Choice...')
    except:
        print('Error')
