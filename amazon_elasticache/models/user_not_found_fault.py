from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class UserNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
