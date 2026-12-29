-- Учебная схема БД для QA-практики (пользователи, заказы, позиции заказов)

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INT, -- без жёсткого FK для воспроизведения «осиротевших» записей в QA-кейсах
    status VARCHAR(30) NOT NULL,
    total_amount NUMERIC(10, 2) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INT NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    product_name VARCHAR(120) NOT NULL,
    qty INT NOT NULL,
    price NUMERIC(10, 2) NOT NULL
);

-- Тестовые пользователи (включая намеренный дубликат email для проверки качества данных)
INSERT INTO users (name, email, created_at) VALUES
    ('Анна Смирнова', 'anna@example.com', '2026-12-01 10:00:00'),
    ('Иван Петров', 'ivan@example.com', '2026-12-05 12:30:00'),
    ('Анна Дубль', 'anna@example.com', '2026-12-10 09:15:00'),
    ('Мария Козлова', 'maria@example.com', '2026-12-15 16:45:00');

-- Тестовые заказы (включая заказ #5 с несуществующим user_id=999 для поиска «сирот»)
INSERT INTO orders (user_id, status, total_amount, created_at) VALUES
    (1, 'paid', 1500.00, '2026-12-20 11:00:00'),
    (1, 'cancelled', 500.00, '2026-12-21 14:20:00'),
    (2, 'paid', 2300.00, '2026-12-25 18:10:00'),
    (4, 'pending', 800.00, '2026-12-28 08:05:00'),
    (999, 'paid', 1200.00, '2026-12-29 12:00:00');

-- Позиции заказов (в заказе #3 сумма позиций намеренно не сходится с total_amount: 2000 != 2300)
INSERT INTO order_items (order_id, product_name, qty, price) VALUES
    (1, 'Клавиатура', 1, 1500.00),
    (2, 'Мышь', 1, 500.00),
    (3, 'Монитор', 1, 2000.00),
    (4, 'Коврик', 2, 400.00);
