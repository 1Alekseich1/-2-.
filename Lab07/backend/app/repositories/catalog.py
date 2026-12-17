from itertools import count
from threading import RLock
from fastapi import HTTPException

tables: dict[str, dict[int, dict]] = {"books": {}, "authors": {}}
ids = count(1)
lock = RLock()


class Repo:
    def get(self, kind: str, key: int) -> dict:
        if key not in tables[kind]:
            raise HTTPException(404, "Запись не найдена")
        return tables[kind][key].copy()

    def listing(self, kind: str, p: dict, q: str = "", genre: str = "",
                available_only: bool = False, sort: str = "title", author_id: int = 0) -> dict:
        with lock:
            rows = list(tables[kind].values())
            if author_id:
                name = self.get("authors", author_id)["name"]
                rows = [x for x in rows if x["author"] == name]
        if kind == "books":
            rows = [x for x in rows if q.lower() in (x["title"]+" "+x["author"]).lower()
                    and (not genre or genre.lower() == x["genre"].lower())
                    and (not available_only or x["available"])]
            rows.sort(key=lambda x: x[sort], reverse=sort != "title")
        else:
            rows = sorted((x for x in rows if q.lower() in x["name"].lower()), key=lambda x: x["name"])
        first = (p["page"]-1)*p["size"]
        return {**p, "items": rows[first:first+p["size"]], "total": len(rows)}

    def save(self, kind: str, key: int | None, values: dict) -> dict:
        with lock:
            field = "isbn" if kind == "books" else "name"
            if any(x[field] == values[field] and i != key for i, x in tables[kind].items()):
                raise HTTPException(409, "ISBN уже существует" if kind == "books" else "Автор уже существует")
            if kind == "books":
                values["available"] = values["copies"]
                if not any(x["name"] == values["author"] for x in tables["authors"].values()):
                    self.save("authors", None, {"name": values["author"]})
            elif key:
                old = self.get(kind, key)["name"]
                for x in tables["books"].values():
                    if x["author"] == old:
                        x["author"] = values["name"]
            key = key or next(ids)
            tables[kind][key] = dict(values, id=key)
            return self.get(kind, key)

    def remove(self, kind: str, key: int) -> None:
        with lock:
            row = self.get(kind, key)
            if kind == "authors" and any(x["author"] == row["name"] for x in tables["books"].values()):
                raise HTTPException(409, "У автора есть книги")
            del tables[kind][key]


def repository() -> Repo:
    return Repo()
