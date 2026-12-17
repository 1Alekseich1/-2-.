# Лабораторная работа № 10 · Full-Stack интеграция и тестирование

BookNest · WEB 3210 · lab-10/integration

## Ход работы и проверка

Зарегистрируйте читателя, выйдите и войдите библиотекарем. Создайте книгу с одним экземпляром, измените год издания. Войдите читателем, возьмите и верните книгу. Повторите выдачу. При ошибке сопоставьте request_id с журналом API. При истечении access клиент один раз обновляет его и повторяет запрос.

## Запуск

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
