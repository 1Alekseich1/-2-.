# Лабораторная работа № 11 · Контейнеризация приложения

BookNest · WEB 3210 · lab-11/docker

## Ход работы и проверка

После запуска проверьте docker compose ps, docker compose images и прямую ссылку /books/1. Добавьте книгу, выполните docker compose down и docker compose up -d. Данные должны сохраниться в томе. Не добавляйте -v. Для GitHub Actions поместите содержимое этой папки в корень репозитория.

## Запуск в Docker

В каталоге этой работы выполните `python configure.py` и `docker compose up -d --build --wait`. Первый шаг выполняется один раз. Альтернатива — скопировать .env.example в .env и заполнить пустые значения. Используйте буквенно-цифровой пароль БД. Откройте http://localhost:8080. Тестовые учётные записи заданы в локальном .env. Для остановки используйте `docker compose down`.

POSTGRES_DB, POSTGRES_USER и POSTGRES_PASSWORD задают параметры БД. WEB_PORT задаёт локальный порт. ORIGINS — JSON-массив разрешённых источников. SECRET_KEY — ключ подписи от 32 символов. LIBRARIAN_EMAIL и LIBRARIAN_PASSWORD задают библиотекаря, MEMBER_EMAIL и MEMBER_PASSWORD — читателя. Генератор не перезаписывает существующую конфигурацию. Данные демонстрации создаются при первом старте.

## Разработка без Docker

Из backend в Python 3.12 выполните `python -m venv .venv`, активируйте окружение через `.\.venv\Scripts\Activate.ps1` в PowerShell или `source .venv/bin/activate` в Linux. Затем `python -m pip install -r requirements.txt`.

Создайте PostgreSQL 17 базу booknest, скопируйте backend/.env.example в backend/.env. В DATABASE_URL укажите адрес и владельца базы. SQL_ECHO включает журнал SQL. Схема и связи описаны в db/README.md внутри backend. Заполните SECRET_KEY случайной строкой от 32 символов и задайте два разных пароля с буквами и цифрами длиной 8–72 байта. Задайте ORIGINS в формате JSON. Выполните `alembic upgrade head`, затем `python bootstrap.py`.

Запустите `python -m uvicorn app.main:app --reload`. Документация — http://127.0.0.1:8000/docs. Линтер — `ruff check .`. Для авторизации в Swagger поле username содержит e-mail. В новом терминале перейдите в frontend, скопируйте .env.example в .env. API_TARGET задаёт адрес Uvicorn, DEV_PORT — порт Vite. Установите Node.js 22. Из папки с package.json выполните `npm install`, затем `npm run dev`. Перейдите по адресу Vite. Для проверки используйте `npm run lint` и `npm run build`.

## Тесты

Создайте отдельную пустую БД booknest_test с тем же владельцем. В backend/.env укажите TEST_DATABASE_URL с окончанием _test. Из backend в PowerShell выполните:

```powershell
$env:DATABASE_URL = (Get-Content .env | Where-Object { $_ -match '^TEST_DATABASE_URL=' }) -replace '^TEST_DATABASE_URL=', ''
alembic upgrade head
Remove-Item Env:DATABASE_URL
python -m pytest -q
python -m pytest -q
```

В Linux используйте `DATABASE_URL="$(sed -n 's/^TEST_DATABASE_URL=//p' .env)" alembic upgrade head`, затем `python -m pytest -q`. В frontend после установки пакетов выполните `npm test`. Каждая серверная проверка работает в отдельной транзакции.
