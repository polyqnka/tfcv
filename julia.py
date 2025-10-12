import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


n_iter_default = 150 
xmin_default = -2.0
xmax_default = 2.0
ymin_default = -2.0
ymax_default = 2.0

n_points_x = 800 
n_points_y = 800 
escape_radius_default = 2.0 

cmap_julia = plt.cm.get_cmap('viridis', 256) 

def calculate_julia(z_start: complex, c_param: complex, max_iter: int, escape_radius: float) -> int:

    z = z_start 
    for i in range(max_iter):
        z = z**2 + c_param 
        if abs(z) > escape_radius:
            return i 
    return max_iter 


def plot_julia_fractal(c_constant: complex, points_x: int, points_y: int, 
                       domain: tuple, iters: int, escape_r: float) -> None:

    m = np.zeros((points_y, points_x))
    
    xmin, xmax, ymin, ymax = domain
    
    X_points = np.linspace(xmin, xmax, points_x)
    Y_points = np.linspace(ymin, ymax, points_y)
    
    for iy, y in enumerate(Y_points): 
        for ix, x in enumerate(X_points): 
            z_for_pixel = x + y*1j 
            
            iterations = calculate_julia(z_for_pixel, c_constant, iters, escape_r)
            m[iy, ix] = iterations 

    plt.figure(figsize=(10, 8))
    plt.imshow(m, cmap=cmap_julia, origin='lower', extent=[xmin, xmax, ymin, ymax],
               vmin=0, vmax=iters) 
    plt.colorbar(label='Количество итераций до "убегания"')
    plt.title(f"Множество Жюлиа для c = {c_constant} (Max Iterations={iters}, Escape Radius={escape_r})")
    plt.xlabel('Re(z_0)')
    plt.ylabel('Im(z_0)')
    plt.axis('on') 
    plt.tight_layout()
    plt.show()


print('Настройка параметров для множества Жюлиа:')

print('\nВведите комплексную константу c для множества Жюлиа :')
print('  (по умолчанию: -0.74543 + 0.11301j)')
c_input_str = input()
try:
    if len(c_input_str) == 0:
        c_constant = complex(-0.74543, 0.11301) 
    else:
        c_constant = complex(c_input_str)
except ValueError:
    print("Ошибка при разборе комплексного числа. Использую значение по умолчанию.")
    c_constant = complex(-0.74543, 0.11301)


print(f'\nВведите максимальное количество итераций (по умолчанию {n_iter_default}):')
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
    print(f'Введите Re(z_0) min (по умолчанию {xmin_default}):')
    xmin_input = input()
    current_xmin = xmin_default if len(xmin_input) == 0 else float(xmin_input)

    print(f'Введите Re(z_0) max (по умолчанию {xmax_default}):')
    xmax_input = input()
    current_xmax = xmax_default if len(xmax_input) == 0 else float(xmax_input)

    print(f'Введите Im(z_0) min (по умолчанию {ymin_default}):')
    ymin_input = input()
    current_ymin = ymin_default if len(ymin_input) == 0 else float(ymin_input)

    print(f'Введите Im(z_0) max (по умолчанию {ymax_default}):')
    ymax_input = input()
    current_ymax = ymax_default if len(ymax_input) == 0 else float(ymax_input)


plot_julia_fractal(c_constant=c_constant, points_x=n_points_x, points_y=n_points_y, 
                   domain=(current_xmin, current_xmax, current_ymin, current_ymax), 
                   iters=n_iter, escape_r=escape_radius)

print('Программа завершена.')