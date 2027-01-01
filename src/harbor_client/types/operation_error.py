from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class OperationError(BaseModel):
    """OperationError

    :param code: Canonical gRPC status code, including 1 for cancellation.
    :type code: int
    :param message: message
    :type message: str
    """

    code: int = Field(
        description="Canonical gRPC status code, including 1 for cancellation."
    )
    message: str
