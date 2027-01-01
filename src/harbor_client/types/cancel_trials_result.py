from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CancelTrialsResult(BaseModel):
    """CancelTrialsResult

    :param changed: changed
    :type changed: int
    :param skipped: skipped
    :type skipped: int
    :param failed: failed
    :type failed: int
    :param total: total
    :type total: int
    """

    changed: int
    skipped: int
    failed: int
    total: int
