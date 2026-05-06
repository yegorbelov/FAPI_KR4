class AppHTTPException(Exception):
    status_code: int = 500
    code: str = "internal_error"

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class CustomExceptionA(AppHTTPException):
    status_code = 400
    code = "rule_violation"


class CustomExceptionB(AppHTTPException):
    status_code = 404
    code = "resource_missing"
