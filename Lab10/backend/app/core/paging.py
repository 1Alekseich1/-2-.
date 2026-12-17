from fastapi import Query


def paging(page: int = Query(1, ge=1), size: int = Query(12, ge=1, le=100)) -> dict:
    return {"page": page, "size": size}
