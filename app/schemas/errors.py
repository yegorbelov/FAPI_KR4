from pydantic import BaseModel, ConfigDict


class ErrorResponse(BaseModel):
    model_config = ConfigDict(json_schema_extra={"example": {"code": "rule_violation", "message": "Bad request"}})

    code: str
    message: str


class ValidationErrorItem(BaseModel):
    loc: tuple[str | int, ...]
    msg: str
    type: str


class ValidationErrorResponse(BaseModel):
    code: str = "validation_error"
    message: str
    errors: list[ValidationErrorItem]
