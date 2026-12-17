from collections import defaultdict, deque
from threading import Lock
from time import monotonic
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordRequestForm
from app.models import User
from app.core.security import get_current_user, passwords, resolve, token, dummy
from app.schemas.auth import Access, Tokens, Refresh, UserRead, Registration
from app.repositories.catalog import Repo, repository

router = APIRouter(prefix="/auth")
attempts: dict[str, deque] = defaultdict(deque)
lock = Lock()


def limit(request: Request) -> None:
    now = monotonic()
    with lock:
        queue = attempts[request.client.host if request.client else "local"]
        while queue and queue[0] < now-60:
            queue.popleft()
        if len(queue) >= 20:
            raise HTTPException(429, "Попробуйте через минуту")
        queue.append(now)


@router.post("/register", response_model=UserRead, status_code=201)
def register(data: Registration, repo: Repo = Depends(repository)) -> User:
    return repo.register(User(email=data.email.lower(), role="member",
                              password_hash=passwords.hash(data.password)))


@router.post("/token", response_model=Tokens, status_code=200, dependencies=[Depends(limit)])
def login(form: OAuth2PasswordRequestForm = Depends(), repo: Repo = Depends(repository)) -> dict:
    user = repo.user(form.username)
    valid = passwords.verify(form.password[:72], user.password_hash if user and user.active else dummy)
    if not valid or not user or not user.active or len(form.password.encode()) > 72:
        raise HTTPException(401, "Неверная почта или пароль")
    return {"access_token": token(user), "refresh_token": token(user, "refresh")}


@router.post("/refresh", response_model=Access, status_code=200)
def refresh(data: Refresh, repo: Repo = Depends(repository)) -> dict:
    return {"access_token": token(resolve(data.refresh_token, "refresh", repo))}


@router.get("/me", response_model=UserRead, status_code=200)
def me(user: User = Depends(get_current_user)) -> User:
    return user
