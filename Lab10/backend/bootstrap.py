"""Создаёт только отсутствующие демонстрационные записи."""
import os
from dotenv import load_dotenv
from app.db import SessionLocal
from app.models import User
from app.core.security import passwords
from app.repositories.catalog import Repo
from app.schemas.auth import Registration
from app.schemas.catalog import BookCreate
from app.services.catalog import change


def seed() -> None:
    load_dotenv()
    with SessionLocal() as db:
        repo = Repo(db)
        for role in ("member", "librarian"):
            key = role.upper()
            if not os.getenv(key+"_EMAIL"):
                continue
            data = Registration(email=os.environ[key+"_EMAIL"], password=os.environ[key+"_PASSWORD"])
            if not repo.user(data.email):
                repo.register(User(email=data.email.lower(), role=role, password_hash=passwords.hash(data.password)))
        if not repo.listing("books", {"page": 1, "size": 1})["total"]:
            for values in [
              {
                "title": "Солярис",
                "author": "Станислав Лем",
                "genre": "Фантастика",
                "year": 1961,
                "edition_year": 2020,
                "isbn": "9780000000123",
                "copies": 2,
                "rating": 4.7
              },
              {
                "title": "Двадцать тысяч лье под водой",
                "author": "Жюль Верн",
                "genre": "Приключения",
                "year": 1870,
                "rating": 5,
                "edition_year": 2024,
                "copies": 2,
                "isbn": "9780000000201"
              },
              {
                "title": "Абай жолы",
                "author": "Мухтар Ауэзов",
                "genre": "История",
                "year": 1942,
                "rating": 4.8,
                "edition_year": 2024,
                "copies": 2,
                "isbn": "9780000000202"
              },
              {
                "title": "Белый Клык",
                "author": "Джек Лондон",
                "genre": "Проза",
                "year": 1906,
                "rating": 4.7,
                "edition_year": 2024,
                "copies": 2,
                "isbn": "9780000000203"
              },
              {
                "title": "Маленький принц",
                "author": "Антуан де Сент-Экзюпери",
                "genre": "Сказка",
                "year": 1943,
                "rating": 4.6,
                "edition_year": 2024,
                "copies": 2,
                "isbn": "9780000000204"
              },
              {
                "title": "Преступление и наказание",
                "author": "Фёдор Достоевский",
                "genre": "Роман",
                "year": 1866,
                "rating": 4.5,
                "edition_year": 2024,
                "copies": 2,
                "isbn": "9780000000205"
              }
            ]:
                change(repo, "books", None, BookCreate(**values))


if __name__ == "__main__":
    seed()
