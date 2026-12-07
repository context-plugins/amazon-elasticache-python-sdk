from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheClusterNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheClusterNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
