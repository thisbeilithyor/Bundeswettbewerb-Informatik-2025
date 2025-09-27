import math

tree = "(((()()()()))(()()()))"

INITIAL_WIDTH = 100

connectors = []

def remove_trash(myString: str):
    while myString.find("()") >= 0:
        index = myString.find("()")
        first = myString[:index]
        second = myString[(index+2):]
        myString = first + second

    return myString

def count_siblings(tree: str):
    index_blatt = tree.find("()")

    #siblings
    siblings_counter = 0
    while tree[index_blatt+2] == "(" and tree[index_blatt+3] == ")":
        siblings_counter = siblings_counter + 1
        fist = tree[:(index_blatt+2)]
        seond = tree[(index_blatt+4):]
        tree = fist+seond

    return siblings_counter, tree

siblings_orders = []
tree_copy = tree

while len(tree_copy) > 0:
    pass


while tree.find("()") > 0:
    index_blatt = tree.find("()")

    #siblings
    siblings_counter, tree = count_siblings(tree)

    #depth
    ancestors = tree[:index_blatt]

    ancestors = remove_trash(ancestors)

    depth = ancestors.count("(")

    #caluculate width
    total_siblings = siblings_counter + 1 #der eigentliche auch dazu
    direct_ancestor_width = INITIAL_WIDTH / 2**(depth-1)
    siblings_width = direct_ancestor_width / total_siblings

    for i in range(0, total_siblings):
        connectors.append(siblings_width)
    
    #remove direct ancestors
    while tree[index_blatt+2] == ")":
        i1 = index_blatt-1
        i2 = index_blatt+2
        t1 = tree[:i1]
        t2 = tree[(i2+1):]
        tree = t1+"()"+t2
        index_blatt = tree.find("()")
        if tree == "()":
            break

    #remove item
    first = tree[:index_blatt]
    second = tree[(index_blatt+2):]

    tree = first + second

print(connectors)
