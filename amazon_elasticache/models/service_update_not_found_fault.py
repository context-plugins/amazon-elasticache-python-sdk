from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceUpdateNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ServiceUpdateNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
