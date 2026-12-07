from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheClusterAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheClusterAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
