from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from secrets import token_hex
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from app.config import settings
from app.repositories.catalog import Repo, repository
from app.models import Loan, User

passwords = CryptContext(schemes=["bcrypt"])
dummy = passwords.hash(token_hex(20))
bearer = OAuth2PasswordBearer(tokenUrl=settings.prefix+"/auth/token")


def token(user: User, kind: str = "access") -> str:
    now = datetime.now(timezone.utc)
    ttl = timedelta(minutes=20) if kind == "access" else timedelta(days=7)
    return jwt.encode({"sub": str(user.id), "role": user.role, "type": kind,
                       "iat": now, "exp": now+ttl}, settings.secret_key, algorithm="HS256")


def resolve(raw: str, kind: str, repo: Repo) -> User:
    try:
        data = jwt.decode(raw, settings.secret_key, algorithms=["HS256"],
                          options={"require": ["exp", "sub", "iat", "type", "role"]})
        if data["type"] != kind:
            raise ValueError
        user = repo.entity(User, int(data["sub"]))
        if not user.active:
            raise ValueError
        return user
    except (jwt.InvalidTokenError, ValueError, HTTPException) as exc:
        raise HTTPException(401, "Войдите снова", headers={"WWW-Authenticate": "Bearer"}) from exc


def get_current_user(raw: str = Depends(bearer), repo: Repo = Depends(repository)) -> User:
    return resolve(raw, "access", repo)


def require_role(role: str) -> Callable:
    def check(user: User = Depends(get_current_user)) -> User:
        if user.role != role:
            raise HTTPException(403, "Недостаточно прав")
        return user
    return check


def owned(id: int, user: User = Depends(get_current_user), repo: Repo = Depends(repository)) -> Loan:
    loan = repo.entity(Loan, id)
    if user.role != "librarian" and user.id != loan.user_id:
        raise HTTPException(404, "Запись не найдена")
    return loan
