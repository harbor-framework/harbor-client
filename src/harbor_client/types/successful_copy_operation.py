from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .storage_copy_result import StorageCopyResult


class SuccessfulCopyOperationDone(Enum):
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
            map(lambda x: x.value, SuccessfulCopyOperationDone._member_map_.values())
        )


SuccessfulCopyOperationMetadataKind = typing.Union[typing.Literal["copy"], typing.Any]

SuccessfulCopyOperationMetadataSourceKind = typing.Union[
    typing.Literal["job", "trial"], typing.Any
]

SuccessfulCopyOperationMetadataPhase = typing.Union[
    typing.Literal["succeeded"], typing.Any
]


class SuccessfulCopyOperationMetadata(BaseModel):
    """SuccessfulCopyOperationMetadata

    :param kind: kind
    :type kind: SuccessfulCopyOperationMetadataKind
    :param source_kind: source_kind
    :type source_kind: SuccessfulCopyOperationMetadataSourceKind
    :param source_id: source_id
    :type source_id: str
    :param objects_done: objects_done
    :type objects_done: int
    :param objects_total: objects_total
    :type objects_total: int
    :param phase: phase
    :type phase: SuccessfulCopyOperationMetadataPhase
    """

    kind: SuccessfulCopyOperationMetadataKind = Field(default="copy")
    source_kind: SuccessfulCopyOperationMetadataSourceKind
    source_id: str
    objects_done: int
    objects_total: int
    phase: SuccessfulCopyOperationMetadataPhase = Field(default="succeeded")


class SuccessfulCopyOperation(BaseModel):
    """SuccessfulCopyOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: SuccessfulCopyOperationDone
    :param metadata: metadata
    :type metadata: SuccessfulCopyOperationMetadata
    :param response: response
    :type response: StorageCopyResult
    """

    name: str
    org_id: str
    done: SuccessfulCopyOperationDone = Field(default=True)
    metadata: SuccessfulCopyOperationMetadata
    response: StorageCopyResult
