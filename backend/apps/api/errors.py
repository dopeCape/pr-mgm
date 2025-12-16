class GraphQLError(Exception):
    def __init__(self, message, code=None):
        self.message = message
        self.code = code
        super().__init__(self.message)


class ValidationError(GraphQLError):
    def __init__(self, message):
        super().__init__(message, code="VALIDATION_ERROR")


class NotFoundError(GraphQLError):
    def __init__(self, message):
        super().__init__(message, code="NOT_FOUND")


class PermissionError(GraphQLError):
    def __init__(self, message):
        super().__init__(message, code="PERMISSION_DENIED")


class AuthenticationError(GraphQLError):
    def __init__(self, message):
        super().__init__(message, code="AUTHENTICATION_ERROR")
