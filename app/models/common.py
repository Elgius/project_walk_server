from typing import Any, Optional
from pydantic import BaseModel


class ErrorDetail(BaseModel):
    message: str
    code: str


class APIResponse(BaseModel):
    success: bool
    data: Optional[Any] = None
    error: Optional[ErrorDetail] = None
