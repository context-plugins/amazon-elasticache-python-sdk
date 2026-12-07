from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateUserGroupRequest(SdkBaseModel):
    action: Literal["CreateUserGroup"] = Field(default="CreateUserGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    user_group_id: str = Field(alias="UserGroupId")
    """The ID of the user group. This value is stored as a lowercase string."""

    engine: str = Field(alias="Engine")
    """Sets the engine listed in a user group. The options are valkey or redis."""

    user_ids: Optional[list[str]] = Field(default=UNSET, alias="UserIds")
    """The list of user IDs that belong to the user group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted. Available for Valkey and Redis OSS only."""


class ActionCreateUserGroupRequestDict(TypedDict):
    action: Literal["CreateUserGroup"]
    version: Literal["2015-02-02"]
    user_group_id: str
    engine: str
    user_ids: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
