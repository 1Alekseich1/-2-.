from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from fastapi.responses import JSONResponse


def error(request: Request, status: int, message: str, details: list | None = None,
          headers: dict | None = None) -> JSONResponse:
    rid = request.state.rid
    return JSONResponse({"code": f"HTTP_{status}", "message": message,
                         "details": details or [], "request_id": rid}, status_code=status,
                         headers={**(headers or {}), "X-Request-ID": rid})


def install(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    async def invalid(request: Request, exc: RequestValidationError) -> JSONResponse:
        issues = [{"loc": x["loc"], "msg": x["msg"]} for x in exc.errors()]
        return error(request, 422, "Проверьте поля", issues)

    @app.exception_handler(HTTPException)
    async def http(request: Request, exc: HTTPException) -> JSONResponse:
        if isinstance(exc.detail, list):
            return error(request, exc.status_code, "Неверные данные", exc.detail)
        return error(request, exc.status_code, str(exc.detail), headers=exc.headers)
