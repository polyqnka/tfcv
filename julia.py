import numpy as np
import matplotlib.pyplot as plt

def julia(z, c, max_iter, threshold=2):
    for i in range(max_iter):
        z = z*z + c
        if abs(z) > threshold:
            return i  
    return max_iter 

def create_julia_image(c_val, x_center, y_center, scale, width, height, max_iter, threshold=2):
    img = np.zeros((height, width))
    
    x_min = x_center - scale * 1.5
    x_max = x_center + scale * 1.5
    y_min = y_center - scale * 1.5
    y_max = y_center + scale * 1.5

    for row in range(height):
        for col in range(width):
            real_part = x_min + (col / width) * (x_max - x_min)
            imag_part = y_min + (row / height) * (y_max - y_min)
            z = complex(real_part, imag_part)
            
            color = julia(z, c_val, max_iter, threshold)
            
            img[row, col] = color
    return img

def plot_fractal(img, title, c_val, max_iter, scale):

    plt.imshow(img, cmap='twilight_shifted', origin='lower',
               extent=[img.min(), img.max(), img.min(), img.max()])
    plt.colorbar(label='Количество итераций до "убегания"')
    plt.title(f"{title}\nC={c_val}, Max Iterations={max_iter}, Scale={scale}")
    plt.xlabel('Re(z)')
    plt.ylabel('Im(z)')
    plt.show()

if __name__ == "__main__":
    width, height = 800, 800  
    x_center, y_center = 0.0, 0.0 

    # Вариации C
    julia_constants = [
        complex(-0.5251993, 0.5251993), 
        complex(0.285, 0.01),          
        complex(-0.8, 0.156),        
        complex(0, 1)            
    ]

    max_iterations_list = [50, 100, 200]

    scales = [1.0, 1e-1, 1e-2]

    for c_val in julia_constants:
        for max_iter in max_iterations_list:
            print(f"Генерирую множество Жюлиа для C={c_val}, Max Iterations={max_iter}")
            for scale in scales:
                julia_img = create_julia_image(c_val, x_center, y_center, scale, width, height, max_iter)
                plot_fractal(julia_img, "Заполненное Множество Жюлиа", c_val, max_iter, scale)

    print("Программа завершена")