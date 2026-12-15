class Node:
    def __init__(self, value=None):
        self.data = value
        self.next = None
        self.prev = None

class DoublyLL:
    def __init__(self):
        self.head = None

    def insertAtEnd(self, value):
        temp = Node(value)
        if self.head is None:
            self.head = temp
            return
        t = self.head
        while t.next is not None:
            t = t.next
        t.next = temp
        temp.prev = t

    def insertAtBeg(self, value):
        temp = Node(value)
        if self.head is None:
            self.head = temp
            return
        temp.next = self.head
        self.head.prev = temp
        self.head = temp

    def insertAtMid(self, value, x):
        if self.head is None:
            print(f"List empty, cannot insert after {x}")
            return
        
        t = self.head
        while t is not None and t.data != x:
            t = t.next

        if t is None:
            print(f"Value {x} not found")
            return

        temp = Node(value)
        temp.next = t.next
        temp.prev = t
        if t.next is not None:  # if not inserting at end
            t.next.prev = temp
        t.next = temp

    def deleteLL(self, value):
        if self.head is None:
            print("linked list is empty")
            return

        t = self.head
        
        # case 1: delete head
        if t.data == value:
            self.head = t.next
            if self.head is not None:
                self.head.prev = None
            return

        # case 2: delete middle / end
        while t is not None:
            if t.data == value:
                if t.prev is not None:
                    t.prev.next = t.next
                if t.next is not None:
                    t.next.prev = t.prev
                return  # exit after delete
            t = t.next
        
        print(f"Value {value} not found")

    def PrintDLL(self):
        if self.head is None:
            print("List is empty")
            return
        t1 = self.head
        while t1.next is not None:
            print(t1.data, end=" <--> ")
            t1 = t1.next
        print(t1.data)

obj = DoublyLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtEnd(40)
obj.insertAtBeg(5)
obj.insertAtBeg(0)
obj.insertAtMid(50, 20)
obj.deleteLL(0)
obj.deleteLL(50)
obj.deleteLL(40)
obj.PrintDLL()