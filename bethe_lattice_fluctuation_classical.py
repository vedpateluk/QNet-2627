import numpy as np
import matplotlib.pyplot as plt

import numpy as np


def parallel(c):
    return 1-np.prod(1-c, axis=1)
    # a = (1 + np.sqrt(1 - c**2)) / 2
    # a = np.maximum(0.5, np.prod(a, axis=1))
    # return 2 * np.sqrt(a * (1 - a))


def sponge_crossing(c, dc, depth=40, samples=100000):
    low, high = max(0, c-dc), min(1, c+dc)

    x = np.ones(samples)

    for n in range(depth - 1):
        children = np.random.choice(x, (samples, 2))
        edges = np.random.uniform(low, high, (samples, 2))
        x = parallel(edges * children)

    children = np.random.choice(x, (samples, 3))
    edges = np.random.uniform(low, high, (samples, 3))

    return parallel(edges * children)


# crossing = sponge_crossing(c=0.71, dc=0.000005)
c_critical = 1/np.sqrt(2)

# plt.hist(crossing, bins=60, density=True)
# plt.xlabel("Sponge-crossing concurrence")
# plt.ylabel("Probability density")
# plt.show()

def plot_fluct_vs_dc(c, label = ""):
    dc_range = np.arange(0,.005,.001)
    flucts = []
    for dc in dc_range:
        crossing = sponge_crossing(c=c, dc=dc)
        fluct = np.std(crossing)
        flucts.append(fluct)
    plt.plot(dc_range, flucts, label = label)
dc_range = np.arange(0,.05,.001)

def plot_fluct_vs_c(dc, label = "", depth=40):
    c_range = np.linspace(0,1,100)
    flucts = []
    for c in c_range:
        crossing = sponge_crossing(c=c, dc=dc, depth=depth)
        fluct = np.std(crossing)
        flucts.append(fluct)
    plt.plot(c_range, flucts, label = label)


# plot_fluct_vs_dc(c_critical, "critical")
# plot_fluct_vs_dc(c_critical - 0.0001, "0.0001")
# plot_fluct_vs_dc(c_critical - 0.001, "0.001")
# plot_fluct_vs_dc(c_critical - 0.01, "0.01")
# plot_fluct_vs_dc(c_critical - 0.1, "0.1")

plot_fluct_vs_c(0.001, label = "40");print("w")
plot_fluct_vs_c(0.001, label = "80", depth=80);print("w")
plot_fluct_vs_c(0.001, label = "160", depth=160);print("w")
# plot_fluct_vs_c(0.001, label = "320", depth=320);print("w")
# plot_fluct_vs_c(0.001, label = "640", depth=640)
# plot_fluct_vs_c(0.0001, label = "0.0001")

plt.legend()


plt.show()