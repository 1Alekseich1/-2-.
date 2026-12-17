from app.core.errors import install, error
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth
import logging
from time import perf_counter
from uuid import uuid4
from collections.abc import Callable
from fastapi import FastAPI, Request, Response
from app.config import settings
from app.routers import catalog, loans

app = FastAPI(title="BookNest", version="1.0")
install(app)
app.add_middleware(CORSMiddleware, allow_origins=settings.origins,
                   allow_methods=["GET", "POST", "PATCH", "DELETE"],
                   allow_headers=["Authorization", "Content-Type"])
app.include_router(auth.router, prefix=settings.prefix)
app.include_router(loans.router, prefix=settings.prefix)
app.include_router(catalog.router, prefix=settings.prefix, tags=["Каталог"])


@app.middleware("http")
async def trace(request: Request, call_next: Callable) -> Response:
    request.state.rid = uuid4().hex
    start = perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        logging.getLogger("uvicorn.error").exception("Request %s failed", request.state.rid)
        response = error(request, 500, "Внутренняя ошибка сервера")
    response.headers["X-Request-ID"] = request.state.rid
    logging.getLogger("uvicorn.error").info("%s %s %s %s %.2f ms", request.state.rid,
        request.method, request.url.path, response.status_code, (perf_counter()-start)*1000)
    return response


@app.get("/health", response_model=dict[str, str], status_code=200)
def health() -> dict[str, str]:
    return {"status": "ok"}
