-- В psql с autocommit. Ожидаемые SQLSTATE указаны справа.
INSERT INTO users(email) SELECT email FROM users LIMIT 1; -- 23505
INSERT INTO loans(book_id,user_id,issued,due) VALUES (-1,1,current_date,current_date); -- 23503
INSERT INTO loans(book_id,user_id,issued,due) VALUES (1,1,current_date,current_date-1); -- 23514
