from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .operation_error import OperationError


class FailedCancelOperationDone(Enum):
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
            map(lambda x: x.value, FailedCancelOperationDone._member_map_.values())
        )


FailedCancelOperationMetadataKind = typing.Union[typing.Literal["cancel"], typing.Any]

FailedCancelOperationMetadataPhase = typing.Union[
    typing.Literal["failed", "cancelled"], typing.Any
]


class FailedCancelOperationMetadata(BaseModel):
    """FailedCancelOperationMetadata

    :param kind: kind
    :type kind: FailedCancelOperationMetadataKind
    :param changed: changed
    :type changed: int
    :param skipped: skipped
    :type skipped: int
    :param failed: failed
    :type failed: int
    :param total: total
    :type total: int
    :param phase: phase
    :type phase: FailedCancelOperationMetadataPhase
    """

    kind: FailedCancelOperationMetadataKind = Field(default="cancel")
    changed: int
    skipped: int
    failed: int
    total: int
    phase: FailedCancelOperationMetadataPhase


class FailedCancelOperation(BaseModel):
    """FailedCancelOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: FailedCancelOperationDone
    :param metadata: metadata
    :type metadata: FailedCancelOperationMetadata
    :param error: error
    :type error: OperationError
    """

    name: str
    org_id: str
    done: FailedCancelOperationDone = Field(default=True)
    metadata: FailedCancelOperationMetadata
    error: OperationError
