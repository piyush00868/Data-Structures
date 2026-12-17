class Deque:
    def __init__(self):
        self.items = []

    # Check if the queue is empty
    def is_empty(self):
        return len(self.items) == 0

    # Add an item to the end of the queue
    def insertAtEnd(self, item):
        self.items.append(item)

    # Add an item to the front of the queue
    def insertAtFront(self, item):
        self.items.insert(0, item)

    # Remove and return the item from the front of the queue
    def deleteFromFront(self):
        if self.is_empty(): 
            raise Exception("Queue is empty. Cannot dequeue.")
        else:
            return self.items.pop(0)

    # Remove and return the item from the end of the queue
    def deleteFromEnd(self):
        if self.is_empty(): 
            raise Exception("Queue is empty. Cannot dequeue.")
        else:
            return self.items.pop()

dq = Deque()
dq.insertAtEnd(1)
dq.insertAtFront(0)
dq.insertAtEnd(3)
dq.insertAtEnd(4)
dq.insertAtFront(10)

print(dq.deleteFromEnd())  # Output: 4
print(dq.deleteFromEnd())  # Output: 3
print(dq.deleteFromFront())  # Output: 10
print(dq.deleteFromFront())  # Output: 0
print(dq.deleteFromFront())  # Output: 1
dq.deleteFromFront()  # Raises Exception: Queue is empty. Cannot dequeue.
dq.deleteFromEnd()  # Raises Exception: Queue is empty. Cannot dequeue.