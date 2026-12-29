-- 10 типовых SQL-запросов для QA-инженера

-- 1. Проверка, что БД отвечает (healthcheck)
SELECT 1;

-- 2. Поиск дубликатов email в таблице users (GROUP BY + HAVING)
SELECT email, COUNT(*) AS duplicates_count
FROM users
GROUP BY email
HAVING COUNT(*) > 1;

-- 3. Поиск «осиротевших» заказов без существующего пользователя (LEFT JOIN)
SELECT o.id AS order_id, o.user_id, o.status, o.total_amount
FROM orders o
LEFT JOIN users u ON u.id = o.user_id
WHERE u.id IS NULL;

-- 4. Пользователи без единого заказа (LEFT JOIN)
SELECT u.id, u.name, u.email
FROM users u
LEFT JOIN orders o ON o.user_id = u.id
WHERE o.id IS NULL;

-- 5. Сверка суммы заказа с суммой его позиций (поиск расхождений)
SELECT o.id AS order_id,
       o.total_amount,
       COALESCE(SUM(oi.qty * oi.price), 0) AS items_sum
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
GROUP BY o.id, o.total_amount
HAVING o.total_amount <> COALESCE(SUM(oi.qty * oi.price), 0);

-- 6. Количество и сумма заказов по каждому статусу
SELECT status,
       COUNT(*) AS orders_count,
       SUM(total_amount) AS total_sum
FROM orders
GROUP BY status
ORDER BY orders_count DESC;

-- 7. Фильтрация оплаченных заказов за выбранный диапазон дат
SELECT id, user_id, total_amount, created_at
FROM orders
WHERE status = 'paid'
  AND created_at >= '2026-12-20'
  AND created_at < '2026-12-30'
ORDER BY created_at DESC;

-- 8. Общая выручка по каждому пользователю (INNER JOIN)
SELECT u.id, u.name, SUM(o.total_amount) AS paid_total
FROM users u
JOIN orders o ON o.user_id = u.id
WHERE o.status = 'paid'
GROUP BY u.id, u.name
ORDER BY paid_total DESC;

-- 9. Проверка заказов с некорректной суммой (меньше или равно 0)
SELECT id, user_id, total_amount
FROM orders
WHERE total_amount <= 0;

-- 10. Последние 5 созданных записей в orders для быстрой проверки после API-теста
SELECT id, user_id, status, total_amount, created_at
FROM orders
ORDER BY created_at DESC
LIMIT 5;
