from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Authentication(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """Indicates whether the user requires a password to authenticate."""

    password_count: Optional[int] = Field(default=UNSET, alias="PasswordCount")
    """The number of passwords belonging to the user. The maximum is two."""


class AuthenticationDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    password_count: NotRequired[int]
