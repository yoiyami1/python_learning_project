number_of_pizzas = int(input('Введите количество пицц: '))
cost = int(input('Введите цену одной пиццы: '))
price = cost * number_of_pizzas
discount = cost * 0.1
if number_of_pizzas > 5:
    final_price = price - discount
print(f'Стоимость без скидки: {price}')
print(f"Размер скидки: {discount}")
print(f"Итоговая стоимость: {final_price}")
