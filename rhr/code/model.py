import psycopg2
from psycopg2 import Error
import time
from functools import wraps

def timeit(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = (time.time() - start) * 1000
        print(f"\nFunction '{func.__name__}' executed in {elapsed:.4f} ms\n")
        return result
    return wrapper

class Model:
    def __init__(self):
        self.conn = psycopg2.connect(
            dbname='courier_services',
            user='postgres',
            password='qwerty16',
            host='localhost',
            port=5432
        )
        self.conn.autocommit = False

    # ========== ПЕРЕГЛЯД ==========

    @timeit
    def get_data_in_range(self, table_name, id_field, id_start, id_end, order_field):
        c = self.conn.cursor()
        try:
            query = f'SELECT * FROM "{table_name}" WHERE {id_field} BETWEEN %s AND %s ORDER BY {order_field}'
            c.execute(query, (id_start, id_end))
            result = c.fetchall()
            print(f"\n{len(result)} rows fetched\n")
            return result
        except Error as e:
            print(f"An error occurred: {e}")
            self.conn.rollback()
            return None
        finally:
            c.close()

    @timeit
    def get_data_by_field_like(self, table_name, req_field, search_req, order_field):
        c = self.conn.cursor()
        try:
            query = f'SELECT * FROM "{table_name}" WHERE {req_field} LIKE %s ORDER BY {order_field}'
            c.execute(query, (f'%{search_req}%',))
            result = c.fetchall()
            print(f"\n{len(result)} rows fetched\n")
            return result
        except Error as e:
            print(f"An error occurred: {e}")
            self.conn.rollback()
            return None
        finally:
            c.close()

    # ========== ДОДАВАННЯ ==========

    @timeit
    def add_customer(self, name, address, phone, email):
        c = self.conn.cursor()
        try:
            c.execute("SELECT MAX(customer_id) FROM customer")
            latest_id = c.fetchone()[0] or 0
            c.execute('INSERT INTO customer (customer_id, name, address, phone, email) VALUES (%s, %s, %s, %s, %s)',
                     (latest_id + 1, name, address, phone, email))
            self.conn.commit()
            print(f"\n1 customer added.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    @timeit
    def add_courier(self, name, vehicle_number):
        c = self.conn.cursor()
        try:
            c.execute("SELECT MAX(courier_id) FROM courier")
            latest_id = c.fetchone()[0] or 0
            c.execute('INSERT INTO courier (courier_id, name, vehicle_number) VALUES (%s, %s, %s)',
                     (latest_id + 1, name, vehicle_number))
            self.conn.commit()
            print(f"\n1 courier added.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    @timeit
    def add_package(self, sender_id, receiver_id, weight, dimensions, description, cost, status):
        c = self.conn.cursor()
        try:
            c.execute("SELECT MAX(package_id) FROM package")
            latest_id = c.fetchone()[0] or 0
            c.execute('INSERT INTO package (package_id, sender_id, receiver_id, weight, dimensions, description, cost, status, creation_date) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, CURRENT_DATE)',
                     (latest_id + 1, sender_id, receiver_id, weight, dimensions, description, cost, status))
            self.conn.commit()
            print(f"\n1 package added.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    @timeit
    def add_delivery(self, package_id, courier_id, comment, delivery_date):
        c = self.conn.cursor()
        try:
            c.execute("SELECT MAX(delivery_id) FROM delivery")
            latest_id = c.fetchone()[0] or 0
            if delivery_date:
                c.execute('INSERT INTO delivery (delivery_id, package_id, courier_id, comment, delivery_date) VALUES (%s, %s, %s, %s, %s)',
                         (latest_id + 1, package_id, courier_id, comment, delivery_date))
            else:
                c.execute('INSERT INTO delivery (delivery_id, package_id, courier_id, comment, delivery_date) VALUES (%s, %s, %s, %s, NULL)',
                         (latest_id + 1, package_id, courier_id, comment))
            self.conn.commit()
            print(f"\n1 delivery added.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    @timeit
    def add_courier_phone(self, courier_id, phone_number, phone_type):
        c = self.conn.cursor()
        try:
            c.execute("SELECT MAX(phone_id) FROM courier_phone")
            latest_id = c.fetchone()[0] or 0
            c.execute('INSERT INTO courier_phone (phone_id, courier_id, phone_number, phone_type) VALUES (%s, %s, %s, %s)',
                     (latest_id + 1, courier_id, phone_number, phone_type))
            self.conn.commit()
            print(f"\n1 courier phone added.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    # ========== ОНОВЛЕННЯ ==========

    @timeit
    def update_customer(self, customer_id, name, address, phone, email):
        c = self.conn.cursor()
        try:
            c.execute('UPDATE customer SET name=%s, address=%s, phone=%s, email=%s WHERE customer_id=%s',
                     (name, address, phone, email, customer_id))
            self.conn.commit()
            print(f"\n{c.rowcount} rows updated.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    @timeit
    def update_package(self, package_id, weight, dimensions, description, cost, status):
        c = self.conn.cursor()
        try:
            c.execute('UPDATE package SET weight=%s, dimensions=%s, description=%s, cost=%s, status=%s WHERE package_id=%s',
                     (weight, dimensions, description, cost, status, package_id))
            self.conn.commit()
            print(f"\n{c.rowcount} rows updated.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    @timeit
    def update_courier(self, courier_id, name, vehicle_number):
        c = self.conn.cursor()
        try:
            c.execute('UPDATE courier SET name=%s, vehicle_number=%s WHERE courier_id=%s',
                     (name, vehicle_number, courier_id))
            self.conn.commit()
            print(f"\n{c.rowcount} rows updated.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    @timeit
    def update_courier_phone(self, phone_id, courier_id, phone_number, phone_type):
        c = self.conn.cursor()
        try:
            c.execute('UPDATE courier_phone SET courier_id=%s, phone_number=%s, phone_type=%s WHERE phone_id=%s',
                     (courier_id, phone_number, phone_type, phone_id))
            self.conn.commit()
            print(f"\n{c.rowcount} rows updated.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    @timeit
    def update_delivery(self, delivery_id, package_id, courier_id, comment, delivery_date):
        c = self.conn.cursor()
        try:
            if delivery_date:
                c.execute('UPDATE delivery SET package_id=%s, courier_id=%s, comment=%s, delivery_date=%s WHERE delivery_id=%s',
                         (package_id, courier_id, comment, delivery_date, delivery_id))
            else:
                c.execute('UPDATE delivery SET package_id=%s, courier_id=%s, comment=%s, delivery_date=NULL WHERE delivery_id=%s',
                         (package_id, courier_id, comment, delivery_id))
            self.conn.commit()
            print(f"\n{c.rowcount} rows updated.\n")
        except Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")
        finally:
            c.close()

    # ========== ВИДАЛЕННЯ ==========

    @timeit
    def delete_data(self, table_name, field, value):
        c = self.conn.cursor()
        try:
            # Спочатку перевіряємо, чи існує запис
            check_query = f'SELECT COUNT(*) FROM "{table_name}" WHERE {field} = %s'
            c.execute(check_query, (value,))
            count = c.fetchone()[0]
            
            if count == 0:
                print(f"\nПомилка: Запис з {field}={value} не знайдено в таблиці {table_name}!")
                return False
            
            # Якщо запис існує, видаляємо його
            delete_query = f'DELETE FROM "{table_name}" WHERE {field} = %s'
            c.execute(delete_query, (value,))
            self.conn.commit()
            print(f"\n{c.rowcount} запис(ів) успішно видалено!")
            return True
            
        except Error as e:
            print(f"\nПомилка при видаленні: {e}")
            self.conn.rollback()
            return False
        finally:
            c.close()

    # ========== ГЕНЕРАЦІЯ ==========

    def generate_customers(self, num_customers):
        try:
            query = "SELECT MAX(customer_id) FROM customer"
            max_id = self.fetch_query(query)
            max_id = max_id[0][0] if max_id[0][0] else 0

            query = f"""
                WITH generated_customers AS (
                    SELECT 
                        (ROW_NUMBER() OVER () + {max_id}) AS customer_id,
                        'Customer_' || (FLOOR(RANDOM() * 100000)) AS name,
                        'Address_' || (FLOOR(RANDOM() * 10000)) AS address,
                        '+38050' || LPAD(CAST(FLOOR(RANDOM() * 10000000) AS TEXT), 7, '0') AS phone,
                        'customer' || (ROW_NUMBER() OVER () + {max_id}) || '_' || FLOOR(RANDOM() * 100000) || '@mail.com' AS email
                    FROM generate_series(1, {num_customers})
                )
                INSERT INTO customer (customer_id, name, address, phone, email)
                SELECT customer_id, name, address, phone, email
                FROM generated_customers
            """
            self.execute_query(query)
            print(f"{num_customers} customers generated successfully.")
        except Exception as e:
            print(f"Error generating customers: {str(e)}")

    def generate_couriers(self, num_couriers):
        try:
            query = "SELECT MAX(courier_id) FROM courier"
            max_id = self.fetch_query(query)
            max_id = max_id[0][0] if max_id[0][0] else 0

            query = f"""
                WITH generated_couriers AS (
                    SELECT 
                        (ROW_NUMBER() OVER () + {max_id}) AS courier_id,
                        'Courier_' || (FLOOR(RANDOM() * 1000)) AS name,
                        'AA' || LPAD(CAST(FLOOR(RANDOM() * 10000) AS TEXT), 4, '0') || 'BB' AS vehicle_number
                    FROM generate_series(1, {num_couriers})
                )
                INSERT INTO courier (courier_id, name, vehicle_number)
                SELECT courier_id, name, vehicle_number
                FROM generated_couriers
            """
            self.execute_query(query)
            print(f"{num_couriers} couriers generated successfully.")
        except Exception as e:
            print(f"Error generating couriers: {str(e)}")

    def generate_packages(self, num_packages):
        try:
            query = "SELECT MAX(package_id) FROM package"
            max_package_id = self.fetch_query(query)
            max_package_id = max_package_id[0][0] if max_package_id[0][0] else 0

            query = "SELECT MAX(customer_id) FROM customer"
            max_customer_id = self.fetch_query(query)
            max_customer_id = max_customer_id[0][0] if max_customer_id[0][0] else 0

            if max_customer_id == 0:
                print("Error: No customers in database. Generate customers first.")
                return

            query = f"""
                WITH generated_packages AS (
                    SELECT 
                        (ROW_NUMBER() OVER () + {max_package_id}) AS package_id,
                        (FLOOR(RANDOM() * {max_customer_id}) + 1) AS sender_id,
                        (FLOOR(RANDOM() * {max_customer_id}) + 1) AS receiver_id,
                        (FLOOR(RANDOM() * 20) + 1) AS weight,
                        (FLOOR(RANDOM() * 50) + 10) || 'x' || (FLOOR(RANDOM() * 50) + 10) || 'x' || (FLOOR(RANDOM() * 30) + 5) AS dimensions,
                        'Package description ' || FLOOR(RANDOM() * 100) AS description,
                        (FLOOR(RANDOM() * 500) + 100) AS cost,
                        CASE WHEN RANDOM() < 0.33 THEN 'Pending' WHEN RANDOM() < 0.66 THEN 'In Transit' ELSE 'Delivered' END AS status,
                        CURRENT_DATE - (INTERVAL '1 day' * FLOOR(RANDOM() * 30)) AS creation_date
                    FROM generate_series(1, {num_packages})
                )
                INSERT INTO package (package_id, sender_id, receiver_id, weight, dimensions, description, cost, status, creation_date)
                SELECT package_id, sender_id, receiver_id, weight, dimensions, description, cost, status, creation_date
                FROM generated_packages
            """
            self.execute_query(query)
            print(f"{num_packages} packages generated successfully.")
        except Exception as e:
            print(f"Error generating packages: {str(e)}")

    def generate_courier_phones(self, num_phones):
        try:
            query = "SELECT MAX(phone_id) FROM courier_phone"
            max_phone_id = self.fetch_query(query)
            max_phone_id = max_phone_id[0][0] if max_phone_id[0][0] else 0

            query = "SELECT MAX(courier_id) FROM courier"
            max_courier_id = self.fetch_query(query)
            max_courier_id = max_courier_id[0][0] if max_courier_id[0][0] else 0

            if max_courier_id == 0:
                print("Error: No couriers in database. Generate couriers first.")
                return

            query = f"""
                WITH generated_phones AS (
                    SELECT 
                        (ROW_NUMBER() OVER () + {max_phone_id}) AS phone_id,
                        (FLOOR(RANDOM() * {max_courier_id}) + 1) AS courier_id,
                        '+38050' || LPAD(CAST((ROW_NUMBER() OVER () + {max_phone_id} + FLOOR(RANDOM() * 1000000)) AS TEXT), 7, '0') AS phone_number,
                        CASE WHEN RANDOM() < 0.5 THEN 'Mobile' ELSE 'Work' END AS phone_type
                    FROM generate_series(1, {num_phones})
                )
                INSERT INTO courier_phone (phone_id, courier_id, phone_number, phone_type)
                SELECT phone_id, courier_id, phone_number, phone_type
                FROM generated_phones
            """
            self.execute_query(query)
            print(f"{num_phones} courier phones generated successfully.")
        except Exception as e:
            print(f"Error generating courier phones: {str(e)}")

    def generate_deliveries(self, num_deliveries):
        try:
            query = "SELECT MAX(delivery_id) FROM delivery"
            max_delivery_id = self.fetch_query(query)
            max_delivery_id = max_delivery_id[0][0] if max_delivery_id[0][0] else 0

            query = "SELECT MAX(package_id) FROM package"
            max_package_id = self.fetch_query(query)
            max_package_id = max_package_id[0][0] if max_package_id[0][0] else 0

            query = "SELECT MAX(courier_id) FROM courier"
            max_courier_id = self.fetch_query(query)
            max_courier_id = max_courier_id[0][0] if max_courier_id[0][0] else 0

            if max_package_id == 0:
                print("Error: No packages in database. Generate packages first.")
                return

            if max_courier_id == 0:
                print("Error: No couriers in database. Generate couriers first.")
                return

            query = f"""
                WITH generated_deliveries AS (
                    SELECT 
                        (ROW_NUMBER() OVER () + {max_delivery_id}) AS delivery_id,
                        (FLOOR(RANDOM() * {max_package_id}) + 1) AS package_id,
                        (FLOOR(RANDOM() * {max_courier_id}) + 1) AS courier_id,
                        'Delivery comment ' || FLOOR(RANDOM() * 100) AS comment,
                        CASE 
                            WHEN RANDOM() < 0.7 THEN CURRENT_TIMESTAMP - (INTERVAL '1 day' * FLOOR(RANDOM() * 30))
                            ELSE NULL 
                        END AS delivery_date
                    FROM generate_series(1, {num_deliveries})
                )
                INSERT INTO delivery (delivery_id, package_id, courier_id, comment, delivery_date)
                SELECT delivery_id, package_id, courier_id, comment, delivery_date
                FROM generated_deliveries
            """
            self.execute_query(query)
            print(f"{num_deliveries} deliveries generated successfully.")
        except Exception as e:
            print(f"Error generating deliveries: {str(e)}")

    def fetch_query(self, query):
        c = self.conn.cursor()
        try:
            c.execute(query)
            result = c.fetchall()
            return result
        except Exception as e:
            print(f"Error fetching data: {str(e)}")
            self.conn.rollback()
            return []
        finally:
            c.close()

    def execute_query(self, query):
        c = self.conn.cursor()
        try:
            c.execute(query)
            self.conn.commit()
        except Exception as e:
            print(f"Error executing query: {str(e)}")
            self.conn.rollback()
        finally:
            c.close()