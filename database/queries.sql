-- 1. Фільтрація та сортування (послуги дорожчі за 2000 грн)
SELECT service_id, service_name, category, base_price
FROM services
WHERE base_price > 2000
ORDER BY base_price DESC;

-- 2. Об'єднання таблиць (JOIN)
SELECT
    w.order_id,
    c.first_name || ' ' || c.last_name AS client_name,
    car.brand || ' ' || car.model || ' (' || car.license_plate || ')' AS car,
    s.service_name,
    m.last_name AS mechanic,
    w.status,
    w.total_cost
FROM work_orders w
JOIN cars car ON w.car_id = car.car_id
JOIN clients c ON car.client_id = c.client_id
JOIN mechanics m ON w.mechanic_id = m.mechanic_id
JOIN services s ON w.service_id = s.service_id
ORDER BY w.order_date DESC;

-- 3. Агрегація (GROUP BY + HAVING)
SELECT
    status,
    COUNT(*) AS orders_count,
    SUM(total_cost) AS total_revenue,
    ROUND(AVG(total_cost), 2) AS avg_check
FROM work_orders
GROUP BY status
HAVING COUNT(*) >= 2;

-- 4. Підзапит (замовлення вище середнього чека)
SELECT order_id, car_id, total_cost, status
FROM work_orders
WHERE total_cost > (SELECT AVG(total_cost) FROM work_orders)
ORDER BY total_cost DESC;

-- 5. Статистика по механіках (LEFT JOIN + COALESCE)
SELECT
    m.first_name || ' ' || m.last_name AS mechanic_name,
    m.specialization,
    COUNT(w.order_id) AS orders_count,
    COALESCE(SUM(w.total_cost), 0) AS total_sum
FROM mechanics m
LEFT JOIN work_orders w ON m.mechanic_id = w.mechanic_id
GROUP BY m.mechanic_id, m.first_name, m.last_name, m.specialization
ORDER BY total_sum DESC;
