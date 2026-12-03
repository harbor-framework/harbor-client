from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .job_owner_organization1 import JobOwnerOrganization1
from .job_share_organization_summary1 import JobShareOrganizationSummary1
from .job_creator1 import JobCreator1

JobSharing1Visibility = typing.Union[typing.Literal["public", "private"], typing.Any]


class JobSharing1(BaseModel):
    """JobSharing1

    :param job_id: job_id
    :type job_id: str
    :param visibility: visibility
    :type visibility: JobSharing1Visibility
    :param owner_organization: owner_organization
    :type owner_organization: JobOwnerOrganization1
    :param organization_ids: organization_ids
    :type organization_ids: List[str]
    :param organizations: organizations
    :type organizations: List[JobShareOrganizationSummary1]
    :param users: users
    :type users: List[JobCreator1]
    """

    job_id: str
    visibility: JobSharing1Visibility
    owner_organization: Optional[JobOwnerOrganization1]
    organization_ids: List[str]
    organizations: List[JobShareOrganizationSummary1]
    users: List[JobCreator1]
