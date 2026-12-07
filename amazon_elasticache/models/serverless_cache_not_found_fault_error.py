from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerlessCacheNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ServerlessCacheNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
