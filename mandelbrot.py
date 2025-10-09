import numpy as np
import matplotlib.pyplot as plt

def mandelbrot(width=800, height=600, xmin=-2.5, xmax=1.5, ymin=-2.0, ymax=2.0, max_iter=200):
    """
        z_{n+1} = z_n^2 + c
    """
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    img = np.zeros(C.shape, dtype=int)

    for i in range(max_iter):
        Z = Z**2 + C
        mask = (np.abs(Z) > 2) & (img == 0)
        img[mask] = i

    img[img == 0] = max_iter
    return img

def plot_mandelbrot():
    data = mandelbrot(max_iter=300)
    plt.figure(figsize=(10, 8))
    plt.imshow(data, extent=(-2.5, 1.5, -2, 2), cmap='inferno', origin='lower')
    plt.title("Множество Мандельброта")
    plt.xlabel("Re(c)")
    plt.ylabel("Im(c)")
    plt.colorbar(label="итерации до выхода")
    plt.show()

if __name__ == "__main__":
    plot_mandelbrot()
