# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt

# Задаем ось z (длина волокна)
z = np.linspace(-30, 30, 1000)

# Параметры формы
r_base = 1.0      # Исходный радиус волокна
r_bottle = 3.0    # Максимальный радиус "бутылки"
transition_width = 5.0 # Ширина переходной области

# Функция формы бутылки
r = r_base + (r_bottle - r_base) * 0.5 * (
    np.tanh((z + 15) / transition_width) - np.tanh((z - 15) / transition_width)
)

# Радиус сердцевины
r_core = r * 0.1 

# Создаем график
fig, ax = plt.subplots(figsize=(12, 4))

# Рисуем оболочку (светло-голубая)
ax.fill_between(z, r, -r, color='lightskyblue', alpha=0.3, label='Оболочка (Cladding)')
ax.plot(z, r, color='steelblue', linewidth=2)
ax.plot(z, -r, color='steelblue', linewidth=2)

# Рисуем сердцевину (темно-синяя)
ax.fill_between(z, r_core, -r_core, color='midnightblue', alpha=0.8, label='Сердцевина (Core)')

# Оформление
ax.set_aspect('equal') # Чтобы пропорции не искажались
ax.axis('off')         # Убираем оси координат

# --- ИЗМЕНЕНИЯ ЗДЕСЬ ---
# 1. Жестко задаем границы осей X и Y (без стандартных отступов)
ax.set_xlim(z.min(), z.max())
ax.set_ylim(-r.max() * 1.05, r.max() * 1.05) # 1.05 - мизерный запас, чтобы линии оболочки не обрезались

# 2. Убираем внутренние отступы самой фигуры
plt.subplots_adjust(left=0, right=1, bottom=0, top=1)

# Сохраняем картинку, обрезая всё лишнее (bbox_inches='tight') и без отступов (pad_inches=0)
fig_file='bottle_fiber.pdf'
plt.savefig(f'../Presentation/images/{fig_file}', bbox_inches='tight', pad_inches=0)
plt.show() # если нужно посмотреть локально