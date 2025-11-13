-- Отримати всі завдання певного користувача
SELECT * FROM tasks WHERE user_id = 1;

-- Вибрати завдання за певним статусом
SELECT t.*
FROM tasks t
JOIN status s ON s.id = t.status_id
WHERE s.name = 'new';

-- Оновити статус конкретного завдання
UPDATE tasks
SET status_id = (SELECT id FROM status WHERE name='in progress')
WHERE id = 5;

-- Отримати список користувачів, які не мають жодного завдання
SELECT u.*
FROM users u
LEFT JOIN tasks t ON t.user_id = u.id
WHERE t.id IS NULL;

-- Додати нове завдання для конкретного користувача
INSERT INTO tasks (title, description, status_id, user_id)
VALUES ('New task', 'Created from SQL file',
        (SELECT id FROM status WHERE name='new'), 1);

-- Отримати всі завдання, які ще не завершено
SELECT t.*
FROM tasks t
JOIN status s ON s.id = t.status_id
WHERE s.name <> 'completed';

-- Видалити конкретне завдання
DELETE FROM tasks WHERE id = 7;

-- Знайти користувачів з певною електронною поштою
SELECT * FROM users WHERE email ILIKE '%@gmail.com';

-- Оновити ім'я користувача
UPDATE users SET fullname = 'Updated Name' WHERE id = 3;

-- Отримати кількість завдань для кожного статус
SELECT s.name AS status, COUNT(t.id) AS tasks_count
FROM status s
LEFT JOIN tasks t ON t.status_id = s.id
GROUP BY s.name
ORDER BY s.name;

-- Отримати завдання, які призначені користувачам з певною доменною частиною електронної пошти
SELECT t.*
FROM tasks t
JOIN users u ON u.id = t.user_id
WHERE u.email ILIKE '%@example.com';

-- Отримати список завдань, що не мають опису
SELECT * FROM tasks WHERE description IS NULL OR description = '';

-- Вибрати користувачів та їхні завдання, які є у статусі 'in progress'
SELECT u.fullname, t.id AS task_id, t.title
FROM users u
JOIN tasks t ON t.user_id = u.id
JOIN status s ON s.id = t.status_id
WHERE s.name = 'in progress';

--  Отримати користувачів та кількість їхніх завдань
SELECT u.id, u.fullname, COUNT(t.id) AS tasks_count
FROM users u
LEFT JOIN tasks t ON t.user_id = u.id
GROUP BY u.id, u.fullname
ORDER BY tasks_count DESC, u.fullname;
