from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheSecurityGroupNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheSecurityGroupNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
