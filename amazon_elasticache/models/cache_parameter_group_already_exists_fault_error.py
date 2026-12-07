from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheParameterGroupAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheParameterGroupAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
