from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCacheParameterGroupStateFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCacheParameterGroupStateFaultErrorDict(TypedDict):
    message: NotRequired[str]
