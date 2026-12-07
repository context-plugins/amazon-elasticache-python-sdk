from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthorizationNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class AuthorizationNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
