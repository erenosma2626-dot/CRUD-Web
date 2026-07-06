

class NotFoundError(Exception):
    def __init__(self,detail: str):
        self.detail = detail
        

class BadRequestError(Exception):
    def __init__(self, detail: str):
        self.detail = detail


class UnauthorizedError(Exception):
    def __init__(self, detail: str):
        self.detail = detail


class InternalServerError(Exception):
    def __init__(self, detail: str):
        self.detail = detail