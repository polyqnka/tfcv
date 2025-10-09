import julia
import mandelbrot
import tricorn

print("выберите фрактал:")
print("1 — Множество Жюлиа")
print("2 — Множество Мандельброта")
print("3 — Множество Тринити")

choice = input("введите номер: ")

try:
    max_iter = int(input("введите количество итераций: "))
except ValueError:
    print("ввод не принят, по умолчанию 300 итераций")
    max_iter = 300

if choice == "1":
    julia.plot_julia(max_iter=max_iter)
elif choice == "2":
    mandelbrot.plot_mandelbrot(max_iter=max_iter)
elif choice == "3":
    tricorn.plot_tricorn(max_iter=max_iter)
else:
    print("выберите 1, 2 или 3")
