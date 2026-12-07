from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_group import UserGroup, UserGroupDict


class DescribeUserGroupsResult(SdkBaseModel):
    user_groups: Optional[list[UserGroup]] = Field(default=UNSET, alias="UserGroups")
    """Returns a list of user groups."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords.>"""


class DescribeUserGroupsResultDict(TypedDict):
    user_groups: NotRequired[list[UserGroupDict]]
    marker: NotRequired[str]
