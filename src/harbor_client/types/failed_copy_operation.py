from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .operation_error import OperationError


class FailedCopyOperationDone(Enum):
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
        return list(
            map(lambda x: x.value, FailedCopyOperationDone._member_map_.values())
        )


FailedCopyOperationMetadataKind = typing.Union[typing.Literal["copy"], typing.Any]

FailedCopyOperationMetadataSourceKind = typing.Union[
    typing.Literal["job", "trial"], typing.Any
]

FailedCopyOperationMetadataPhase = typing.Union[
    typing.Literal["failed", "cancelled"], typing.Any
]


class FailedCopyOperationMetadata(BaseModel):
    """FailedCopyOperationMetadata

    :param kind: kind
    :type kind: FailedCopyOperationMetadataKind
    :param source_kind: source_kind
    :type source_kind: FailedCopyOperationMetadataSourceKind
    :param source_id: source_id
    :type source_id: str
    :param objects_done: objects_done
    :type objects_done: int
    :param objects_total: objects_total
    :type objects_total: int
    :param phase: phase
    :type phase: FailedCopyOperationMetadataPhase
    """

    kind: FailedCopyOperationMetadataKind = Field(default="copy")
    source_kind: FailedCopyOperationMetadataSourceKind
    source_id: str
    objects_done: int
    objects_total: int
    phase: FailedCopyOperationMetadataPhase


class FailedCopyOperation(BaseModel):
    """FailedCopyOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: FailedCopyOperationDone
    :param metadata: metadata
    :type metadata: FailedCopyOperationMetadata
    :param error: error
    :type error: OperationError
    """

    name: str
    org_id: str
    done: FailedCopyOperationDone = Field(default=True)
    metadata: FailedCopyOperationMetadata
    error: OperationError
