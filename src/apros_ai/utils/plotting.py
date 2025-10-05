import matplotlib.pyplot as plt

def plot_example(x,y,out='experiments/results/plot.png'):
    plt.figure()
    plt.plot(x,y)
    plt.savefig(out)
    return out
