from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyUserGroupMessage(SdkBaseModel):
    user_group_id: str = Field(alias="UserGroupId")
    """The ID of the user group."""

    user_ids_to_add: Optional[list[str]] = Field(default=UNSET, alias="UserIdsToAdd")
    """The list of user IDs to add to the user group."""

    user_ids_to_remove: Optional[list[str]] = Field(default=UNSET, alias="UserIdsToRemove")
    """The list of user IDs to remove from the user group."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Modifies the engine listed in a user group. The options are valkey or redis."""


class ModifyUserGroupMessageDict(TypedDict):
    user_group_id: str
    user_ids_to_add: NotRequired[list[str]]
    user_ids_to_remove: NotRequired[list[str]]
    engine: NotRequired[str]
