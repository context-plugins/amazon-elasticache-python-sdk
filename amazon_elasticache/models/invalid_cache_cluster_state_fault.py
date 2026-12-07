from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCacheClusterStateFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCacheClusterStateFaultDict(TypedDict):
    message: NotRequired[str]
