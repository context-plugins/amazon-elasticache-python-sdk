from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicateUserNameFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DuplicateUserNameFaultErrorDict(TypedDict):
    message: NotRequired[str]
