from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InsufficientCacheClusterCapacityFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InsufficientCacheClusterCapacityFaultDict(TypedDict):
    message: NotRequired[str]
