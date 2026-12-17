from datetime import date
from sqlalchemy import Column, Table, ForeignKey, CheckConstraint, String, Index
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


book_genres = Table("book_genres", Base.metadata,
    Column("book_id", ForeignKey("books.id", ondelete="CASCADE"), primary_key=True),
    Column("genre_id", ForeignKey("genres.id", ondelete="RESTRICT"), primary_key=True))


class Author(Base):
    __tablename__ = "authors"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)


class Genre(Base):
    __tablename__ = "genres"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)


class Book(Base):
    __tablename__ = "books"
    __table_args__ = (CheckConstraint("copies BETWEEN 1 AND 500"),
                      CheckConstraint("rating BETWEEN 0 AND 5"),
                      CheckConstraint("year > 0 AND edition_year >= year"),
                      CheckConstraint("isbn ~ '^([0-9]{10}|[0-9]{13})$'"),
                      Index("ix_author_year", "author_id", "year"))
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(160))
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id", ondelete="RESTRICT"))
    author: Mapped[Author] = relationship()
    genres: Mapped[list[Genre]] = relationship(secondary=book_genres, order_by=Genre.id)
    isbn: Mapped[str] = mapped_column(String(13), unique=True)
    year: Mapped[int]
    edition_year: Mapped[int]
    copies: Mapped[int]
    rating: Mapped[float]


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    __table_args__ = (CheckConstraint("role IN ('member','librarian')"),)
    role: Mapped[str] = mapped_column(String(12), server_default="member")
    password_hash: Mapped[str] = mapped_column(String(100))
    active: Mapped[bool] = mapped_column(server_default="true")
    email: Mapped[str] = mapped_column(String(254), unique=True)


class Profile(Base):
    __tablename__ = "profiles"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    display_name: Mapped[str] = mapped_column(String(100))


class Loan(Base):
    __tablename__ = "loans"
    __table_args__ = (CheckConstraint("due >= issued"),
                      CheckConstraint("returned IS NULL OR returned >= issued"),
                      Index("ix_book_return", "book_id", "returned"))
    id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id", ondelete="RESTRICT"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"))
    issued: Mapped[date]
    due: Mapped[date]
    returned: Mapped[date | None]
