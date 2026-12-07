from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheClusterNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheClusterNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
