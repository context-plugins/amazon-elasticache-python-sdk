from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheParameterGroupNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheParameterGroupNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
