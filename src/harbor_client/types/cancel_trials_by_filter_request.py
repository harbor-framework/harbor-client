from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .cancel_trials_filter import CancelTrialsFilter

CancelTrialsByFilterRequestRunning = typing.Union[
    typing.Literal["stop", "finish", "leave"], typing.Any
]


class CancelTrialsByFilterRequest(BaseModel):
    """CancelTrialsByFilterRequest

    :param running: Stop running attempts, let them finish, or leave them unchanged.
    :type running: CancelTrialsByFilterRequestRunning
    :param reason: reason, defaults to None
    :type reason: str, optional
    :param filter: filter
    :type filter: CancelTrialsFilter
    """

    running: CancelTrialsByFilterRequestRunning = Field(
        description="Stop running attempts, let them finish, or leave them unchanged."
    )
    reason: Optional[str] = Field(default=None)
    filter: CancelTrialsFilter
