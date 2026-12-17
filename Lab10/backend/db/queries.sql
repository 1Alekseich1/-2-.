-- 1. Свободные экземпляры
SELECT b.id,b.title,b.copies-count(l.id) AS free FROM books b LEFT JOIN loans l ON b.id=l.book_id AND l.returned IS NULL GROUP BY b.id;
-- 2. Просрочка
SELECT email,title,current_date-due AS days FROM loans JOIN users u ON u.id=user_id JOIN books b ON b.id=book_id WHERE returned IS NULL AND due<current_date;
-- 3. Популярные авторы
SELECT a.name,count(*) FROM loans l JOIN books b ON b.id=l.book_id JOIN authors a ON a.id=b.author_id GROUP BY a.id ORDER BY 2 DESC LIMIT 3;
-- 4. Без выдач
SELECT email FROM users u WHERE NOT EXISTS(SELECT 1 FROM loans WHERE user_id=u.id);
-- 5. Жанры
SELECT g.name,count(*),avg(rating) FROM genres g JOIN book_genres bg ON g.id=bg.genre_id JOIN books b ON b.id=bg.book_id GROUP BY g.id;
-- 6. Страница 2
SELECT title FROM books ORDER BY title,id LIMIT 10 OFFSET 10;
-- 7. История
SELECT title,issued,returned FROM loans JOIN books ON books.id=book_id WHERE user_id=1 ORDER BY issued DESC;
-- 8. Средний срок
SELECT avg(returned-issued) FROM loans WHERE returned IS NOT NULL;
-- 9. Несколько жанров
SELECT book_id FROM book_genres GROUP BY book_id HAVING count(*)>1;
-- 10. Лучшая книга каждого автора
SELECT DISTINCT ON(author_id) author_id,title,rating FROM books ORDER BY author_id,rating DESC,id;
-- 11. Нет выдач у книги
SELECT title FROM books b WHERE NOT EXISTS(SELECT 1 FROM loans WHERE book_id=b.id);
-- 12. Выдачи по месяцам
SELECT date_trunc('month',issued),count(*) FROM loans GROUP BY 1 ORDER BY 1;
