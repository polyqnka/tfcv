import numpy as np
import matplotlib.pyplot as plt

def julia(c=-0.5251993 + 0.5251993j, width=800, height=600,
          xmin=-1.5, xmax=1.5, ymin=-1.5, ymax=1.5, max_iter=200):
    """
        z_{n+1} = z_n^2 + c
        с - фиксированое число из множества С
    """
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    img = np.zeros(Z.shape, dtype=int)

    for i in range(max_iter):
        Z = Z**2 + c
        mask = (np.abs(Z) > 2) & (img == 0)
        img[mask] = i

    img[img == 0] = max_iter
    return img

def plot_julia():
    data = julia(max_iter=300)
    plt.figure(figsize=(10, 8))
    plt.imshow(data, extent=(-1.5, 1.5, -1.5, 1.5),
               cmap='twilight', origin='lower')
    plt.title("Множество Жюлиа (c = -0.5251993 + 0.5251993i)")
    plt.xlabel("Re(z)")
    plt.ylabel("Im(z)")
    plt.colorbar(label="итерации до выхода")
    plt.show()

if __name__ == "__main__":
    plot_julia()
