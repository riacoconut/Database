class View:
    def show_message(self, message):
        print(message)

    def get_input(self, input_message):
        return input(input_message)

    def show_customers(self, results):
        if not results:
            print("Дані не знайдено.")
            return
        for r in results:
            print(f"\n{'='*50}")
            print(f"ID клієнта: {r[0]}")
            print(f"Ім'я та прізвище: {r[1]}")
            print(f"Адреса: {r[2]}")
            print(f"Телефон: {r[3]}")
            print(f"Email: {r[4]}")

    def show_packages(self, results):
        if not results:
            print("Дані не знайдено.")
            return
        for r in results:
            print(f"\n{'='*50}")
            print(f"ID посилки: {r[0]}")
            print(f"ID відправника: {r[1]}")
            print(f"ID одержувача: {r[2]}")
            print(f"Вага: {r[3]} кг")
            print(f"Розміри: {r[4]}")
            print(f"Опис: {r[5]}")
            print(f"Вартість: {r[6]} грн")
            print(f"Статус: {r[7]}")
            print(f"Дата створення: {r[8]}")

    def show_couriers(self, results):
        if not results:
            print("Дані не знайдено.")
            return
        for r in results:
            print(f"\n{'='*50}")
            print(f"ID кур'єра: {r[0]}")
            print(f"Ім'я та прізвище: {r[1]}")
            print(f"Номер транспорту: {r[2]}")

    def show_deliveries(self, results):
        if not results:
            print("Дані не знайдено.")
            return
        for r in results:
            print(f"\n{'='*50}")
            print(f"ID доставки: {r[0]}")
            print(f"ID посилки: {r[1]}")
            print(f"ID кур'єра: {r[2]}")
            print(f"Коментар: {r[3]}")
            print(f"Дата доставки: {r[4] if r[4] else 'Не доставлено'}")

    def show_courier_phones(self, results):
        if not results:
            print("Дані не знайдено.")
            return
        for r in results:
            print(f"\n{'='*50}")
            print(f"ID телефону: {r[0]}")
            print(f"ID кур'єра: {r[1]}")
            print(f"Номер: {r[2]}")
            print(f"Тип: {r[3]}")
