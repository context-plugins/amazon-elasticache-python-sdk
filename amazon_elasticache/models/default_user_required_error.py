from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultUserRequiredError(SdkBaseModel):
    message: Optional[str] = UNSET


class DefaultUserRequiredErrorDict(TypedDict):
    message: NotRequired[str]
