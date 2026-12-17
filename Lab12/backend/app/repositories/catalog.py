from fastapi import Depends, HTTPException
from sqlalchemy import select, func, or_
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import IntegrityError
from app.db import get_db
from app.models import Author, Book, Genre, Loan, User

active = (select(func.count(Loan.id)).where(Loan.book_id == Book.id, Loan.returned.is_(None))
          .correlate(Book).scalar_subquery())
books = select(Book, active).options(selectinload(Book.author), selectinload(Book.genres))


def serialize(book: Book, used: int) -> dict:
    return {**{k: getattr(book, k) for k in ("id", "isbn", "title", "copies", "rating", "year", "edition_year")},
            "author": book.author.name, "genre": ", ".join(g.name for g in book.genres),
            "available": book.copies - used}


class Repo:
    def __init__(self, db: Session):
        self.db = db

    def entity(self, model: type, key: int, lock: bool = False) -> object:
        value = self.db.get(model, key, with_for_update=lock, populate_existing=lock)
        if value is None:
            raise HTTPException(404, "Запись не найдена")
        return value

    def get(self, kind: str, key: int) -> dict:
        if kind == "authors":
            return {"id": key, "name": self.entity(Author, key).name}
        row = self.db.execute(books.where(Book.id == key)).first()
        if not row:
            raise HTTPException(404, "Книга не найдена")
        return serialize(*row)

    def listing(self, kind: str, p: dict, q: str = "", genre: str = "",
                available_only: bool = False, sort: str = "title", author_id: int = 0) -> dict:
        if kind == "authors":
            stmt = select(Author).where(Author.name.icontains(q, autoescape=True)).order_by(Author.name)
        else:
            stmt = books.join(Book.author).where(or_(Book.title.icontains(q, autoescape=True),
                                                      Author.name.icontains(q, autoescape=True)))
            if genre:
                stmt = stmt.where(Book.genres.any(func.lower(Genre.name) == genre.lower()))
            if available_only:
                stmt = stmt.where(Book.copies > active)
            if author_id:
                self.entity(Author, author_id)
                stmt = stmt.where(Book.author_id == author_id)
            stmt = stmt.order_by({"year": Book.year.desc(), "title": Book.title,
                                  "rating": Book.rating.desc()}[sort], Book.id)
        total = self.db.scalar(select(func.count()).select_from(stmt.order_by(None).subquery()))
        rows = self.db.execute(stmt.offset((p["page"]-1)*p["size"]).limit(p["size"]))
        items = ([serialize(*r) for r in rows] if kind == "books"
                 else [{"id": a.id, "name": a.name} for a in rows.scalars()])
        return {**p, "items": items, "total": total}

    def commit(self, message: str) -> None:
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise HTTPException(409, message) from exc

    def named(self, model: type, name: str) -> object:
        return self.db.scalar(select(model).where(model.name == name)) or model(name=name)

    def save(self, kind: str, key: int | None, values: dict) -> dict:
        model = Book if kind == "books" else Author
        obj = self.entity(model, key) if key is not None else model()
        with self.db.no_autoflush:
            if model is Book:
                obj.author = self.named(Author, values.pop("author"))
                names = dict.fromkeys(n.strip() for n in values.pop("genre").split(",") if n.strip())
                obj.genres = [self.named(Genre, n) for n in names]
            for k, v in values.items():
                setattr(obj, k, v)
            self.db.add(obj)
        self.commit("ISBN уже существует или конфликт справочника" if model is Book else "Автор уже существует")
        return self.get(kind, obj.id)

    def remove(self, kind: str, key: int) -> None:
        self.db.delete(self.entity(Book if kind == "books" else Author, key))
        self.commit("Запись используется")

    def lock_stock(self, key: int) -> tuple[int, int]:
        book = self.entity(Book, key, True)
        return book.copies, self.db.scalar(select(active).select_from(Book).where(Book.id == key))

    def user(self, email: str) -> User | None:
        return self.db.scalar(select(User).where(User.email == email.lower()))

    def register(self, user: User) -> User:
        self.db.add(user)
        self.commit("E-mail уже зарегистрирован")
        return user

    def loans(self, uid: int | None) -> list[Loan]:
        stmt = select(Loan).order_by(Loan.id.desc())
        if uid is not None:
            stmt = stmt.where(Loan.user_id == uid)
        return list(self.db.scalars(stmt))

    def issue(self, loan: Loan) -> Loan:
        self.entity(User, loan.user_id)
        self.db.add(loan)
        self.commit("Конфликт выдачи")
        return loan


def repository(db: Session = Depends(get_db)) -> Repo:
    return Repo(db)
