from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.exceptions import CustomExceptionA, CustomExceptionB
from app.inmemory_users import router as demo_users_router
from app.routers import products
from app.schemas.errors import ErrorResponse, ValidationErrorItem, ValidationErrorResponse
from app.schemas.user_registration import UserRegistration

app = FastAPI(title="FAPI KR4", version="1.0.0")

app.include_router(products.router)
app.include_router(demo_users_router)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "FAPI KR4 — see /docs"}


@app.exception_handler(CustomExceptionA)
def handle_custom_a(request: Request, exc: CustomExceptionA) -> JSONResponse:
    body = ErrorResponse(code=exc.code, message=exc.message)
    return JSONResponse(status_code=exc.status_code, content=body.model_dump())


@app.exception_handler(CustomExceptionB)
def handle_custom_b(request: Request, exc: CustomExceptionB) -> JSONResponse:
    body = ErrorResponse(code=exc.code, message=exc.message)
    return JSONResponse(status_code=exc.status_code, content=body.model_dump())


@app.exception_handler(RequestValidationError)
def handle_validation_error(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    errors = [
        ValidationErrorItem(loc=tuple(str(x) for x in err.get("loc", ())), msg=err.get("msg", ""), type=err.get("type", ""))
        for err in exc.errors()
    ]
    body = ValidationErrorResponse(
        message="Request validation failed",
        errors=errors,
    )
    return JSONResponse(status_code=422, content=body.model_dump())


@app.get("/examples/rule", tags=["examples"])
def example_rule(ready: bool = False) -> dict[str, str]:
    if not ready:
        raise CustomExceptionA("Not ready to proceed")
    return {"status": "ok"}


@app.get("/examples/resource/{item_id}", tags=["examples"])
def example_resource(item_id: int) -> dict[str, int]:
    if item_id != 42:
        raise CustomExceptionB(f"No item with id={item_id}")
    return {"item_id": item_id}


@app.post("/register", tags=["registration"])
def register_user(user: UserRegistration) -> dict:
    return {
        "username": user.username,
        "age": user.age,
        "email": str(user.email),
        "phone": user.phone,
    }
