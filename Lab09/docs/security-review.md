# Проверка безопасности BookNest
Статический анализ исходников. Ссылки даны от корня этапа. Проверка развёртывания и нагрузочные испытания не проводились.

|№|Контроль|Файл и строка|
|---|---|---|
|1|Хеширование bcrypt через passlib|[backend/app/core/security.py:12](../backend/app/core/security.py#L12)|
|2|Локальные секреты исключены из Git, историю проверяют отдельно|[.gitignore:1](../.gitignore#L1)|
|3|Access 20 минут, refresh 7 дней|[backend/app/core/security.py:19](../backend/app/core/security.py#L19)|
|4|В payload только идентификатор, роль, тип и даты|[backend/app/core/security.py:20](../backend/app/core/security.py#L20)|
|5|UserRead не выдаёт хеш|[backend/app/schemas/auth.py:18](../backend/app/schemas/auth.py#L18)|
|6|Чужая выдача скрыта кодом 404|[backend/app/core/security.py:52](../backend/app/core/security.py#L52)|
|7|Изменения каталога доступны библиотекарю|[backend/app/routers/catalog.py:26](../backend/app/routers/catalog.py#L26)|
|8|JSX экранирует строки, HTML напрямую не вставляется|[frontend/src/pages/Catalog.tsx:24](../frontend/src/pages/Catalog.tsx#L24)|
|9|Фильтры ORM с параметрами и экранированием LIKE|[backend/app/repositories/catalog.py:40](../backend/app/repositories/catalog.py#L40)|
|10|CORS ограничен списком из окружения|[backend/app/main.py:12](../backend/app/main.py#L12)|
|11|Единый отказ при неудаче входа|[backend/app/routers/auth.py:38](../backend/app/routers/auth.py#L38)|
|12|Сервер проверяет длину и состав пароля|[backend/app/schemas/auth.py:12](../backend/app/schemas/auth.py#L12)|
|13|Стандартный режим FastAPI без debug, общий обработчик в ЛР 10|[backend/app/main.py:11](../backend/app/main.py#L11)|
|14|HTTPS отложен до ЛР 12, запуск локальный|[backend/.env.example:4](../backend/.env.example#L4)|
|15|Лимит входов действует в пределах процесса, за прокси возможен общий IP|[backend/app/routers/auth.py:22](../backend/app/routers/auth.py#L22)|

Остаточные риски. Токены sessionStorage доступны сценариям страницы при XSS. Выход очищает браузер, ранее выданный refresh живёт до истечения срока. Для публичной эксплуатации нужны отзыв токенов и общий лимитер на доверенном прокси.
