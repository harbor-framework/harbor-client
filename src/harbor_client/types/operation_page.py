from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .operation import Operation, Operation_adapter
from .running_operation import RunningOperation
from .successful_operation import SuccessfulOperation
from .failed_operation import FailedOperation
from .running_copy_operation import RunningCopyOperation
from .successful_copy_operation import SuccessfulCopyOperation
from .failed_copy_operation import FailedCopyOperation
from .running_cancel_operation import RunningCancelOperation
from .successful_cancel_operation import SuccessfulCancelOperation
from .failed_cancel_operation import FailedCancelOperation


class OperationPage(BaseModel):
    """OperationPage

    :param operations: operations
    :type operations: List[Operation]
    :param next_page_token: Opaque token from next_page_token., defaults to None
    :type next_page_token: str, optional
    """

    operations: List[Operation]
    next_page_token: Optional[str] = Field(
        default=None, description="Opaque token from next_page_token."
    )
