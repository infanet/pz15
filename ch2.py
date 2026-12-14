# Задача 2

# Дан массив numbers, отсортированный по возрастанию, и число target.
# Нужно найти индексы двух разных элементов, сумма которых равна target.

# Гарантируется, что решение ровно одно.
# Дополнительная память должна быть O(1).

# Примеры:

# Вход:  [2, 7, 11, 15], target = 9
# Выход: [0, 1]
# (2 + 7 = 9)

# Вход:  [2, 3, 4], target = 6
# Выход: [0, 2]
# (2 + 4 = 6)

# Вход:  [-1, 0], target = -1
# Выход: [0, 1]
# (-1 + 0 = -1)

# --------------------

def search_elements(array_numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(array_numbers) - 1
    while left < right:
        s = array_numbers[left] + array_numbers[right]
        if s == target:
            break
        if s < target:
            left += 1
        else:
            right -= 1

    return [left, right]

if __name__ == "__main__":
    assert search_elements([2, 7, 11, 15], 9) == [0, 1]
    print("Test1: OK")
    assert search_elements([2, 3, 4], 6) == [0, 2]
    print("Test2: OK")
    assert search_elements([-1, 0], -1) == [0, 1]
    print("Test3: OK")