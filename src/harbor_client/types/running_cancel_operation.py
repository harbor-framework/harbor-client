from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RunningCancelOperationDone(Enum):
    """An enumeration representing different categories.

    :cvar FALSE: False
    :vartype FALSE: str
    """

    FALSE = False

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(lambda x: x.value, RunningCancelOperationDone._member_map_.values())
        )


RunningCancelOperationMetadataKind = typing.Union[typing.Literal["cancel"], typing.Any]

RunningCancelOperationMetadataPhase = typing.Union[
    typing.Literal["queued", "selecting", "applying", "cancelling"], typing.Any
]


class RunningCancelOperationMetadata(BaseModel):
    """RunningCancelOperationMetadata

    :param kind: kind
    :type kind: RunningCancelOperationMetadataKind
    :param changed: changed
    :type changed: int
    :param skipped: skipped
    :type skipped: int
    :param failed: failed
    :type failed: int
    :param total: total
    :type total: int
    :param phase: phase
    :type phase: RunningCancelOperationMetadataPhase
    """

    kind: RunningCancelOperationMetadataKind = Field(default="cancel")
    changed: int
    skipped: int
    failed: int
    total: int
    phase: RunningCancelOperationMetadataPhase


class RunningCancelOperation(BaseModel):
    """RunningCancelOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: RunningCancelOperationDone
    :param metadata: metadata
    :type metadata: RunningCancelOperationMetadata
    """

    name: str
    org_id: str
    done: RunningCancelOperationDone = Field(default=False)
    metadata: RunningCancelOperationMetadata
