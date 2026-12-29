
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            print(temp.next,temp.data)
            temp = temp.next
        temp.next = new_node
  
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    def search(self, key):
        temp = self.head
        while temp:
            if temp.data == key:
               return True
            temp = temp.next
        return False

    def delete(self, key):
        temp = self.head
        prev = None
        while temp:
            if temp.data == key:
                if prev:
                    prev.next = temp.next
                else:
                    self.head = temp.next
                return
            prev = temp
            temp = temp.next
        

ll = LinkedList()
while True:
    choice = int(input('1.Append 2.Delete 3.Display 4.Search    Enter your choice : '))
    match choice:
        case 1:
            value = int(input('Enter a value : '))
            ll.append(value)
            print('Data added Successfully....')
        case 2:
            if ll.head is not None:
                value = int(input('Enter Element to be deleted : '))
                if ll.search(value):
                    ll.delete(value)
                    print('Data Deleted Successfully')
                else:
                    print(f'{value} Not Found')
            else:
                print('Linked List is Empty')
        case 3:
            if ll.head is not None:
                ll.display()
            else:
                print('Linked list is Empty')
        case 4:
            if ll.head is not None:
                value = int(input('Enter Elelment to be searched : '))
                if ll.search(value):
                    print(f'{value} Found in the linked list')
                else:
                    print(f'{value} Not Found in the linked list')
            else:
                print('LInked list is Empty')
        case _:
            print('Invalid choice .....')