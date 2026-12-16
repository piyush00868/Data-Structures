class stack:
    def __init__(self):
        self.stack = []

    def length(self):
        return len(self.stack)

    #  push an item onto the stack
    def push(self, item):
        self.stack.insert(0, item)

    # peek at the top item of the stack
    def peek(self):
        if len(self.stack)== 0:
            raise Exception("Stack is empty")
        else:
            return self.stack[0]

    # pop an item off the stack
    def pop(self):
        if len(self.stack)== 0:
            raise Exception("Stack is empty")
        else:
            return self.stack.pop(0)

stack1 = stack()
stack1.push(1)
stack1.push(2)
stack1.push(3)
print(stack1.pop())
print(stack1.pop())
print(stack1.pop())  # Removes 3 from the stack
# print(stack1.peek())  # Output: 2