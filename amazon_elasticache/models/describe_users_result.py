from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user import User, UserDict


class DescribeUsersResult(SdkBaseModel):
    users: Optional[list[User]] = Field(default=UNSET, alias="Users")
    """A list of users."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords. >"""


class DescribeUsersResultDict(TypedDict):
    users: NotRequired[list[UserDict]]
    marker: NotRequired[str]
