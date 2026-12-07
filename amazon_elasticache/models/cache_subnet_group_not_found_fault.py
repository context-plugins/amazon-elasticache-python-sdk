from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheSubnetGroupNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheSubnetGroupNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
