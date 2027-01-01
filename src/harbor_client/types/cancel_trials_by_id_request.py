from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CancelTrialsByIdRequestRunning = typing.Union[
    typing.Literal["stop", "finish", "leave"], typing.Any
]


class CancelTrialsByIdRequest(BaseModel):
    """CancelTrialsByIdRequest

    :param running: Stop running attempts, let them finish, or leave them unchanged.
    :type running: CancelTrialsByIdRequestRunning
    :param reason: reason, defaults to None
    :type reason: str, optional
    :param trial_ids: trial_ids
    :type trial_ids: List[str]
    """

    running: CancelTrialsByIdRequestRunning = Field(
        description="Stop running attempts, let them finish, or leave them unchanged."
    )
    reason: Optional[str] = Field(default=None)
    trial_ids: List[str]
