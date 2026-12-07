from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheSubnetGroupInUseError(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheSubnetGroupInUseErrorDict(TypedDict):
    message: NotRequired[str]
