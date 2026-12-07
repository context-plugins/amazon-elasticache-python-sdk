from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_authentication_mode import TypeAuthenticationModeOrStr


class AuthenticationMode(SdkBaseModel):
    type_: Optional[TypeAuthenticationModeOrStr] = Field(default=UNSET, alias="Type")
    """Specifies the authentication type. Possible options are IAM authentication, password and no password."""

    passwords: Optional[list[str]] = Field(default=UNSET, alias="Passwords")
    """Specifies the passwords to use for authentication if Type is set to password."""


class AuthenticationModeDict(TypedDict):
    type_: NotRequired[TypeAuthenticationModeOrStr]
    passwords: NotRequired[list[str]]
