import numpy as np
import matplotlib.pyplot as plt

def mandelbrot_point(c, max_iter, escape_radius=2):
    z = 0 + 0j
    for i in range(max_iter):
        z = z*z + c
        if abs(z) > escape_radius:
            return i
    return max_iter 

def create_mandelbrot_image(x_center, y_center, scale, width, height, max_iter, escape_radius=2):

    img = np.zeros((height, width))

    x_min = x_center - scale * 1.5 
    x_max = x_center + scale * 1.5
    y_min = y_center - scale * 1.5
    y_max = y_center + scale * 1.5

    for row in range(height):
        for col in range(width):
            real_c = x_min + (col / width) * (x_max - x_min)
            imag_c = y_min + (row / height) * (y_max - y_min)
            c = complex(real_c, imag_c)
            
            iterations = mandelbrot_point(c, max_iter, escape_radius)
            
            img[row, col] = iterations
    return img

def plot_fractal(img, title, x_center, y_center, scale, max_iter):

    plt.figure(figsize=(10, 8))
    plt.imshow(img, cmap='magma', origin='lower',
               extent=[x_center - scale * 1.5, x_center + scale * 1.5, 
                       y_center - scale * 1.5, y_center + scale * 1.5])
    plt.colorbar(label='Количество итераций до "убегания"')
    plt.title(f"{title}\nCenter=({x_center:.4f}, {y_center:.4f}), Scale={scale}, Max Iterations={max_iter}")
    plt.xlabel('Re(c)')
    plt.ylabel('Im(c)')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    width, height = 800, 800  

    max_iterations_list = [50, 150, 300]


    mandelbrot_views = [
        {"center_x": -0.5, "center_y": 0.0, "scale": 1.0, "description": "Полное множество"},
        
        {"center_x": -0.745, "center_y": 0.113, "scale": 0.1, "description": "Долина морского конька (увеличение 1)"},
        {"center_x": -0.745, "center_y": 0.113, "scale": 0.01, "description": "Долина морского конька (увеличение 2)"},
        {"center_x": -0.745, "center_y": 0.113, "scale": 0.001, "description": "Долина морского конька (увеличение 3)"},

        {"center_x": -0.16, "center_y": 1.04, "scale": 0.05, "description": "Спираль в верхней части"},
        {"center_x": -0.16016, "center_y": 1.03756, "scale": 0.0005, "description": "Глубокое приближение к спирали"},
        
        {"center_x": 0.35, "center_y": 0.05, "scale": 0.2, "description": "Часть хвоста"}
    ]

    for view in mandelbrot_views:
        x_c, y_c, sc = view["center_x"], view["center_y"], view["scale"]
        desc = view["description"]
        
        print(f"Генерирую '{desc}'")
        for max_iter in max_iterations_list:
            print(f"   Max Iterations={max_iter}, Scale={sc}")
            mandelbrot_img = create_mandelbrot_image(x_c, y_c, sc, width, height, max_iter)
            plot_fractal(mandelbrot_img, f"Множество Мандельброта: {desc}", x_c, y_c, sc, max_iter)

    print("Программа завершена")