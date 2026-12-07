from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultUserAssociatedToUserGroupFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DefaultUserAssociatedToUserGroupFaultErrorDict(TypedDict):
    message: NotRequired[str]
