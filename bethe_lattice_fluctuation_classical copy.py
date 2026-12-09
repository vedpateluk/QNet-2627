
import numpy as np
import matplotlib.pyplot as plt


def signed_cluster_size(p, depth=40):
    size = 1
    active = 1

    for level in range(depth):
        branches = 3 if level == 0 else 2

        active = np.random.binomial(active * branches, p)
        size += active

        if active == 0:
            break

    touches_boundary = (level == depth - 1 and active > 0)

    return size * np.random.choice([1, -1]) * (not touches_boundary)

depth = 20
N = 3 * 2**depth - 2
samples = 10000

p_range = np.linspace(0.3, 0.7, 100)
fluct = []
for p in p_range:

    sizes = np.array([
        signed_cluster_size(p, depth)
        for _ in range(samples)
    ])
    fluct.append(np.var(sizes))

plt.plot(p_range, fluct, label="20")

depth = 40
N = 3 * 2**depth - 2
samples = 10000

p_range = np.linspace(0.4, 0.6, 100)
fluct = []
for p in p_range:

    sizes = np.array([
        signed_cluster_size(p, depth)
        for _ in range(samples)
    ])
    fluct.append(np.var(sizes))

plt.plot(p_range, fluct, label="40")

depth = 80
N = 3 * 2**depth - 2
samples = 50000

p_range = np.linspace(0.45, 0.55, 100)
fluct = []
for p in p_range:

    sizes = np.array([
        signed_cluster_size(p, depth)
        for _ in range(samples)
    ])
    fluct.append(np.var(sizes))

plt.plot(p_range, fluct, label="80")
plt.legend()
plt.savefig("bethe lattice fluctuation")
plt.show()

# print("Fluctuation:", np.var(sizes) / N)

# plt.hist(sizes, bins=60, density=True)
# plt.xlabel("Signed cluster size containing root")
# plt.ylabel("Probability density")
# plt.show()
