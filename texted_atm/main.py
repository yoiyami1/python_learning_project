def greeting():
    print("1. Проверить баланс")
    print("2. Пополнить счет")
    print("3. Снять деньги")
    print("4. Выход")



    

    

balance = 1000


while True:
    greeting()
    choice = int(input("Здраствуйте! Выберите номер необходимой операции: "))
    if choice == 1:
        print (f"Ваш баланс равен {balance}")
    elif choice == 2:
        amount = int(input("Введите сумму, на которую хотите пополнить счет: "))
        if amount > 0:
            balance += amount
            print(f"Операция прошла, на вашем счету: {balance}")
        elif amount < 0:
            print("Пополнить можно только на положительную сумму. Повторите операцию")
        else:
            print("Нужно вести конкретное число, отличное от нуля. Повторите операцию")
    elif choice == 3:
        money = int(input("Введите сумму, которую хотите снять: "))
        if money <= balance:
            if money > 0:
                balance -= money
                print(f"Вы успешно сняли {money}. На васшем счету: {balance}")
            elif money < 0:
                print("Введите сумму без знака "-". Повторите операцию")
            else:
                print("Напишите число, отличное от нуля. Повторите операцию")
        else:
            print("Вы не можете снять больше, чем у вас имеется")
    elif choice == 4:
        print("Досвидания!")
        break
    else:
        print("Такой операции нет, выберите из предложенных")
        
    
 
