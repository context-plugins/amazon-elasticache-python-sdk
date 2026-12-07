from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserGroupsUpdateStatus(SdkBaseModel):
    user_group_ids_to_add: Optional[list[str]] = Field(default=UNSET, alias="UserGroupIdsToAdd")
    """The ID of the user group to add."""

    user_group_ids_to_remove: Optional[list[str]] = Field(default=UNSET, alias="UserGroupIdsToRemove")
    """The ID of the user group to remove."""


class UserGroupsUpdateStatusDict(TypedDict):
    user_group_ids_to_add: NotRequired[list[str]]
    user_group_ids_to_remove: NotRequired[list[str]]
