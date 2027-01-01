from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .run_state import RunState

CancelTrialsFilterAttempts = typing.Union[typing.Literal["latest"], typing.Any]

# Union type for CancelTrialsFilterState
# Pydantic will attempt to validate against each type in order
CancelTrialsFilterState = Union[str, List[RunState]]
# TypeAdapter for runtime validation of CancelTrialsFilterState
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CancelTrialsFilterState_adapter = TypeAdapter(CancelTrialsFilterState)


CancelTrialsFilterOutcome = typing.Union[
    typing.Literal["completed", "errored"], typing.Any
]

CancelTrialsFilterRetried = typing.Union[typing.Literal["true", "false"], typing.Any]

CancelTrialsFilterTerminal = typing.Union[typing.Literal["true", "false"], typing.Any]

CancelTrialsFilterFailedOnly = typing.Union[typing.Literal["true", "false"], typing.Any]


class CancelTrialsFilter(BaseModel):
    """CancelTrialsFilter

    :param job_id: job_id
    :type job_id: str
    :param attempts: attempts, defaults to None
    :type attempts: CancelTrialsFilterAttempts, optional
    :param state: state, defaults to None
    :type state: CancelTrialsFilterState, optional
    :param outcome: Finished trials by outcome: errored have a recorded error other than CancelledError (the errors a job's n_errors counts); completed have none., defaults to None
    :type outcome: CancelTrialsFilterOutcome, optional
    :param retried: True selects trials whose logical trial has more than one readable attempt; false, exactly one., defaults to None
    :type retried: CancelTrialsFilterRetried, optional
    :param terminal: True selects finished/cancelled trials; false selects queued, paused, running or cancelling trials., defaults to None
    :type terminal: CancelTrialsFilterTerminal, optional
    :param failed_only: Select trials with a recorded error when true., defaults to None
    :type failed_only: CancelTrialsFilterFailedOnly, optional
    :param task: task, defaults to None
    :type task: List[str], optional
    :param option: option, defaults to None
    :type option: List[str], optional
    :param error_type: error_type, defaults to None
    :type error_type: List[str], optional
    :param agent_name: agent_name, defaults to None
    :type agent_name: List[str], optional
    :param agent_version: agent_version, defaults to None
    :type agent_version: List[str], optional
    :param model_name: model_name, defaults to None
    :type model_name: List[str], optional
    :param model_provider: model_provider, defaults to None
    :type model_provider: List[str], optional
    :param reasoning_effort: reasoning_effort, defaults to None
    :type reasoning_effort: List[str], optional
    :param source: source, defaults to None
    :type source: List[str], optional
    :param name: name, defaults to None
    :type name: str, optional
    :param q: q, defaults to None
    :type q: str, optional
    :param created_after: ISO datetime; an omitted timezone means UTC, defaults to None
    :type created_after: str, optional
    :param created_before: ISO datetime; an omitted timezone means UTC, defaults to None
    :type created_before: str, optional
    """

    job_id: str
    attempts: Optional[CancelTrialsFilterAttempts] = Field(default=None)
    state: Optional[CancelTrialsFilterState] = Field(default=None)
    outcome: Optional[CancelTrialsFilterOutcome] = Field(
        default=None,
        description="Finished trials by outcome: errored have a recorded error other than CancelledError (the errors a job's n_errors counts); completed have none.",
    )
    retried: Optional[CancelTrialsFilterRetried] = Field(
        default=None,
        description="True selects trials whose logical trial has more than one readable attempt; false, exactly one.",
    )
    terminal: Optional[CancelTrialsFilterTerminal] = Field(
        default=None,
        description="True selects finished/cancelled trials; false selects queued, paused, running or cancelling trials.",
    )
    failed_only: Optional[CancelTrialsFilterFailedOnly] = Field(
        default=None, description="Select trials with a recorded error when true."
    )
    task: Optional[List[str]] = Field(default=None)
    option: Optional[List[str]] = Field(default=None)
    error_type: Optional[List[str]] = Field(default=None)
    agent_name: Optional[List[str]] = Field(default=None)
    agent_version: Optional[List[str]] = Field(default=None)
    model_name: Optional[List[str]] = Field(default=None)
    model_provider: Optional[List[str]] = Field(default=None)
    reasoning_effort: Optional[List[str]] = Field(default=None)
    source: Optional[List[str]] = Field(default=None)
    name: Optional[str] = Field(default=None)
    q: Optional[str] = Field(default=None)
    created_after: Optional[str] = Field(
        default=None, description="ISO datetime; an omitted timezone means UTC"
    )
    created_before: Optional[str] = Field(
        default=None, description="ISO datetime; an omitted timezone means UTC"
    )
