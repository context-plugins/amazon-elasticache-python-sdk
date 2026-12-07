from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheSecurityGroupAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheSecurityGroupAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
