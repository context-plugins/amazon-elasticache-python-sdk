from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterCombinationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Two or more parameters that must not be used together were used together."""


class InvalidParameterCombinationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
