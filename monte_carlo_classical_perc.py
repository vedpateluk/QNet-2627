#parameterise points and links with strings of numbers from 0 to U+V
#there should be some rules for which links are connected to which nodes

#start with just 2,2 flower
#numbers 0 to 3
#eg, node 10 is the same as 02, so deepest layer nodes do not end in a 0 or 2 (0, or V)
#do one for loop for each generation and at the deepest for loop (where edges are defined), create edges with probability p
#also initialise the "infected" flags

import random

n = 3
U = 2
V = 2
p = 0.5

def generate_network(U, V, n):
    if n == 1:
        layer=[]
        for i in range(U+V):
            # if i==0 or i==V:
            #     layer.append([random.random()<p])#[connected (True or False)]
            # else:
            layer.append([random.random()<p,False])# [connected (link), infected_status (node)]
        return layer
    else:
        layer=[]
        for i in range(U+V):
            layer.append(generate_network(U, V, n-1))
        return layer

def get_leaf(network, index):#index nodes
    item = network
    for digit in index:
        item = item[digit]
    return item

def percolate(network, n):
    saturated = []
    searching = [[0]*n]# [A]
    while len(searching)!=0:
        spreader = searching.pop()
        saturated.append(mapping(spreader))
        neighbour_list = neighbours(spreader)
        filtered_list = []
        for neighbour in neighbour_list:
            if (mapping(neighbour) not in saturated+[mapping(x) for x in searching]):
                filtered_list.append(neighbour)
        searching = searching + filtered_list



network = generate_network(U, V, n)

percolate(network, n)