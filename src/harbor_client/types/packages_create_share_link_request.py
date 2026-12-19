from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class PackagesCreateShareLinkRequest(BaseModel):
    """PackagesCreateShareLinkRequest

    :param name: name
    :type name: str
    :param password: password
    :type password: str
    :param expires_in_days: expires_in_days, defaults to None
    :type expires_in_days: int, optional
    """

    name: str
    password: str
    expires_in_days: Optional[int] = Field(default=None)
