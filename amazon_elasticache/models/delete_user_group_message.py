from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserGroupMessage(SdkBaseModel):
    user_group_id: str = Field(alias="UserGroupId")
    """The ID of the user group."""


class DeleteUserGroupMessageDict(TypedDict):
    user_group_id: str
