from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserGroupPendingChanges(SdkBaseModel):
    user_ids_to_remove: Optional[list[str]] = Field(default=UNSET, alias="UserIdsToRemove")
    """The list of user IDs to remove."""

    user_ids_to_add: Optional[list[str]] = Field(default=UNSET, alias="UserIdsToAdd")
    """The list of user IDs to add."""


class UserGroupPendingChangesDict(TypedDict):
    user_ids_to_remove: NotRequired[list[str]]
    user_ids_to_add: NotRequired[list[str]]
