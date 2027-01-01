from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .cancel_trials_result import CancelTrialsResult


class SuccessfulCancelOperationDone(Enum):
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
            map(lambda x: x.value, SuccessfulCancelOperationDone._member_map_.values())
        )


SuccessfulCancelOperationMetadataKind = typing.Union[
    typing.Literal["cancel"], typing.Any
]

SuccessfulCancelOperationMetadataPhase = typing.Union[
    typing.Literal["succeeded"], typing.Any
]


class SuccessfulCancelOperationMetadata(BaseModel):
    """SuccessfulCancelOperationMetadata

    :param kind: kind
    :type kind: SuccessfulCancelOperationMetadataKind
    :param changed: changed
    :type changed: int
    :param skipped: skipped
    :type skipped: int
    :param failed: failed
    :type failed: int
    :param total: total
    :type total: int
    :param phase: phase
    :type phase: SuccessfulCancelOperationMetadataPhase
    """

    kind: SuccessfulCancelOperationMetadataKind = Field(default="cancel")
    changed: int
    skipped: int
    failed: int
    total: int
    phase: SuccessfulCancelOperationMetadataPhase = Field(default="succeeded")


class SuccessfulCancelOperation(BaseModel):
    """SuccessfulCancelOperation

    :param name: name
    :type name: str
    :param org_id: org_id
    :type org_id: str
    :param done: done
    :type done: SuccessfulCancelOperationDone
    :param metadata: metadata
    :type metadata: SuccessfulCancelOperationMetadata
    :param response: response
    :type response: CancelTrialsResult
    """

    name: str
    org_id: str
    done: SuccessfulCancelOperationDone = Field(default=True)
    metadata: SuccessfulCancelOperationMetadata
    response: CancelTrialsResult
