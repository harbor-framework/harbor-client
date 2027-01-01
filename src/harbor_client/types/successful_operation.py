from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .storage_upload_receipt import StorageUploadReceipt


class SuccessfulOperationDone(Enum):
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
            map(lambda x: x.value, SuccessfulOperationDone._member_map_.values())
        )


SuccessfulOperationMetadataKind = typing.Union[typing.Literal["upload"], typing.Any]

SuccessfulOperationMetadataPhase = typing.Union[typing.Literal["succeeded"], typing.Any]


class SuccessfulOperationMetadata(BaseModel):
    """SuccessfulOperationMetadata

    :param kind: kind
    :type kind: SuccessfulOperationMetadataKind
    :param upload_id: upload_id
    :type upload_id: str
    :param verified_files: verified_files
    :type verified_files: int
    :param total_files: total_files
    :type total_files: int
    :param phase: phase
    :type phase: SuccessfulOperationMetadataPhase
    """

    kind: SuccessfulOperationMetadataKind = Field(default="upload")
    upload_id: str
    verified_files: int
    total_files: int
    phase: SuccessfulOperationMetadataPhase = Field(default="succeeded")


class SuccessfulOperation(BaseModel):
    """SuccessfulOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: SuccessfulOperationDone
    :param metadata: metadata
    :type metadata: SuccessfulOperationMetadata
    :param response: response
    :type response: StorageUploadReceipt
    """

    name: str
    org_id: str
    done: SuccessfulOperationDone = Field(default=True)
    metadata: SuccessfulOperationMetadata
    response: StorageUploadReceipt
