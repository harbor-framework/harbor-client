from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RunningOperationDone(Enum):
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
        return list(map(lambda x: x.value, RunningOperationDone._member_map_.values()))


RunningOperationMetadataKind = typing.Union[typing.Literal["upload"], typing.Any]

RunningOperationMetadataPhase = typing.Union[
    typing.Literal["queued", "verifying", "finalizing"], typing.Any
]


class RunningOperationMetadata(BaseModel):
    """RunningOperationMetadata

    :param kind: kind
    :type kind: RunningOperationMetadataKind
    :param upload_id: upload_id
    :type upload_id: str
    :param verified_files: verified_files
    :type verified_files: int
    :param total_files: total_files
    :type total_files: int
    :param phase: phase
    :type phase: RunningOperationMetadataPhase
    """

    kind: RunningOperationMetadataKind = Field(default="upload")
    upload_id: str
    verified_files: int
    total_files: int
    phase: RunningOperationMetadataPhase


class RunningOperation(BaseModel):
    """RunningOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: RunningOperationDone
    :param metadata: metadata
    :type metadata: RunningOperationMetadata
    """

    name: str
    org_id: str
    done: RunningOperationDone = Field(default=False)
    metadata: RunningOperationMetadata
