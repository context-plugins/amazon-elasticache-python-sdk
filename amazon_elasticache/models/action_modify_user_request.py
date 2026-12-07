from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_mode import AuthenticationMode, AuthenticationModeDict


class ActionModifyUserRequest(SdkBaseModel):
    action: Literal["ModifyUser"] = Field(default="ModifyUser", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    user_id: str = Field(alias="UserId")
    """The ID of the user."""

    access_string: Optional[str] = Field(default=UNSET, alias="AccessString")
    """Access permissions string used for this user."""

    append_access_string: Optional[str] = Field(default=UNSET, alias="AppendAccessString")
    """Adds additional user permissions to the access string."""

    passwords: Optional[list[str]] = Field(default=UNSET, alias="Passwords")
    """The passwords belonging to the user. You are allowed up to two."""

    no_password_required: Optional[bool] = Field(default=UNSET, alias="NoPasswordRequired")
    """Indicates no password is required for the user."""

    authentication_mode: Optional[AuthenticationMode] = Field(default=UNSET, alias="AuthenticationMode")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Modifies the engine listed for a user. The options are valkey or redis."""


class ActionModifyUserRequestDict(TypedDict):
    action: Literal["ModifyUser"]
    version: Literal["2015-02-02"]
    user_id: str
    access_string: NotRequired[str]
    append_access_string: NotRequired[str]
    passwords: NotRequired[list[str]]
    no_password_required: NotRequired[bool]
    authentication_mode: NotRequired[AuthenticationModeDict]
    engine: NotRequired[str]
