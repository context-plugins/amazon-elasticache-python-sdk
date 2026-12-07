from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheParameterGroupAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CacheParameterGroupAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
