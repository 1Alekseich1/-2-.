# Лабораторная работа № 7 · Backend на FastAPI: REST API и CRUD

BookNest · WEB 3210 · lab-7/api

## Ход работы и проверка

В Swagger создайте книгу, повторите ISBN, измените число копий, удалите запись. Проверьте связи с автором. Ожидаемые ответы описаны в docs/api-design.md. Данные очищаются при перезапуске. В backend/openapi.json сохранён статический контракт по объявлениям маршрутов и схемам Pydantic, для экспорта через работающий FastAPI см. docs/api-design.md.

## Запуск

Из backend в Python 3.12 выполните `python -m venv .venv`, активируйте окружение через `.\.venv\Scripts\Activate.ps1` в PowerShell или `source .venv/bin/activate` в Linux. Затем `python -m pip install -r requirements.txt`.


Запустите `python -m uvicorn app.main:app --reload`. Документация — http://127.0.0.1:8000/docs. Линтер — `ruff check .`. Клиент в frontend сохранён с этапа 6, для данной работы используйте Swagger.
