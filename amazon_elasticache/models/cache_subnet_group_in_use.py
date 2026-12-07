from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheSubnetGroupInUse(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheSubnetGroupInUseDict(TypedDict):
    message: NotRequired[str]
