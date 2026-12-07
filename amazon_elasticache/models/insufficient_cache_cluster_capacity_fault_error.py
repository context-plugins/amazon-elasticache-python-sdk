from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InsufficientCacheClusterCapacityFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class InsufficientCacheClusterCapacityFaultErrorDict(TypedDict):
    message: NotRequired[str]
