from datetime import date
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class AuthorCreate(Input):
    name: str = Field(min_length=2, max_length=100, examples=["Жюль Верн"])

    @field_validator("name")
    @classmethod
    def readable(cls, name: str) -> str:
        if not any(c.isalpha() for c in name):
            raise ValueError("Укажите имя автора")
        return name


class AuthorUpdate(AuthorCreate):
    pass


class AuthorRead(AuthorCreate):
    id: int


class BookCreate(Input):
    model_config = ConfigDict(json_schema_extra={"examples": [{"title":"Солярис","author":"Станислав Лем","genre":"Фантастика","year":1961,"edition_year":2020,"isbn":"9780000000123","copies":2,"rating":4.7}]})
    title: str = Field(min_length=2, max_length=160)
    author: str = Field(min_length=2, max_length=100)
    genre: str = Field(min_length=2, max_length=50)
    year: int = Field(ge=1, le=date.today().year)
    edition_year: int = Field(ge=1, le=date.today().year)
    isbn: str = Field(pattern=r"^([0-9]{10}|[0-9]{13})$")
    copies: int = Field(ge=1, le=500)
    rating: float = Field(ge=0, le=5)

    @field_validator("genre")
    @classmethod
    def genres(cls, value: str) -> str:
        if any(len(v.strip()) < 2 for v in value.split(",")):
            raise ValueError("Укажите жанры через запятую")
        return ",".join(v.strip() for v in value.split(","))

    @field_validator("author")
    @classmethod
    def check_author(cls, name: str) -> str:
        return AuthorCreate(name=name).name

    @model_validator(mode="after")
    def chronological(self) -> "BookCreate":
        if self.year > self.edition_year:
            raise ValueError("Проверьте год издания")
        return self


class BookUpdate(Input):
    title: str | None = Field(default=None, min_length=2, max_length=160)
    author: str | None = Field(default=None, min_length=2, max_length=100)
    genre: str | None = Field(default=None, min_length=2, max_length=50)
    year: int | None = Field(default=None, ge=1, le=date.today().year)
    edition_year: int | None = Field(default=None, ge=1, le=date.today().year)
    isbn: str | None = Field(default=None, pattern=r"^([0-9]{10}|[0-9]{13})$")
    copies: int | None = Field(default=None, ge=1, le=500)
    rating: float | None = Field(default=None, ge=0, le=5)

    @model_validator(mode="after")
    def not_empty(self) -> "BookUpdate":
        if not self.model_fields_set or None in self.model_dump(exclude_unset=True).values():
            raise ValueError("Передайте хотя бы одно поле без null")
        return self


class BookRead(BookCreate):
    id: int
    available: int


class Page(BaseModel):
    total: int
    page: int
    size: int


class Books(Page):
    items: list[BookRead]


class Authors(Page):
    items: list[AuthorRead]


class LoanCreate(Input):
    book_id: int = Field(gt=0)
    user_id: int = Field(gt=0)
    days: int = Field(default=14, ge=1, le=30)


class LoanRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    book_id: int
    user_id: int
    issued: date
    due: date
    returned: date | None
