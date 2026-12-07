from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheClusterAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheClusterAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
