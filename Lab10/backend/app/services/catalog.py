from datetime import date, timedelta
from app.models import Loan
from fastapi import HTTPException
from pydantic import BaseModel, ValidationError
from app.repositories.catalog import Repo
from app.schemas.catalog import BookCreate, AuthorCreate


def change(repo: Repo, kind: str, key: int | None, data: BaseModel) -> dict:
    values = data.model_dump(exclude_unset=True)
    if key is not None:
        if kind == "books":
            _, used = repo.lock_stock(key)
            if "copies" in values and values["copies"] < used:
                raise HTTPException(409, "Число экземпляров меньше числа выдач")
        previous = repo.get(kind, key)
        model = BookCreate if kind == "books" else AuthorCreate
        try:
            values = model.model_validate({**{k: previous[k] for k in model.model_fields}, **values}).model_dump()
        except ValidationError as exc:
            raise HTTPException(422, exc.errors(include_context=False, include_input=False)) from exc
    return repo.save(kind, key, values)


def borrow(repo: Repo, book_id: int, user_id: int, days: int) -> Loan:
    copies, used = repo.lock_stock(book_id)
    if used >= copies:
        raise HTTPException(409, "Нет свободных экземпляров")
    today = date.today()
    return repo.issue(Loan(book_id=book_id, user_id=user_id, issued=today, due=today+timedelta(days=days)))


def give_back(repo: Repo, key: int) -> Loan:
    loan = repo.entity(Loan, key, True)
    if loan.returned:
        raise HTTPException(409, "Книга уже возвращена")
    loan.returned = date.today()
    repo.commit("Конфликт возврата")
    return loan
