import numpy as np
import matplotlib.pyplot as plt

def julia_point(z_initial, c, max_iter, threshold=2):
    z = z_initial 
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
            z_initial = complex(real_part, imag_part)
            
            iterations = julia_point(z_initial, c_val, max_iter, threshold)
            
            img[row, col] = iterations
    return img

def plot_fractal(img, title, c_val, x_center, y_center, scale, max_iter):
    plt.figure(figsize=(10, 8))
    plt.imshow(img, cmap='twilight_shifted', origin='lower',
               extent=[x_center - scale * 1.5, x_center + scale * 1.5, 
                       y_center - scale * 1.5, y_center + scale * 1.5]) 
    plt.colorbar(label='Количество итераций до "убегания"')
    plt.title(f"{title}\nC={c_val}, Center=({x_center:.4f}, {y_center:.4f}), Scale={scale}, Max Iterations={max_iter}")
    plt.xlabel('Re(z)')
    plt.ylabel('Im(z)')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    width, height = 800, 800 
    
    max_iterations_list = [50, 150, 300]

    julia_constants = [
        {"c_val": complex(-0.5251993, 0.5251993), "description": "Симметричная Жюлиа"}, 
        {"c_val": complex(0.285, 0.01),          "description": "Классическая Жюлиа"},          
        {"c_val": complex(-0.8, 0.156),          "description": "Спиралевидная Жюлиа"},        
        {"c_val": complex(0, 1),                 "description": "Асимметричная Жюлиа"}           
    ]

    julia_views = [
        {"center_x": 0.0, "center_y": 0.0, "scale": 1.0, "description_suffix": "Общий вид"},
        {"center_x": 0.0, "center_y": 0.0, "scale": 0.1, "description_suffix": "Приближение (x10)"},
        {"center_x": 0.0, "center_y": 0.0, "scale": 0.01, "description_suffix": "Глубокое приближение (x100)"},
    ]

    for c_item in julia_constants:
        c_val = c_item["c_val"]
        c_desc = c_item["description"]
        
        print(f"Генерирую множество Жюлиа для C={c_val} ({c_desc})")
        for max_iter in max_iterations_list:
            for view in julia_views:
                x_c, y_c, sc = view["center_x"], view["center_y"], view["scale"]
                view_desc = view["description_suffix"]
                
                print(f"   Max Iterations={max_iter}, Scale={sc}, View: {view_desc}")
                julia_img = create_julia_image(c_val, x_c, y_c, sc, width, height, max_iter)
                plot_fractal(julia_img, f"Множество Жюлиа: {c_desc} - {view_desc}", c_val, x_c, y_c, sc, max_iter)

    print("\nГенерация всех визуализаций множества Жюлиа завершена.")