class AdventureNode:
    def __init__(self, description):
        self.description = description
        self.left = None
        self.right = None

    def set_choices(self, left_choice=None, right_choice=None):
        self.left = left_choice
        self.right = right_choice

    def print_adventure(self, level=0, direction='Start'):
        print(' ' * (4 * level) + f'{direction}: {self.description}')
        if self.left:
            self.left.print_adventure(level + 1,'Left')
        if self.right:
            self.right.print_adventure(level +1, 'Right')
        
    # Inorder traversal (L > Root > R)
    def inorder(self):
        if self.left:
            self.left.inorder()
        print(self.description)
        if self.right:
            self.right.inorder()

    # Preorder traversal (Root > L > R)
    def preorder(self):
        print(self.description)
        if self.left:
            self.left.preorder()
        if self.right:
            self.right.preorder()
    
    # Postorder traversal (L > R > Root)
    def postorder(self):
        if self.left:
            self.left.postorder()
        if self.right:
            self.right.postorder()
        print(self.description)

# Create nodes 
start = AdventureNode('You are in a mysterious forest')
cave = AdventureNode("You enter a dark cave. There's a dragon!")
river =AdventureNode("You approach a river. It's deep and fast.")
treasure = AdventureNode('You find treasure behind the dragon!')
escape = AdventureNode('You escape safely with nothing.')
raft = AdventureNode('You build a raft and cross the river.')
drown = AdventureNode('You try to swim and drown.')

# Set Paths
start.set_choices(cave, river)
cave.set_choices(treasure, escape)
river.set_choices(raft, drown)

# Print adventure tree
start.print_adventure()

print('\nPreorder Traversal:')
start.preorder()

print('\nInorder Traversal:')
start.inorder()

print('\nPostorder Traversal:')
start.postorder()