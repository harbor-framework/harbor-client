from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .operation_error import OperationError


class FailedOperationDone(Enum):
    """An enumeration representing different categories.

    :cvar TRUE: True
    :vartype TRUE: str
    """

    TRUE = True

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(map(lambda x: x.value, FailedOperationDone._member_map_.values()))


FailedOperationMetadataKind = typing.Union[typing.Literal["upload"], typing.Any]

FailedOperationMetadataPhase = typing.Union[
    typing.Literal["failed", "cancelled"], typing.Any
]


class FailedOperationMetadata(BaseModel):
    """FailedOperationMetadata

    :param kind: kind
    :type kind: FailedOperationMetadataKind
    :param upload_id: upload_id
    :type upload_id: str
    :param verified_files: verified_files
    :type verified_files: int
    :param total_files: total_files
    :type total_files: int
    :param phase: phase
    :type phase: FailedOperationMetadataPhase
    """

    kind: FailedOperationMetadataKind = Field(default="upload")
    upload_id: str
    verified_files: int
    total_files: int
    phase: FailedOperationMetadataPhase


class FailedOperation(BaseModel):
    """FailedOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: FailedOperationDone
    :param metadata: metadata
    :type metadata: FailedOperationMetadata
    :param error: error
    :type error: OperationError
    """

    name: str
    org_id: str
    done: FailedOperationDone = Field(default=True)
    metadata: FailedOperationMetadata
    error: OperationError
