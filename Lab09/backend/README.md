# Лабораторная работа № 9 · Аутентификация и авторизация на JWT

BookNest · WEB 3210 · lab-9/auth

## Ход работы и проверка

Войдите под читателем и библиотекарем. У читателя нет ссылки создания книги. Проверьте отказ 403 через API и 404 для чужой выдачи. Пользователь определяется по подписанному токену, роль проверяется по БД. Матрица и разбор находятся в docs/permissions.md и docs/security-review.md.

## Запуск

Из backend в Python 3.12 выполните `python -m venv .venv`, активируйте окружение через `.\.venv\Scripts\Activate.ps1` в PowerShell или `source .venv/bin/activate` в Linux. Затем `python -m pip install -r requirements.txt`.

Создайте PostgreSQL 17 базу booknest, скопируйте backend/.env.example в backend/.env. В DATABASE_URL укажите адрес и владельца базы. SQL_ECHO включает журнал SQL. Схема и связи описаны в db/README.md внутри backend. Заполните SECRET_KEY случайной строкой от 32 символов и задайте два разных пароля с буквами и цифрами длиной 8–72 байта. Задайте ORIGINS в формате JSON. Выполните `alembic upgrade head`, затем `python bootstrap.py`.

Запустите `python -m uvicorn app.main:app --reload`. Документация — http://127.0.0.1:8000/docs. Линтер — `ruff check .`. Для авторизации в Swagger поле username содержит e-mail. В новом терминале перейдите в frontend, скопируйте .env.example в .env. API_TARGET задаёт адрес Uvicorn, DEV_PORT — порт Vite. Установите Node.js 22. Из папки с package.json выполните `npm install`, затем `npm run dev`. Перейдите по адресу Vite. Для проверки используйте `npm run lint` и `npm run build`.
