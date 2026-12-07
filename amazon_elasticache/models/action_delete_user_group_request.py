from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteUserGroupRequest(SdkBaseModel):
    action: Literal["DeleteUserGroup"] = Field(default="DeleteUserGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    user_group_id: str = Field(alias="UserGroupId")
    """The ID of the user group."""


class ActionDeleteUserGroupRequestDict(TypedDict):
    action: Literal["DeleteUserGroup"]
    version: Literal["2015-02-02"]
    user_group_id: str
