from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

JobOwnerOrganization1Kind = typing.Union[typing.Literal["personal", "team"], typing.Any]


class JobOwnerOrganization1(BaseModel):
    """JobOwnerOrganization1

    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param display_name: display_name
    :type display_name: str
    :param kind: kind
    :type kind: JobOwnerOrganization1Kind
    """

    id: str
    name: str
    display_name: Optional[str]
    kind: JobOwnerOrganization1Kind
