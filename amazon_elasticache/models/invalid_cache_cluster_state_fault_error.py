from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCacheClusterStateFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCacheClusterStateFaultErrorDict(TypedDict):
    message: NotRequired[str]
