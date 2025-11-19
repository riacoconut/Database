BEGIN;

-- Створення таблиці клієнтів
CREATE TABLE IF NOT EXISTS public.customer
(
    customer_id INTEGER NOT NULL,
    name CHARACTER VARYING(255) NOT NULL,
    address CHARACTER VARYING(500) NOT NULL,
    phone CHARACTER VARYING(20) NOT NULL,
    email CHARACTER VARYING(255) NOT NULL,
    CONSTRAINT customer_pkey PRIMARY KEY (customer_id),
    CONSTRAINT customer_email_unique UNIQUE (email)
);

-- Створення таблиці кур'єрів
CREATE TABLE IF NOT EXISTS public.courier
(
    courier_id INTEGER NOT NULL,
    name CHARACTER VARYING(255) NOT NULL,
    vehicle_number CHARACTER VARYING(50) NOT NULL,
    CONSTRAINT courier_pkey PRIMARY KEY (courier_id)
);

-- Створення таблиці посилок
CREATE TABLE IF NOT EXISTS public.package
(
    package_id INTEGER NOT NULL,
    sender_id INTEGER NOT NULL,
    receiver_id INTEGER NOT NULL,
    weight INTEGER NOT NULL,
    dimensions CHARACTER VARYING(100) NOT NULL,
    description CHARACTER VARYING(255),
    cost INTEGER NOT NULL,
    status CHARACTER VARYING(50) NOT NULL,
    creation_date DATE NOT NULL DEFAULT CURRENT_DATE,
    CONSTRAINT package_pkey PRIMARY KEY (package_id),
    CONSTRAINT package_weight_check CHECK (weight > 0),
    CONSTRAINT package_cost_check CHECK (cost > 0)
);

-- Створення таблиці доставок
CREATE TABLE IF NOT EXISTS public.delivery
(
    delivery_id INTEGER NOT NULL,
    package_id INTEGER NOT NULL,
    courier_id INTEGER NOT NULL,
    comment CHARACTER VARYING(500),
    delivery_date TIMESTAMP WITH TIME ZONE,
    CONSTRAINT delivery_pkey PRIMARY KEY (delivery_id)
);

-- Створення таблиці телефонів кур'єрів
CREATE TABLE IF NOT EXISTS public.courier_phone
(
    phone_id INTEGER NOT NULL,
    courier_id INTEGER NOT NULL,
    phone_number CHARACTER VARYING(20) NOT NULL,
    phone_type CHARACTER VARYING(50) NOT NULL,
    CONSTRAINT courier_phone_pkey PRIMARY KEY (phone_id),
    CONSTRAINT courier_phone_number_unique UNIQUE (phone_number)
);

-- Додавання зовнішніх ключів для таблиці package
ALTER TABLE IF EXISTS public.package
    ADD CONSTRAINT package_sender_fk FOREIGN KEY (sender_id)
    REFERENCES public.customer (customer_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION;

ALTER TABLE IF EXISTS public.package
    ADD CONSTRAINT package_receiver_fk FOREIGN KEY (receiver_id)
    REFERENCES public.customer (customer_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION;

-- Додавання зовнішніх ключів для таблиці delivery
ALTER TABLE IF EXISTS public.delivery
    ADD CONSTRAINT delivery_package_fk FOREIGN KEY (package_id)
    REFERENCES public.package (package_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION;

ALTER TABLE IF EXISTS public.delivery
    ADD CONSTRAINT delivery_courier_fk FOREIGN KEY (courier_id)
    REFERENCES public.courier (courier_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE NO ACTION;

-- Додавання зовнішніх ключів для таблиці courier_phone
ALTER TABLE IF EXISTS public.courier_phone
    ADD CONSTRAINT courier_phone_courier_fk FOREIGN KEY (courier_id)
    REFERENCES public.courier (courier_id) MATCH SIMPLE
    ON UPDATE NO ACTION
    ON DELETE CASCADE;

-- Вставка даних в таблицю customer
INSERT INTO public.customer (customer_id, name, address, phone, email) VALUES
(1, 'Іван Петренко', 'вул. Хрещатик, 1, Київ', '+380501234567', 'ivan.petrenko@example.com'),
(2, 'Марія Коваленко', 'пр. Перемоги, 25, Київ', '+380672345678', 'maria.kovalenko@example.com'),
(3, 'Олексій Сидоренко', 'вул. Соборна, 10, Львів', '+380933456789', 'oleksiy.sydorenko@example.com'),
(4, 'Анна Бондаренко', 'вул. Шевченка, 45, Харків', '+380504567891', 'anna.bondarenko@example.com'),
(5, 'Дмитро Ткаченко', 'вул. Грушевського, 12, Одеса', '+380675678902', 'dmytro.tkachenko@example.com');

-- Вставка даних в таблицю courier
INSERT INTO public.courier (courier_id, name, vehicle_number) VALUES
(1, 'Андрій Мельник', 'AA1234BB'),
(2, 'Віктор Шевченко', 'CC5678DD'),
(3, 'Олена Коваль', 'EE9012FF');

-- Вставка даних в таблицю courier_phone
INSERT INTO public.courier_phone (phone_id, courier_id, phone_number, phone_type) VALUES
(1, 1, '+380504567890', 'Mobile'),
(2, 1, '+380445678901', 'Work'),
(3, 2, '+380675678902', 'Mobile'),
(4, 3, '+380931234567', 'Mobile');

-- Вставка даних в таблицю package
INSERT INTO public.package (package_id, sender_id, receiver_id, weight, dimensions, description, cost, status, creation_date) VALUES
(1, 1, 2, 3, '30x20x15', 'Книги', 150, 'In Transit', '2024-11-10'),
(2, 2, 3, 5, '50x40x30', 'Одяг', 250, 'Pending', '2024-11-15'),
(3, 3, 1, 1, '20x15x10', 'Електроніка', 500, 'Delivered', '2024-11-05'),
(4, 4, 5, 10, '60x50x40', 'Побутова техніка', 800, 'In Transit', '2024-11-12'),
(5, 5, 4, 2, '25x20x15', 'Документи', 100, 'Delivered', '2024-11-08');

-- Вставка даних в таблицю delivery
INSERT INTO public.delivery (delivery_id, package_id, courier_id, comment, delivery_date) VALUES
(1, 1, 1, 'Доставка в процесі', NULL),
(2, 3, 2, 'Успішно доставлено', '2024-11-15 14:30:00+02'),
(3, 4, 1, 'Очікується завтра', NULL),
(4, 5, 3, 'Доставлено вчасно', '2024-11-09 10:15:00+02');

END;