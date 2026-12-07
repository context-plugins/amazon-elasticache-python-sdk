from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserMessage(SdkBaseModel):
    user_id: str = Field(alias="UserId")
    """The ID of the user."""


class DeleteUserMessageDict(TypedDict):
    user_id: str
