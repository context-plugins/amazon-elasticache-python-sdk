from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheSubnetGroupNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheSubnetGroupNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
