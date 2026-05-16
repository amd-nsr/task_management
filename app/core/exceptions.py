class AppException(Exception):
    def __init__(self, code: str, message: str, status_code: int):
        self.code = code
        self.message = message
        self.status_code = status_code


class NotFoundException(AppException):
    def __init__(self, message = "Not found"):
        super().__init__(code="NOT_FOUND", message=message, status_code=404)

class NotAllowedException(AppException):
    def __init__(self, message="Not allowed"):
        super().__init__("NOT_ALLOWED", message, 403)


class AuthException(AppException):
    def __init__(self, message="Authentication failed"):
        super().__init__("AUTH_FAILED", message, 401)
