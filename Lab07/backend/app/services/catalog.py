from fastapi import HTTPException
from pydantic import BaseModel, ValidationError
from app.repositories.catalog import Repo
from app.schemas.catalog import BookCreate, AuthorCreate


def change(repo: Repo, kind: str, key: int | None, data: BaseModel) -> dict:
    values = data.model_dump(exclude_unset=True)
    if key is not None:
        previous = repo.get(kind, key)
        model = BookCreate if kind == "books" else AuthorCreate
        try:
            values = model.model_validate({**{k: previous[k] for k in model.model_fields}, **values}).model_dump()
        except ValidationError as exc:
            raise HTTPException(422, exc.errors(include_context=False, include_input=False)) from exc
    return repo.save(kind, key, values)
