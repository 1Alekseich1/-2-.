# Лабораторная работа № 8 · PostgreSQL, SQLAlchemy и миграции

BookNest · WEB 3210 · lab-8a/schema и lab-8b/orm

## Ход работы и проверка

Проверьте две части по backend/db/README.md. На свежем seed отправьте POST /api/v1/loans с телом {"book_id":1,"user_id":1,"days":14} дважды. У первой книги один экземпляр. При повторе ожидается 409. Блокировка строки книги действует до конца транзакции. В этой версии читатель задаётся явно.

## Запуск

Из backend в Python 3.12 выполните `python -m venv .venv`, активируйте окружение через `.\.venv\Scripts\Activate.ps1` в PowerShell или `source .venv/bin/activate` в Linux. Затем `python -m pip install -r requirements.txt`.

Создайте PostgreSQL 17 базу booknest, скопируйте backend/.env.example в backend/.env. В DATABASE_URL укажите адрес и владельца базы. SQL_ECHO включает журнал SQL. Схема и связи описаны в db/README.md внутри backend. Выполните `alembic upgrade head`, затем загрузите db/seed.sql в ту же БД через psql.

Запустите `python -m uvicorn app.main:app --reload`. Документация — http://127.0.0.1:8000/docs. Линтер — `ruff check .`. Клиент в frontend сохранён с этапа 6, для данной работы используйте Swagger.
