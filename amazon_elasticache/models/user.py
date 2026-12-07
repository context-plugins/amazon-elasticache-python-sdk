from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication import Authentication, AuthenticationDict


class User(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The ID of the user."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The username of the user."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Indicates the user status. Can be "active", "modifying" or "deleting"."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The options are valkey or redis."""

    minimum_engine_version: Optional[str] = Field(default=UNSET, alias="MinimumEngineVersion")
    """The minimum engine version required, which is Redis OSS 6.0"""

    access_string: Optional[str] = Field(default=UNSET, alias="AccessString")
    """Access permissions string used for this user."""

    user_group_ids: Optional[list[str]] = Field(default=UNSET, alias="UserGroupIds")
    """Returns a list of the user group IDs the user belongs to."""

    authentication: Optional[Authentication] = Field(default=UNSET, alias="Authentication")
    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The Amazon Resource Name (ARN) of the user."""


class UserDict(TypedDict):
    user_id: NotRequired[str]
    user_name: NotRequired[str]
    status: NotRequired[str]
    engine: NotRequired[str]
    minimum_engine_version: NotRequired[str]
    access_string: NotRequired[str]
    user_group_ids: NotRequired[list[str]]
    authentication: NotRequired[AuthenticationDict]
    arn: NotRequired[str]
