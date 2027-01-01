from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RunningCopyOperationDone(Enum):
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
            map(lambda x: x.value, RunningCopyOperationDone._member_map_.values())
        )


RunningCopyOperationMetadataKind = typing.Union[typing.Literal["copy"], typing.Any]

RunningCopyOperationMetadataSourceKind = typing.Union[
    typing.Literal["job", "trial"], typing.Any
]

RunningCopyOperationMetadataPhase = typing.Union[
    typing.Literal["queued", "copying", "cancelling"], typing.Any
]


class RunningCopyOperationMetadata(BaseModel):
    """RunningCopyOperationMetadata

    :param kind: kind
    :type kind: RunningCopyOperationMetadataKind
    :param source_kind: source_kind
    :type source_kind: RunningCopyOperationMetadataSourceKind
    :param source_id: source_id
    :type source_id: str
    :param objects_done: objects_done
    :type objects_done: int
    :param objects_total: objects_total
    :type objects_total: int
    :param phase: phase
    :type phase: RunningCopyOperationMetadataPhase
    """

    kind: RunningCopyOperationMetadataKind = Field(default="copy")
    source_kind: RunningCopyOperationMetadataSourceKind
    source_id: str
    objects_done: int
    objects_total: int
    phase: RunningCopyOperationMetadataPhase


class RunningCopyOperation(BaseModel):
    """RunningCopyOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: RunningCopyOperationDone
    :param metadata: metadata
    :type metadata: RunningCopyOperationMetadata
    """

    name: str
    org_id: str
    done: RunningCopyOperationDone = Field(default=False)
    metadata: RunningCopyOperationMetadata
