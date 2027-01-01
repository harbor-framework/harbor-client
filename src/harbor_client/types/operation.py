from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .running_operation import RunningOperation
from .successful_operation import SuccessfulOperation
from .failed_operation import FailedOperation
from .running_copy_operation import RunningCopyOperation
from .successful_copy_operation import SuccessfulCopyOperation
from .failed_copy_operation import FailedCopyOperation
from .running_cancel_operation import RunningCancelOperation
from .successful_cancel_operation import SuccessfulCancelOperation
from .failed_cancel_operation import FailedCancelOperation

# Union type for Operation
# Pydantic will attempt to validate against each type in order
Operation = Union[
    RunningOperation,
    SuccessfulOperation,
    FailedOperation,
    RunningCopyOperation,
    SuccessfulCopyOperation,
    FailedCopyOperation,
    RunningCancelOperation,
    SuccessfulCancelOperation,
    FailedCancelOperation,
]
# TypeAdapter for runtime validation of Operation
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

Operation_adapter = TypeAdapter(Operation)
