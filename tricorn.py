import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap 


n_iter = 200
xmin = -2.0 
xmax = 2.0
n_points_x = 500 
ymin = -2.0
ymax = 2.0
n_points_y = 500 
escape_radius = 2.0 
C_default = complex(0.0, 0.0) 

colors_list = ['#440154', '#472175', '#3E4989', '#31688E', '#26828E', 
               '#1F9E89', '#35B779', '#6DCD59', '#B4DE2C', '#FDE725']
cmap_tricorn = ListedColormap(colors_list)


def build_tricorn_fractal(c: complex, max_iter: int, escape_radius: float) -> int:

    z = 0 + 0j 
    for i in range(max_iter):
        z = np.conj(z)**2 + c 
        if abs(z) > escape_radius:
            return i
    return max_iter


def plot_tricorn_fractal(c_param: complex, points_x: int, points_y: int, 
                         domain: tuple, iters: int, escape_r: float) -> None:

    m = np.zeros((points_y, points_x)) 
    
    xmin, xmax, ymin, ymax = domain

    X_points = np.linspace(xmin, xmax, points_x)
    Y_points = np.linspace(ymin, ymax, points_y)
    
    for iy, y in enumerate(Y_points): 
        for ix, x in enumerate(X_points): 
            
            c_for_pixel = x + y*1j 
            
            iterations = build_tricorn_fractal(c_for_pixel, iters, escape_r)
            m[iy, ix] = iterations 

    plt.figure(figsize=(10, 8))
    
    plt.imshow(m, cmap=cmap_tricorn, origin='lower', extent=[xmin, xmax, ymin, ymax],
               vmin=0, vmax=iters) 
    plt.colorbar(label='Количество итераций до "убегания"')
    plt.title(f"Фрактал Трикорн (Max Iterations={iters}, Escape Radius={escape_r})")
    plt.xlabel('Re(c)')
    plt.ylabel('Im(c)')
    plt.axis('on') 
    plt.tight_layout()
    plt.show()



print('Настройка параметров для Трикорна:')


print('Введите максимальное количество итераций (по умолчанию 200):')
n_iter_input = input()
n_iter = n_iter if len(n_iter_input) == 0 else int(n_iter_input)

print('Введите радиус убегания R (по умолчанию 2.0):')
escape_r_input = input()
escape_radius = escape_radius if len(escape_r_input) == 0 else float(escape_r_input)

plot_tricorn_fractal(C_default, points_x=n_points_x, points_y=n_points_y, 
                     domain=(xmin, xmax, ymin, ymax), iters=n_iter, escape_r=escape_radius)

print('Программа завершена.')