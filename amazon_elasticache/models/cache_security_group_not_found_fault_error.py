from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheSecurityGroupNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheSecurityGroupNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
