U = 2
V = 2
N = 1

def para(p1, p2):
    return 1 - (1-p1)*(1-p2)

def renorm(p, U, V):
    return para(p**U, p**V)

def AB_connectivity(p, U, V):
    for generation in range(N):
        
    for n in range(N):
        p = renorm(p, U, V)