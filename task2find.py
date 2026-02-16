list_a = [2,3,55,1,223,45,32,11,2,7,8,2,10]


def find_max(list):
    """Рекурсивный поиск максимального значения в списке"""
    if not list:
        return None  # Если список пуст

    if len(list) == 1:  # Базовый случай - список из 1 элемента
        return list[0]
    # Деление по пополам
    mid = len(list) // 2
    left_list = list[:mid]
    right_list = list[mid:]
    # рекурсивно ищем максимум и там и там
    max_value_left = find_max(left_list)
    max_value_right = find_max(right_list)
    # Сравниваем результаты, наибольшее будет максимальным
    if max_value_left > max_value_right:
        return max_value_left
    else:
        return max_value_right


print(find_max(list_a))
