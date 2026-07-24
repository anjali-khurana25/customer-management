class ApplicationError(Exception):
    pass

class ValidationError(ApplicationError):
    pass

class DatabaseError(ApplicationError):
    pass