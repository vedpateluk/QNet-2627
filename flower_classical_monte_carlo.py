"""Classical bond percolation on hierarchical (U,V)-flowers.

The nested list's leaf is [edge_open, node_infected]. The same physical
node can have multiple hierarchical index representations; build_mapping
assigns a single ID to all of them.

The cycle index convention has endpoints 0 and V, as in the user's code.
For U != V this labels the two arms in the reverse order, which does not
change the undirected flower topology.
"""
import random
from itertools import product
import matplotlib.pyplot as plt

# Parameters
n = 3
U = 2
V = 2
p = 0.5
trials = 10_000


def generate_network(U, V, n, p):
    if n == 1:
        return [[random.random() < p, False] for _ in range(U + V)]
    return [generate_network(U, V, n-1, p) for _ in range(U + V)]


def get_leaf(network, index):
    item = network
    for digit in index:
        item = item[digit]
    return item


def build_mapping(U, V, n):
    w = U + V
    parents = {}

    def find(x):
        if x not in parents:
            parents[x] = x
        if parents[x] != x:
            parents[x] = find(parents[x])
        return parents[x]

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parents[rb] = ra

    for level in range(1, n):
        for edge in product(range(w), repeat=level):
            union(edge + (0,), edge)
            next_node = edge[:-1] + ((edge[-1] + 1) % w,)
            union(edge + (V,), next_node)

    node_map = {}
    aliases = {}
    root_to_id = {}
    for index in product(range(w), repeat=n):
        root = find(index)
        if root not in root_to_id:
            root_to_id[root] = len(root_to_id)
        node_id = root_to_id[root]
        node_map[index] = node_id
        aliases.setdefault(node_id, []).append(index)
    return node_map, aliases


# Build deterministic topology once, BEFORE Monte Carlo trials.
node_map, aliases = build_mapping(U, V, n)


def mapping(index):
    return node_map[tuple(index)]


def neighbours(index, network):
    w = U + V
    node_id = mapping(index)
    neighbour_ids = set()

    # The physical node may appear at several hierarchical indices.
    for a in aliases[node_id]:
        prefix, j = a[:-1], a[-1]
        after = prefix + ((j + 1) % w,)
        before = prefix + ((j - 1) % w,)

        # Edge a goes from a to after.
        if get_leaf(network, a)[0]:
            neighbour_ids.add(mapping(after))

        # Edge before goes from before to a.
        if get_leaf(network, before)[0]:
            neighbour_ids.add(mapping(before))

    neighbour_ids.discard(node_id)
    return [list(aliases[i][0]) for i in sorted(neighbour_ids)]


def percolate(network, starts, mark_infected=False):
    """Flood from one or more start indices; return reached physical IDs."""
    searching = [list(x) for x in starts]
    queued = {mapping(x) for x in searching}
    saturated = set()

    while searching:
        spreader = searching.pop()
        node_id = mapping(spreader)
        saturated.add(node_id)

        if mark_infected:
            for alias in aliases[node_id]:
                get_leaf(network, alias)[1] = True

        for neighbour in neighbours(spreader, network):
            neighbour_id = mapping(neighbour)
            if neighbour_id not in queued:
                queued.add(neighbour_id)
                searching.append(neighbour)

    return saturated


def monte_carlo(p, trials):
    A = [0] * n
    B = [V] + [0] * (n-1)
    total_crossings = 0
    total_strength = 0.0
    n_nodes = len(aliases)

    for _ in range(trials):
        network = generate_network(U, V, n, p)

        # Before merging endpoints: does A reach B through open bonds?
        from_A = percolate(network, [A])
        total_crossings += int(mapping(B) in from_A)

        # Merge A and B: equivalently, flood from both simultaneously.
        from_AB = percolate(network, [A, B], mark_infected=True)
        total_strength += (len(from_AB) - 2) / (n_nodes - 2)

    return total_crossings / trials, total_strength / trials


def exact_crossing(p, n, U, V):
    """Analytical terminal connectivity for comparison with Monte Carlo."""
    x = p
    for _ in range(n):
        x = 1 - (1 - x**U) * (1 - x**V)
    return x


if __name__ == "__main__":
    random.seed(12345)
    crossing, P = monte_carlo(p, trials)
    print(f"(U,V)=({U},{V}), n={n}, physical nodes={len(aliases)}")
    print(f"Monte Carlo T_n({p}) = {crossing:.6f}")
    print(f"Exact       T_n({p}) = {exact_crossing(p,n,U,V):.6f}")
    print(f"Monte Carlo P_n({p}) = {P:.6f}")

    # Optional: scan probabilities
    # for prob in [i/20 for i in range(21)]:
    #     print(prob, *monte_carlo(prob, trials))

p_values = [i / 100 for i in range(101)]

for n in [2, 3, 4]:
    node_map, aliases = build_mapping(U, V, n)

    P_values = []

    for p in p_values:
        T, P = monte_carlo(p, 1000)
        P_values.append(P)

    plt.plot(p_values, P_values, label=f"n={n}")

plt.axvline(0.618034, color="black",
            linestyle="--", label="Critical threshold")

plt.xlabel("Bond probability p")
plt.ylabel("Percolating strength P")
plt.legend()
plt.show()