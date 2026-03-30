# Stack Array Dynamic Size
class Stack:
    def __init__(self):
        self.stack = []
    
    # Add item in stack array 
    def stack_push(self, item):
        return self.stack.append(item)
    
    # Check the stack is empty
    def stack_is_empty(self):
        return len(self.stack) == 0
    
    # Remove/Process last item in stack array
    def stack_pop(self):
        if  not self.stack_is_empty():
            return self.stack.pop()
        else:
            return 'Stack is not empty'
        
    # Check Last/Top Value in Stack
    def stack_top(self):
        if not self.stack_is_empty():
            return self.stack[-1]
        else:
            return 'Stack is not empty' 
    
    # Get how many data in stack
    def stack_size(self):
        return len(self.stack)
    
    # Show data in stack
    def stack_display(self):
        print('stack : ', self.stack)

stack = Stack()
stack.stack_push(2)
stack.stack_push(4)
stack.stack_push(6)
stack.stack_push(8)
stack.stack_push(10)
stack.stack_display()
print(stack.stack_pop())
print(stack.stack_top())
print(stack.stack_is_empty())
print(stack.stack_size())
stack.stack_display()

