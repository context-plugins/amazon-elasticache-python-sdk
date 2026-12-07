from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteUserRequest(SdkBaseModel):
    action: Literal["DeleteUser"] = Field(default="DeleteUser", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    user_id: str = Field(alias="UserId")
    """The ID of the user."""


class ActionDeleteUserRequestDict(TypedDict):
    action: Literal["DeleteUser"]
    version: Literal["2015-02-02"]
    user_id: str
