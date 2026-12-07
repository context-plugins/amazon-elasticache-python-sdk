from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserGroupNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class UserGroupNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
