"""
The class MinimaxTree implements the algorithm Minimax with alpha-beta pruning for an N-ary tree. Internal nodes of the tree may have from 1 to N children.
The values of the leaves must be integers, since they represent scores of a game.

The tree is implemented using a dictionary, nodes are the keys of the dictionary and their children are represented using a list of nodes, which may be internal nodes or leaves.

MinimaxTree = { node-1: [child-1-1, child-1-2, ... child-1-m],
                node-2: [child-2-1, child-2-2, ... child-2-m],
                ...
                node-n: [child-n-1, child-n-2, ... child-n-m] }

The class MinimaxTree implements the following functions:

- def __init__(self, tree): The constructor initializes the private variables self.__tree and self.__root, corresponding to the tree and its root.
- def minimax_min(self): Returns a tuple with the value for the Min player and a list with the explored nodes.
- def minimax_max(self): Returns a tuple with the value for the Max player and a list with the explored nodes.
- def __minimax_min(self, node, alpha, beta): Private helper function used by minimax_min().
- def __minimax_max(self, node, alpha, beta): Private helper function used by minimax_max().
- def __str__(self): Returns the depth-first search traversal of the tree as a string.

function minimax_min(node, alpha, beta)
   if node is a leaf
      return the value of the node

   best value = +infinity

   for each child of node
      best value = min(best value, minimax_max(child, alpha, beta))

      beta = min(beta, best value)

      if alpha >= beta, prune the remaining children

   return best value

function minimax_max(node, alpha, beta)
   if node is a leaf
      return the value of the node

   best value = −infinity

   for each child of node
      best value = max(best value, minimax_min(child, alpha, beta))

      alpha = max(alpha, best value)

      if alpha >= beta, prune the remaining children

   return best value

"""

class MinimaxTree:
    def __init__(self, tree=None):
        self.__tree = {} if tree is None else tree
        self.__root = None if tree is None else list(self.__tree.keys())[0]

    def __str__(self):
        # iterative depth-first search traversal of the tree using a stack, the stack is implemented using a list
        #
        # initialy, the stack contains the root of the tree
        #
        # while the stack is not empty
        #    pop a node and "print" its value
        #    if the node is an internal node, push its children on the stack in reverse order
        if self.__root is None:
            return ""

        traversal = []
        stack = [self.__root]

        while stack:
            node = stack.pop()
            traversal.append(str(node))

            # If internal node, push children in reverse order
            if not isinstance(node, int) and node in self.__tree:
                children = self.__tree[node]
                for child in reversed(children):
                    stack.append(child)

        return " ".join(traversal)

    def minimax_min(self):
        self.__explored_nodes = []

        return (self.__minimax_min(self.__root, float("-inf"), float("inf")), " ".join(map(str, self.__explored_nodes)))

    def minimax_max(self):
        self.__explored_nodes = []

        return (self.__minimax_max(self.__root, float("-inf"), float("inf")), " ".join(map(str, self.__explored_nodes)))

    def __minimax_min(self, node, alpha, beta):
        self.__explored_nodes.append(node)

        # if the node is a leaf, return its value

        if isinstance(node, int):
            return node

        # if the node is not a leaf, minimize the value of its children

        best_value = float("inf")

        for child in self.__tree[node]:
            best_value = min(best_value, self.__minimax_max(child, alpha, beta))

            beta = min(beta, best_value)

            # if alpha >= beta, prune remaining children

            if alpha >= beta:
                break

        return best_value

    def __minimax_max(self, node, alpha, beta):
        self.__explored_nodes.append(node)

        # if the node is a leaf, return its value

        if isinstance(node, int):
            return node

        # if the node is not a leaf, maximize the value of its children

        best_value = float("-inf")

        for child in self.__tree[node]:
            best_value = max(best_value, self.__minimax_min(child, alpha, beta))

            alpha = max(alpha, best_value)

            # if alpha >= beta, prune remaining children

            if alpha >= beta:
                break

        return best_value

      

    
    