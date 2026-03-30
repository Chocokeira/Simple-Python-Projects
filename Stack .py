# Stack Array Dynamic Size
class stack:
    def __init__(self, capacity):
        self.stack = []
        self.capacity = capacity

    # Check is stack capacity full
    def stack_is_full(self):
        return self.stack_size() == self.capacity
    
    # Add item in stack array
    def stack_push(self, item):
        if not self.stack_is_full():
            return self.stack.append(item)
        else:
            print('Stack is overflow, value:',  item)

    # Check the stack is empty
    def stack_is_empty(self):
        return self.stack_size() == 0
    
    # Remove/Process last item in stack array
    def stack_pop(self):
        if not self.stack_is_empty():
            return self.stack.pop()
        else:
            return 'Stack is empty'
        
    # Check last/top value in stack
    def stack_top(self):
        if not self.stack_is_empty():
            return self.stack[-1]
        else:
            return 'Stack is empty'

    # Check Stack Size  
    def stack_size(self):
        return len(self.stack)

    # Get how many data in stack
    def stack_display(self):
        print('Stack : ',self.stack)

stack = stack(4)
stack.stack_push(2)
stack.stack_push(4)
stack.stack_push(6)
stack.stack_push(8)
stack.stack_push(10)
stack.stack_display()
print('Stack Capacity :', stack.capacity)
print('Stack Size :', stack.stack_size())
print('Stack is full :', stack.stack_is_full())
print(stack.stack_pop())
print(stack.stack_top())
print(stack.stack_is_empty())
print(stack.stack_size())
stack.stack_display()
print('Stack is full :',stack.stack_is_full())


