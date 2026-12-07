from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheParameterGroupNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheParameterGroupNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
