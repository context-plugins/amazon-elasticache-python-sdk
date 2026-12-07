from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_mode import AuthenticationMode, AuthenticationModeDict
from .tag_model import TagModel, TagModelDict


class ActionCreateUserRequest(SdkBaseModel):
    action: Literal["CreateUser"] = Field(default="CreateUser", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    user_id: str = Field(alias="UserId")
    """The ID of the user. This value is stored as a lowercase string."""

    user_name: str = Field(alias="UserName")
    """The username of the user."""

    engine: str = Field(alias="Engine")
    """The options are valkey or redis."""

    passwords: Optional[list[str]] = Field(default=UNSET, alias="Passwords")
    """Passwords used for this user. You can create up to two passwords for each user."""

    access_string: str = Field(alias="AccessString")
    """Access permissions string used for this user."""

    no_password_required: Optional[bool] = Field(default=UNSET, alias="NoPasswordRequired")
    """Indicates a password is not required for this user."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""

    authentication_mode: Optional[AuthenticationMode] = Field(default=UNSET, alias="AuthenticationMode")


class ActionCreateUserRequestDict(TypedDict):
    action: Literal["CreateUser"]
    version: Literal["2015-02-02"]
    user_id: str
    user_name: str
    engine: str
    passwords: NotRequired[list[str]]
    access_string: str
    no_password_required: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
    authentication_mode: NotRequired[AuthenticationModeDict]
