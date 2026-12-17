# BookNest API v1
Swagger UI доступен по /docs. В Postman задайте base адресом Uvicorn без завершающего слеша, id берите из ответа POST. Пагинация начинается с 1, размер от 1 до 100. Для поиска GET /api/v1/books?q=Лем&genre=Фантастика&available_only=true&sort=year&page=1&size=12. Вложенный GET /api/v1/authors/{id}/books возвращает ту же структуру.
 
|Проверка|Ожидается|
|---|---|
|POST корректной книги, автор создаётся по имени|201, объект с id|
|Повтор с тем же ISBN|409|
|PATCH copies=0|422|
|GET, PATCH существующей книги|200|
|DELETE существующей книги|204 без тела|
|GET после удаления|404|

Экспорт схемы из каталога backend после установки зависимостей:
```
python -c "from app.main import app; import json; print(json.dumps(app.openapi(),ensure_ascii=True,indent=2))" > openapi.json
```
