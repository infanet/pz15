# Задача 1

# Дан массив prices, где prices[i] — цена акции в день i.
# Акцию можно купить один раз и продать один раз.
# Продать можно только после покупки.

# Нужно вернуть максимальную прибыль.
# Если заработать нельзя, вернуть 0.

# Примеры:

# Вход:  [7, 1, 5, 3, 6, 4]
# Выход: 5
# (купили за 1 в день 1, продали за 6 в день 4)

# Вход:  [7, 6, 4, 3, 1]
# Выход: 0
# (цена только падает, сделка невыгодна)

# Вход:  [2, 4, 1]
# Выход: 2
# (минимум 1 стоит после максимума, поэтому ответ не 4 - 1)

# --------------------


def trading_for_profit(deals: list[int]) -> int:
    purchase = deals[0]
    sale = 0

    for deal in deals[1:]:
        if sale < deal:
            sale = deal
            if sale < purchase:
                purchase = sale

    if sale < purchase:
        return 0

    return sale - purchase

if __name__ == '__main__':
    assert trading_for_profit([7, 1, 5, 3, 6, 4]) == 5
    print("Test1: OK")
    assert trading_for_profit([7, 6, 4, 3, 1]) == 0
    print("Test2: OK")
    assert trading_for_profit([2, 4, 1]) == 2
    print("Test3: OK")