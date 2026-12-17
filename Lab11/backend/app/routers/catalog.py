from app.core.security import require_role
from typing import Literal
from fastapi import APIRouter, Depends
from app.core.paging import paging
from app.repositories.catalog import Repo, repository
from app.schemas.catalog import (BookRead, BookCreate, BookUpdate, Books,
                                 AuthorRead, AuthorCreate, AuthorUpdate, Authors)
from app.services.catalog import change

errors = {404: {"description": "Запись не найдена"}, 409: {"description": "Конфликт данных"},
          422: {"description": "Неверные параметры"}}
router = APIRouter(responses=errors)


@router.get("/authors", response_model=Authors, status_code=200, summary="Список · authors")
def list_authors(q: str = "", p: dict = Depends(paging),
               repo: Repo = Depends(repository)) -> dict:
    return repo.listing("authors", p, q)


@router.get("/authors/{id}", response_model=AuthorRead, status_code=200, summary="Найти автора")
def get_authors(id: int, repo: Repo = Depends(repository)) -> dict:
    return repo.get("authors", id)


@router.post("/authors", dependencies=[Depends(require_role("librarian"))], response_model=AuthorRead, status_code=201, summary="Добавить автора")
def create_authors(data: AuthorCreate, repo: Repo = Depends(repository)) -> dict:
    return change(repo, "authors", None, data)


@router.patch("/authors/{id}", dependencies=[Depends(require_role("librarian"))], response_model=AuthorRead, status_code=200, summary="Изменить автора")
def edit_authors(id: int, data: AuthorUpdate, repo: Repo = Depends(repository)) -> dict:
    return change(repo, "authors", id, data)


@router.delete("/authors/{id}", dependencies=[Depends(require_role("librarian"))], response_model=None, status_code=204, summary="Удалить автора")
def remove_authors(id: int, repo: Repo = Depends(repository)) -> None:
    repo.remove("authors", id)


@router.get("/books", response_model=Books, status_code=200, summary="Список · books")
def list_books(q: str = "", genre: str = "", available_only: bool = False,
               sort: Literal["title", "year", "rating"] = "title", p: dict = Depends(paging),
               repo: Repo = Depends(repository)) -> dict:
    return repo.listing("books", p, q, genre, available_only, sort)


@router.get("/books/{id}", response_model=BookRead, status_code=200, summary="Найти книгу")
def get_books(id: int, repo: Repo = Depends(repository)) -> dict:
    return repo.get("books", id)


@router.post("/books", dependencies=[Depends(require_role("librarian"))], response_model=BookRead, status_code=201, summary="Добавить книгу")
def create_books(data: BookCreate, repo: Repo = Depends(repository)) -> dict:
    return change(repo, "books", None, data)


@router.patch("/books/{id}", dependencies=[Depends(require_role("librarian"))], response_model=BookRead, status_code=200, summary="Изменить книгу")
def edit_books(id: int, data: BookUpdate, repo: Repo = Depends(repository)) -> dict:
    return change(repo, "books", id, data)


@router.delete("/books/{id}", dependencies=[Depends(require_role("librarian"))], response_model=None, status_code=204, summary="Удалить книгу")
def remove_books(id: int, repo: Repo = Depends(repository)) -> None:
    repo.remove("books", id)


@router.get("/authors/{id}/books", response_model=Books, status_code=200, summary="Книги автора")
def author_books(id: int, p: dict = Depends(paging), repo: Repo = Depends(repository)) -> dict:
    return repo.listing("books", p, author_id=id)
