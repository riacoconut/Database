from model import Model
from view import View
import re
from datetime import datetime

class Controller:
    def __init__(self):
        self.model = Model()
        self.view = View()

    # ========== ВАЛІДАЦІЯ ==========

    def validate_phone(self, phone):
        """Перевірка номера телефону (формат +380XXXXXXXXX або 0XXXXXXXXX)"""
        phone = phone.strip()
        phone_cleaned = re.sub(r'[\s\-\(\)]', '', phone)
        
        pattern1 = r'^\+380\d{9}$'
        pattern2 = r'^0\d{9}$'
        
        if re.match(pattern1, phone_cleaned) or re.match(pattern2, phone_cleaned):
            return True, phone_cleaned, ""
        return False, phone, "Невірний формат телефону. Використовуйте +380XXXXXXXXX або 0XXXXXXXXX"

    def validate_email(self, email):
        """Перевірка email адреси"""
        email = email.strip()
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if re.match(pattern, email):
            return True, email, ""
        return False, email, "Невірний формат email. Має містити @ та домен"

    def validate_name(self, name):
        """Перевірка імені (мінімум 2 символи)"""
        name = name.strip()
        
        if len(name) < 2:
            return False, name, "Ім'я має містити мінімум 2 символи"
        
        if len(name) > 100:
            return False, name, "Ім'я занадто довге (максимум 100 символів)"
        
        pattern = r'^[a-zA-Zа-яА-ЯіІїЇєЄґҐ\s\'\-]+$'
        if not re.match(pattern, name):
            return False, name, "Ім'я може містити тільки літери, пробіли, апострофи та дефіси"
        
        return True, name, ""

    def validate_address(self, address):
        """Перевірка адреси"""
        address = address.strip()
        
        if len(address) < 5:
            return False, address, "Адреса занадто коротка (мінімум 5 символів)"
        
        if len(address) > 200:
            return False, address, "Адреса занадто довга (максимум 200 символів)"
        
        return True, address, ""

    def validate_vehicle_number(self, vehicle):
        """Перевірка номера транспорту (формат AA1234BB)"""
        vehicle = vehicle.strip().upper()
        pattern = r'^[A-Z]{2}\d{4}[A-Z]{2}$'
        
        if re.match(pattern, vehicle):
            return True, vehicle, ""
        return False, vehicle, "Невірний формат номера. Використовуйте AA1234BB"

    def validate_positive_number(self, value, field_name):
        """Перевірка додатного числа"""
        try:
            num = int(value)
            if num > 0:
                return True, num, ""
            return False, value, f"{field_name} має бути додатним числом"
        except ValueError:
            return False, value, f"{field_name} має бути числом"

    def validate_dimensions(self, dimensions):
        """Перевірка розмірів (формат ДxШxВ, наприклад 30x20x15)"""
        dimensions = dimensions.strip()
        pattern = r'^\d+x\d+x\d+$'
        
        if re.match(pattern, dimensions):
            return True, dimensions, ""
        return False, dimensions, "Невірний формат розмірів. Використовуйте ДxШxВ (наприклад 30x20x15)"

    def validate_status(self, status):
        """Перевірка статусу посилки"""
        valid_statuses = ['Pending', 'In Transit', 'Delivered']
        status = status.strip()
        
        if status in valid_statuses:
            return True, status, ""
        return False, status, f"Невірний статус. Доступні: {', '.join(valid_statuses)}"

    def validate_phone_type(self, phone_type):
        """Перевірка типу телефону"""
        valid_types = ['Mobile', 'Work']
        phone_type = phone_type.strip()
        
        if phone_type in valid_types:
            return True, phone_type, ""
        return False, phone_type, f"Невірний тип. Доступні: {', '.join(valid_types)}"

    def validate_datetime(self, date_str):
        """Перевірка дати та часу (формат YYYY-MM-DD HH:MM:SS)"""
        if not date_str or not date_str.strip():
            return True, None, ""
        
        date_str = date_str.strip()
        try:
            datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
            return True, date_str, ""
        except ValueError:
            return False, date_str, "Невірний формат дати. Використовуйте YYYY-MM-DD HH:MM:SS"

    # ========== ГОЛОВНЕ МЕНЮ ==========

    def main_run(self):
        while True:
            choice = self.main_menu()
            if choice == 1: self.get_run()
            elif choice == 2: self.add_run()
            elif choice == 3: self.update_run()
            elif choice == 4: self.delete_data()
            elif choice == 5: self.generate_run()
            elif choice == 6: break

    def main_menu(self):
        while True:
            self.view.show_message("\n========== ГОЛОВНЕ МЕНЮ ==========")
            self.view.show_message("1. Переглянути дані")
            self.view.show_message("2. Додати дані")
            self.view.show_message("3. Оновити дані")
            self.view.show_message("4. Видалити дані")
            self.view.show_message("5. Згенерувати дані")
            self.view.show_message("6. Вийти")

            try:
                choice = int(self.view.get_input("\nВаш вибір: "))
                if 1 <= choice <= 6:
                    return choice
                else:
                    self.view.show_message("Введіть число від 1 до 6.")
            except:
                self.view.show_message("Невірний ввід. Спробуйте ще раз.")

    # ========== ПЕРЕГЛЯД ==========

    def get_run(self):
        while True:
            show_choice = self.get_menu()
            if show_choice == 1: self.get_customers()
            elif show_choice == 2: self.get_packages()
            elif show_choice == 3: self.get_couriers()
            elif show_choice == 4: self.get_deliveries()
            elif show_choice == 5: self.get_courier_phones()
            elif show_choice == 6: break

    def get_menu(self):
        while True:
            self.view.show_message("\n========== МЕНЮ ПЕРЕГЛЯДУ ==========")
            self.view.show_message("1. Клієнти")
            self.view.show_message("2. Посилки")
            self.view.show_message("3. Кур'єри")
            self.view.show_message("4. Доставки")
            self.view.show_message("5. Телефони кур'єрів")
            self.view.show_message("6. Назад")

            try:
                choice = int(self.view.get_input("\nВаш вибір: "))
                if 1 <= choice <= 6:
                    return choice
            except:
                self.view.show_message("Невірний ввід.")

    def get_customers(self):
        try:
            choice = int(self.view.get_input("\nПошук по:\n1. ID клієнта\n2. Діапазону ID\n3. Імені\n4. Email\n5. Вийти\nВибір: "))
        except:
            self.view.show_message("Невірний ввід.")
            return

        if choice == 1:
            cid = self.view.get_input("Введіть ID клієнта: ")
            order = self.view.get_input("Сортувати по (customer_id/name/email): ")
            results = self.model.get_data_in_range("customer", "customer_id", cid, cid, order)
            self.view.show_customers(results)
        elif choice == 2:
            start = self.view.get_input("ID початку: ")
            end = self.view.get_input("ID кінця: ")
            order = self.view.get_input("Сортувати по (customer_id/name/email): ")
            results = self.model.get_data_in_range("customer", "customer_id", start, end, order)
            self.view.show_customers(results)
        elif choice == 3:
            name = self.view.get_input("Введіть ім'я (або частину): ")
            order = self.view.get_input("Сортувати по (customer_id/name/email): ")
            results = self.model.get_data_by_field_like("customer", "name", name, order)
            self.view.show_customers(results)
        elif choice == 4:
            email = self.view.get_input("Введіть email (або частину): ")
            order = self.view.get_input("Сортувати по (customer_id/name/email): ")
            results = self.model.get_data_by_field_like("customer", "email", email, order)
            self.view.show_customers(results)

    def get_packages(self):
        try:
            choice = int(self.view.get_input("\nПошук по:\n1. Діапазону ID\n2. Статусу\n3. Відправнику\n4. Вийти\nВибір: "))
        except:
            self.view.show_message("Невірний ввід.")
            return

        if choice == 1:
            start = self.view.get_input("ID початку: ")
            end = self.view.get_input("ID кінця: ")
            order = self.view.get_input("Сортувати по (package_id/status/cost/creation_date): ")
            results = self.model.get_data_in_range("package", "package_id", start, end, order)
            self.view.show_packages(results)
        elif choice == 2:
            status = self.view.get_input("Статус (Pending/In Transit/Delivered): ")
            order = self.view.get_input("Сортувати по (package_id/status/cost): ")
            results = self.model.get_data_by_field_like("package", "status", status, order)
            self.view.show_packages(results)
        elif choice == 3:
            sender = self.view.get_input("ID відправника: ")
            order = self.view.get_input("Сортувати по (package_id/creation_date): ")
            results = self.model.get_data_in_range("package", "sender_id", sender, sender, order)
            self.view.show_packages(results)

    def get_couriers(self):
        try:
            choice = int(self.view.get_input("\nПошук по:\n1. ID кур'єра\n2. Діапазону ID\n3. Імені\n4. Вийти\nВибір: "))
        except:
            return

        if choice == 1:
            cid = self.view.get_input("ID кур'єра: ")
            order = self.view.get_input("Сортувати по (courier_id/name): ")
            results = self.model.get_data_in_range("courier", "courier_id", cid, cid, order)
            self.view.show_couriers(results)
        elif choice == 2:
            start = self.view.get_input("ID початку: ")
            end = self.view.get_input("ID кінця: ")
            order = self.view.get_input("Сортувати по (courier_id/name): ")
            results = self.model.get_data_in_range("courier", "courier_id", start, end, order)
            self.view.show_couriers(results)
        elif choice == 3:
            name = self.view.get_input("Ім'я: ")
            order = self.view.get_input("Сортувати по (courier_id/name): ")
            results = self.model.get_data_by_field_like("courier", "name", name, order)
            self.view.show_couriers(results)

    def get_deliveries(self):
        try:
            choice = int(self.view.get_input("\nПошук по:\n1. Діапазону ID\n2. ID посилки\n3. ID кур'єра\n4. Вийти\nВибір: "))
        except:
            return

        if choice == 1:
            start = self.view.get_input("ID початку: ")
            end = self.view.get_input("ID кінця: ")
            order = self.view.get_input("Сортувати по (delivery_id/delivery_date): ")
            results = self.model.get_data_in_range("delivery", "delivery_id", start, end, order)
            self.view.show_deliveries(results)
        elif choice == 2:
            pid = self.view.get_input("ID посилки: ")
            order = self.view.get_input("Сортувати по (delivery_id/delivery_date): ")
            results = self.model.get_data_in_range("delivery", "package_id", pid, pid, order)
            self.view.show_deliveries(results)
        elif choice == 3:
            cid = self.view.get_input("ID кур'єра: ")
            order = self.view.get_input("Сортувати по (delivery_id/delivery_date): ")
            results = self.model.get_data_in_range("delivery", "courier_id", cid, cid, order)
            self.view.show_deliveries(results)

    def get_courier_phones(self):
        try:
            choice = int(self.view.get_input("\nПошук по:\n1. ID телефону\n2. ID кур'єра\n3. Номеру\n4. Вийти\nВибір: "))
        except:
            return

        if choice == 1:
            pid = self.view.get_input("ID телефону: ")
            order = self.view.get_input("Сортувати по (phone_id/courier_id): ")
            results = self.model.get_data_in_range("courier_phone", "phone_id", pid, pid, order)
            self.view.show_courier_phones(results)
        elif choice == 2:
            cid = self.view.get_input("ID кур'єра: ")
            order = self.view.get_input("Сортувати по (phone_id/phone_type): ")
            results = self.model.get_data_in_range("courier_phone", "courier_id", cid, cid, order)
            self.view.show_courier_phones(results)
        elif choice == 3:
            phone = self.view.get_input("Номер телефону (частина): ")
            order = self.view.get_input("Сортувати по (phone_id/courier_id): ")
            results = self.model.get_data_by_field_like("courier_phone", "phone_number", phone, order)
            self.view.show_courier_phones(results)

    # ========== ДОДАВАННЯ ==========

    def add_run(self):
        while True:
            add_choice = self.add_menu()
            if add_choice == 1: self.add_customer()
            elif add_choice == 2: self.add_package()
            elif add_choice == 3: self.add_courier()
            elif add_choice == 4: self.add_delivery()
            elif add_choice == 5: self.add_courier_phone()
            elif add_choice == 6: break

    def add_menu(self):
        while True:
            self.view.show_message("\n========== МЕНЮ ДОДАВАННЯ ==========")
            self.view.show_message("1. Клієнт")
            self.view.show_message("2. Посилка")
            self.view.show_message("3. Кур'єр")
            self.view.show_message("4. Доставка")
            self.view.show_message("5. Телефон кур'єра")
            self.view.show_message("6. Назад")

            try:
                choice = int(self.view.get_input("\nВаш вибір: "))
                if 1 <= choice <= 6:
                    return choice
            except:
                self.view.show_message("Невірний ввід.")

    def add_customer(self):
        try:
            # Ім'я
            name = self.view.get_input("Ім'я та прізвище: ")
            valid, name, error = self.validate_name(name)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Адреса
            address = self.view.get_input("Адреса: ")
            valid, address, error = self.validate_address(address)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Телефон
            phone = self.view.get_input("Телефон: ")
            valid, phone, error = self.validate_phone(phone)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Email
            email = self.view.get_input("Email: ")
            valid, email, error = self.validate_email(email)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.add_customer(name, address, phone, email)
            self.view.show_message("Клієнта додано успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def add_package(self):
        try:
            # ID відправника
            sender_id_str = self.view.get_input("ID відправника: ")
            valid, sender_id, error = self.validate_positive_number(sender_id_str, "ID відправника")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # ID одержувача
            receiver_id_str = self.view.get_input("ID одержувача: ")
            valid, receiver_id, error = self.validate_positive_number(receiver_id_str, "ID одержувача")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Вага
            weight_str = self.view.get_input("Вага (кг): ")
            valid, weight, error = self.validate_positive_number(weight_str, "Вага")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Розміри
            dimensions = self.view.get_input("Розміри (ДxШxВ, наприклад 30x20x15): ")
            valid, dimensions, error = self.validate_dimensions(dimensions)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Опис
            description = self.view.get_input("Опис: ")
            if len(description.strip()) < 3:
                self.view.show_message("Помилка: Опис занадто короткий")
                return
            
            # Вартість
            cost_str = self.view.get_input("Вартість (грн): ")
            valid, cost, error = self.validate_positive_number(cost_str, "Вартість")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Статус
            status = self.view.get_input("Статус (Pending/In Transit/Delivered): ")
            valid, status, error = self.validate_status(status)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.add_package(sender_id, receiver_id, weight, dimensions, description, cost, status)
            self.view.show_message("Посилку додано успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def add_courier(self):
        try:
            # Ім'я
            name = self.view.get_input("Ім'я та прізвище кур'єра: ")
            valid, name, error = self.validate_name(name)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Номер транспорту
            vehicle = self.view.get_input("Номер транспорту (наприклад AA1234BB): ")
            valid, vehicle, error = self.validate_vehicle_number(vehicle)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.add_courier(name, vehicle)
            self.view.show_message("Кур'єра додано успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def add_delivery(self):
        try:
            # ID посилки
            package_id_str = self.view.get_input("ID посилки: ")
            valid, package_id, error = self.validate_positive_number(package_id_str, "ID посилки")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # ID кур'єра
            courier_id_str = self.view.get_input("ID кур'єра: ")
            valid, courier_id, error = self.validate_positive_number(courier_id_str, "ID кур'єра")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Коментар
            comment = self.view.get_input("Коментар: ")
            
            # Дата доставки
            delivery_date = self.view.get_input("Дата доставки (YYYY-MM-DD HH:MM:SS або Enter для NULL): ")
            valid, delivery_date, error = self.validate_datetime(delivery_date)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.add_delivery(package_id, courier_id, comment, delivery_date)
            self.view.show_message("Доставку додано успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def add_courier_phone(self):
        try:
            # ID кур'єра
            courier_id_str = self.view.get_input("ID кур'єра: ")
            valid, courier_id, error = self.validate_positive_number(courier_id_str, "ID кур'єра")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Номер телефону
            phone = self.view.get_input("Номер телефону: ")
            valid, phone, error = self.validate_phone(phone)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Тип телефону
            phone_type = self.view.get_input("Тип (Mobile/Work): ")
            valid, phone_type, error = self.validate_phone_type(phone_type)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.add_courier_phone(courier_id, phone, phone_type)
            self.view.show_message("Телефон додано успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    # ========== ОНОВЛЕННЯ ==========

    def update_run(self):
        while True:
            update_choice = self.update_menu()
            if update_choice == 1: self.update_customer()
            elif update_choice == 2: self.update_package()
            elif update_choice == 3: self.update_courier()
            elif update_choice == 4: self.update_courier_phone()
            elif update_choice == 5: self.update_delivery()
            elif update_choice == 6: break

    def update_menu(self):
        while True:
            self.view.show_message("\n========== МЕНЮ ОНОВЛЕННЯ ==========")
            self.view.show_message("1. Клієнт")
            self.view.show_message("2. Посилка")
            self.view.show_message("3. Кур'єр")
            self.view.show_message("4. Телефон кур'єра")
            self.view.show_message("5. Доставка")
            self.view.show_message("6. Назад")

            try:
                choice = int(self.view.get_input("\nВаш вибір: "))
                if 1 <= choice <= 6:
                    return choice
            except:
                self.view.show_message("Невірний ввід.")

    def update_customer(self):
        try:
            # ID клієнта
            cid_str = self.view.get_input("ID клієнта для оновлення: ")
            valid, cid, error = self.validate_positive_number(cid_str, "ID клієнта")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Нове ім'я
            name = self.view.get_input("Нове ім'я та прізвище: ")
            valid, name, error = self.validate_name(name)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Нова адреса
            address = self.view.get_input("Нова адреса: ")
            valid, address, error = self.validate_address(address)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Новий телефон
            phone = self.view.get_input("Новий телефон: ")
            valid, phone, error = self.validate_phone(phone)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Новий email
            email = self.view.get_input("Новий email: ")
            valid, email, error = self.validate_email(email)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.update_customer(cid, name, address, phone, email)
            self.view.show_message("Клієнта оновлено успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def update_package(self):
        try:
            # ID посилки
            pid_str = self.view.get_input("ID посилки для оновлення: ")
            valid, pid, error = self.validate_positive_number(pid_str, "ID посилки")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Нова вага
            weight_str = self.view.get_input("Нова вага: ")
            valid, weight, error = self.validate_positive_number(weight_str, "Вага")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Нові розміри
            dimensions = self.view.get_input("Нові розміри: ")
            valid, dimensions, error = self.validate_dimensions(dimensions)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Новий опис
            description = self.view.get_input("Новий опис: ")
            if len(description.strip()) < 3:
                self.view.show_message("Помилка: Опис занадто короткий")
                return
            
            # Нова вартість
            cost_str = self.view.get_input("Нова вартість: ")
            valid, cost, error = self.validate_positive_number(cost_str, "Вартість")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Новий статус
            status = self.view.get_input("Новий статус: ")
            valid, status, error = self.validate_status(status)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.update_package(pid, weight, dimensions, description, cost, status)
            self.view.show_message("Посилку оновлено успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def update_courier(self):
        try:
            # ID кур'єра
            cid_str = self.view.get_input("ID кур'єра для оновлення: ")
            valid, cid, error = self.validate_positive_number(cid_str, "ID кур'єра")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Нове ім'я
            name = self.view.get_input("Нове ім'я та прізвище: ")
            valid, name, error = self.validate_name(name)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Новий номер транспорту
            vehicle = self.view.get_input("Новий номер транспорту: ")
            valid, vehicle, error = self.validate_vehicle_number(vehicle)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.update_courier(cid, name, vehicle)
            self.view.show_message("Кур'єра оновлено успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def update_courier_phone(self):
        try:
            # ID телефону
            phone_id_str = self.view.get_input("ID телефону для оновлення: ")
            valid, phone_id, error = self.validate_positive_number(phone_id_str, "ID телефону")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # ID кур'єра
            courier_id_str = self.view.get_input("Новий ID кур'єра: ")
            valid, courier_id, error = self.validate_positive_number(courier_id_str, "ID кур'єра")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Номер телефону
            phone = self.view.get_input("Новий номер телефону: ")
            valid, phone, error = self.validate_phone(phone)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Тип телефону
            phone_type = self.view.get_input("Новий тип (Mobile/Work): ")
            valid, phone_type, error = self.validate_phone_type(phone_type)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.update_courier_phone(phone_id, courier_id, phone, phone_type)
            self.view.show_message("Телефон кур'єра оновлено успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def update_delivery(self):
        try:
            # ID доставки
            delivery_id_str = self.view.get_input("ID доставки для оновлення: ")
            valid, delivery_id, error = self.validate_positive_number(delivery_id_str, "ID доставки")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # ID посилки
            package_id_str = self.view.get_input("Новий ID посилки: ")
            valid, package_id, error = self.validate_positive_number(package_id_str, "ID посилки")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # ID кур'єра
            courier_id_str = self.view.get_input("Новий ID кур'єра: ")
            valid, courier_id, error = self.validate_positive_number(courier_id_str, "ID кур'єра")
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            # Коментар
            comment = self.view.get_input("Новий коментар: ")
            
            # Дата доставки
            delivery_date = self.view.get_input("Нова дата доставки (YYYY-MM-DD HH:MM:SS або Enter для NULL): ")
            valid, delivery_date, error = self.validate_datetime(delivery_date)
            if not valid:
                self.view.show_message(f"Помилка: {error}")
                return
            
            self.model.update_delivery(delivery_id, package_id, courier_id, comment, delivery_date)
            self.view.show_message("Доставку оновлено успішно.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    # ========== ВИДАЛЕННЯ ==========

    def delete_data(self):
        try:
            self.view.show_message("\nДоступні таблиці: customer, package, courier, delivery, courier_phone")
            table = self.view.get_input("Назва таблиці: ")
            field = self.view.get_input("Поле для видалення (наприклад customer_id): ")
            value = self.view.get_input("Значення поля: ")
            
            confirm = self.view.get_input(f"Видалити з {table} де {field}={value}? (yes/no): ")
            if confirm.lower() == 'yes':
                self.model.delete_data(table, field, value)
            else:
                self.view.show_message("Видалення скасовано.")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    # ========== ГЕНЕРАЦІЯ ==========

    def generate_run(self):
        while True:
            gen_choice = self.generate_menu()
            if gen_choice == 1: self.generate_customers()
            elif gen_choice == 2: self.generate_couriers()
            elif gen_choice == 3: self.generate_packages()
            elif gen_choice == 4: self.generate_courier_phones()
            elif gen_choice == 5: self.generate_deliveries()
            elif gen_choice == 6: break

    def generate_menu(self):
        while True:
            self.view.show_message("\n========== МЕНЮ ГЕНЕРАЦІЇ ==========")
            self.view.show_message("1. Клієнти")
            self.view.show_message("2. Кур'єри")
            self.view.show_message("3. Посилки")
            self.view.show_message("4. Телефони кур'єрів")
            self.view.show_message("5. Доставки")
            self.view.show_message("6. Назад")

            try:
                choice = int(self.view.get_input("\nВаш вибір: "))
                if 1 <= choice <= 6:
                    return choice
            except:
                self.view.show_message("Невірний ввід.")

    def generate_customers(self):
        try:
            num = int(self.view.get_input("Кількість клієнтів для генерації: "))
            if num <= 0:
                self.view.show_message("Кількість має бути додатнім числом!")
                return
            self.model.generate_customers(num)
        except ValueError:
            self.view.show_message("Введіть коректне число!")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def generate_couriers(self):
        try:
            num = int(self.view.get_input("Кількість кур'єрів для генерації: "))
            if num <= 0:
                self.view.show_message("Кількість має бути додатнім числом!")
                return
            self.model.generate_couriers(num)
        except ValueError:
            self.view.show_message("Введіть коректне число!")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def generate_packages(self):
        try:
            num = int(self.view.get_input("Кількість посилок для генерації: "))
            if num <= 0:
                self.view.show_message("Кількість має бути додатнім числом!")
                return
            self.model.generate_packages(num)
        except ValueError:
            self.view.show_message("Введіть коректне число!")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def generate_courier_phones(self):
        try:
            num = int(self.view.get_input("Кількість телефонів для генерації: "))
            if num <= 0:
                self.view.show_message("Кількість має бути додатнім числом!")
                return
            self.model.generate_courier_phones(num)
        except ValueError:
            self.view.show_message("Введіть коректне число!")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")

    def generate_deliveries(self):
        try:
            num = int(self.view.get_input("Кількість доставок для генерації: "))
            if num <= 0:
                self.view.show_message("Кількість має бути додатнім числом!")
                return
            self.model.generate_deliveries(num)
        except ValueError:
            self.view.show_message("Введіть коректне число!")
        except Exception as e:
            self.view.show_message(f"Помилка: {str(e)}")