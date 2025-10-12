import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


n_iter_default = 100 
xmin_default = -2.0
xmax_default = 1.0
ymin_default = -1.5
ymax_default = 1.5

n_points_x = 1200 
n_points_y = 800 
escape_radius_default = 2.0 

cmap_mandelbrot = plt.cm.get_cmap('magma_r', 256)

def calculate_mandelbrot(c: complex, max_iter: int, escape_radius: float) -> int:

    z = 0 + 0j 
    for i in range(max_iter):
        z = z**2 + c  
        if abs(z) > escape_radius:
            return i 
    return max_iter 


def plot_mandelbrot_fractal(points_x: int, points_y: int, 
                            domain: tuple, iters: int, escape_r: float) -> None:
    
    m = np.zeros((points_y, points_x))
    
    xmin, xmax, ymin, ymax = domain
    
    X_points = np.linspace(xmin, xmax, points_x)
    Y_points = np.linspace(ymin, ymax, points_y)
    
    for iy, y in enumerate(Y_points): 
        for ix, x in enumerate(X_points):
            c_for_pixel = x + y*1j 
            
            iterations = calculate_mandelbrot(c_for_pixel, iters, escape_r)
            m[iy, ix] = iterations

    plt.figure(figsize=(10, 8))
    plt.imshow(m, cmap=cmap_mandelbrot, origin='lower', extent=[xmin, xmax, ymin, ymax],
               vmin=0, vmax=iters) 
    plt.colorbar(label='Количество итераций до "убегания"')
    plt.title(f"Множество Мандельброта (Max Iterations={iters}, Escape Radius={escape_r})")
    plt.xlabel('Re(c)')
    plt.ylabel('Im(c)')
    plt.axis('on')
    plt.tight_layout()
    plt.show()



# 1. Полный вид
plot_mandelbrot_fractal(points_x=n_points_x, points_y=n_points_y, 
                       domain=(-3.2, 1.8, -1.333, 1.333), 
                       iters=100, escape_r=escape_radius_default)

# 2. "Усики"
plot_mandelbrot_fractal(points_x=n_points_x, points_y=n_points_y, 
                       domain=(-0.78, -0.74, 0.064, 0.104), 
                       iters=500, escape_r=escape_radius_default)

# 3. "Морской конёк"
plot_mandelbrot_fractal(points_x=n_points_x, points_y=n_points_y, 
                       domain=(-0.7454, -0.7446, 0.1046, 0.1054), 
                       iters=1000, escape_r=escape_radius_default)

# 4. Долина
plot_mandelbrot_fractal(points_x=n_points_x, points_y=n_points_y, 
                       domain=(0.273, 0.277, -0.007, 0.007), 
                       iters=300, escape_r=escape_radius_default)

# 5. Граница
plot_mandelbrot_fractal(points_x=n_points_x, points_y=n_points_y, 
                       domain=(-1.2522, -1.2518, 0.0448, 0.0452), 
                       iters=1500, escape_r=escape_radius_default)




print('Настройка параметров для множества Мандельброта:')

print(f'Введите максимальное количество итераций (по умолчанию {n_iter_default}):')
n_iter_input = input()
n_iter = n_iter_default if len(n_iter_input) == 0 else int(n_iter_input)

print(f'Введите радиус убегания R (по умолчанию {escape_radius_default}):')
escape_r_input = input()
escape_radius = escape_radius_default if len(escape_r_input) == 0 else float(escape_r_input)

print(f'\nТекущие границы: Re от {xmin_default} до {xmax_default}, Im от {ymin_default} до {ymax_default}')
print('Хотите изменить границы для приближения? (y/n, по умолчанию n):')
change_bounds = input().strip().lower()

current_xmin = xmin_default
current_xmax = xmax_default
current_ymin = ymin_default
current_ymax = ymax_default

if change_bounds == 'y':
    print(f'Введите Re(c) min (по умолчанию {xmin_default}):')
    xmin_input = input()
    current_xmin = xmin_default if len(xmin_input) == 0 else float(xmin_input)

    print(f'Введите Re(c) max (по умолчанию {xmax_default}):')
    xmax_input = input()
    current_xmax = xmax_default if len(xmax_input) == 0 else float(xmax_input)

    print(f'Введите Im(c) min (по умолчанию {ymin_default}):')
    ymin_input = input()
    current_ymin = ymin_default if len(ymin_input) == 0 else float(ymin_input)

    print(f'Введите Im(c) max (по умолчанию {ymax_default}):')
    ymax_input = input()
    current_ymax = ymax_default if len(ymax_input) == 0 else float(ymax_input)

plot_mandelbrot_fractal(points_x=n_points_x, points_y=n_points_y, 
                        domain=(current_xmin, current_xmax, current_ymin, current_ymax), 
                        iters=n_iter, escape_r=escape_radius)

print('Программа завершена.')