from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicateUserNameFault(SdkBaseModel):
    message: Optional[str] = UNSET


class DuplicateUserNameFaultDict(TypedDict):
    message: NotRequired[str]
