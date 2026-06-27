def final_bill():
    print(f"Стоимость заказа составляет: {order_total}")
    print(f"Стоимость доставки составляет: {delivery}")
    print(f"Итоговая сумма к оплате: {order_total + delivery}")

order_total = int(input("Введите стоимость доставки: "))
delivery = 0
if 0 <= order_total < 1000:
    delivery += 300
    final_bill()
elif 1000 <= order_total < 5000:
    delivery += 150
    final_bill()
elif order_total >= 5000:
    delivery += 0
    final_bill()
else:
    print("Заказ не может иметь отрицательную стоимость")