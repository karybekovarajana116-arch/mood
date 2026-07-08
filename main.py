mood_list = []

while True:
    print("\n=== ТРЕКЕР НАСТРОЕНИЯ ===")
    print("1. Добавить настроение")
    print("2. Показать все")
    print("3. Статистика")
    print("0. Выход")

    choice = input("Ваш выбор: ")

    if choice == "1":
        moody = input("Введите свое настроение: ").lower()

        if moody.replace(" ", "").isalpha():
            mood_list.append(moody)
            print("Настроение сохранено!")
        else:
            print("Ошибка! Введите настроение словами.")

    elif choice == "2":
        if len(mood_list) == 0:
            print("Настроений пока нет.")
        else:
            print("\nВсе настроения:")
            for mood in mood_list:
                print(mood)

    elif choice == "3":
        good = 0
        bad = 0
        normal = 0
        other = 0

        for mood in mood_list:
            if mood == "хорошее":
                good += 1
            elif mood == "плохое":
                bad += 1
            elif mood == "норм":
                normal += 1
            else:
                other += 1

        print("\nСтатистика:")
        print("Хорошее:", good)
        print("Плохое:", bad)
        print("Норм:", normal)
        print("Другое:", other)

    elif choice == "0":
        print("До свидания!")
        break

    else:
        print("Ошибка! Выберите только 1, 2, 3 или 0.")