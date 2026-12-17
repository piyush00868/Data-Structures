class Queue:
    def __init__(self):
        self.items = []

    # Check if the queue is empty
    def is_empty(self):
        return len(self.items) == 0

    # Add an item to the end of the queue
    def enqueue(self, item):
        self.items.append(item)

    # Remove and return the item from the front of the queue
    def dequeue(self):
        if self.is_empty(): 
            raise Exception("Queue is empty. Cannot dequeue.")
        else:
            return self.items.pop(0)

q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)

print(q.dequeue())  # Output: 1
print(q.dequeue())  # Output: 2
print(q.dequeue())  # Output: 3
print(q.dequeue())  # Raises Exception: Queue is empty. Cannot dequeue.