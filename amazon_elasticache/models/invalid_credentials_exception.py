from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCredentialsException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCredentialsExceptionDict(TypedDict):
    message: NotRequired[str]
