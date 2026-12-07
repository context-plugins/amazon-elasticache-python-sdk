from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceUpdateNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ServiceUpdateNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
