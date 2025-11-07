def max_pyramid(cylinders):
    # Сортируем радиусы в порядке убывания
    cylinders.sort(reverse=True)

    max_height = 0
    last_radius = float('inf')  # Начнем с бесконечности

    for radius in cylinders:
        if last_radius - radius >= 7:  # Проверяем условие разности радиусов
            max_height += 1
            last_radius = radius  # Переход к следующему цилиндру

    # Для нахождения максимального радиуса на верху пирамиды
    top_radius = last_radius

    return max_height, top_radius


# Чтение входных данных
if __name__ == "__main__":
    with open('26var09.txt') as file:
        N = file.readline()
        cylinders = [int(i) for i in file]

    height, top_radius = max_pyramid(cylinders)
    print(height, top_radius)