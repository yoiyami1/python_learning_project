summ = int(input('Введите сумму кредита: '))
rate = int(input('Введите процентную ставку в год: '))
term = int(input('Введите срок в годах: '))
percent = summ * rate * term / 100
result = summ + percent
print(f"Итоговая сумма: {result}, Проценты: {percent}")