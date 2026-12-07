from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCacheParameterGroupStateFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCacheParameterGroupStateFaultDict(TypedDict):
    message: NotRequired[str]
