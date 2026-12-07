from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidCredentialsExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidCredentialsExceptionErrorDict(TypedDict):
    message: NotRequired[str]
