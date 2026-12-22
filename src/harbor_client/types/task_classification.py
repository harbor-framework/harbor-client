from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class TaskClassification(BaseModel):
    """Labels of the task's content, shared by every version with the same content_hash.

    :param domain: The subject area the task tests, such as coding, science or law.
    :type domain: str
    :param second_domain: A runner-up domain nearly tied with domain, or null.
    :type second_domain: str
    :param interfaces: What the agent must use to succeed, such as terminal or browser.
    :type interfaces: List[str]
    """

    domain: str = Field(
        description="The subject area the task tests, such as coding, science or law."
    )
    second_domain: Optional[str] = Field(
        description="A runner-up domain nearly tied with domain, or null."
    )
    interfaces: List[str] = Field(
        description="What the agent must use to succeed, such as terminal or browser."
    )
