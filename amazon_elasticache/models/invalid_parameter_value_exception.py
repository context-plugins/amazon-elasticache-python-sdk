from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidParameterValueException(SdkBaseModel):
    message: Optional[str] = UNSET
    """A parameter value is invalid."""


class InvalidParameterValueExceptionDict(TypedDict):
    message: NotRequired[str]
