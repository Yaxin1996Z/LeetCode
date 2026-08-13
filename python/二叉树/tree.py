class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree(values):
    if not values or values[0] is None:
        return None
    
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    
    while queue and i < len(values):
        node = queue.pop(0)
        
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    
    return root

def print_tree_visual(root):
    if not root:
        print("Empty tree")
        return
    
    def get_height(node):
        if not node:
            return 0
        return 1 + max(get_height(node.left), get_height(node.right))
    
    def print_level(nodes, level, height):
        if level > height:
            return
        
        indent = 2 ** (height - level) - 1
        spacing = 2 ** (height - level + 1) - 1
        
        line = ' ' * indent
        for i, node in enumerate(nodes):
            line += str(node.val) if node else ' '
            if i < len(nodes) - 1:
                line += ' ' * spacing
        print(line)
        
        if level < height:
            branches = ' ' * indent
            for i, node in enumerate(nodes):
                if node and node.left:
                    branches += '/'
                else:
                    branches += ' '
                branches += ' ' * ((spacing // 2) if spacing > 0 else 0)
                if node and node.right:
                    branches += '\\'
                else:
                    branches += ' '
                if i < len(nodes) - 1:
                    branches += ' ' * ((spacing // 2) if spacing > 0 else 0)
            print(branches)
        
        next_nodes = []
        for node in nodes:
            next_nodes.append(node.left if node else None)
            next_nodes.append(node.right if node else None)
        
        print_level(next_nodes, level + 1, height)
    
    height = get_height(root)
    print_level([root], 1, height)