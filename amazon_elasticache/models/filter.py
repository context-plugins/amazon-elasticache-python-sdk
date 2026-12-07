from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Filter(SdkBaseModel):
    name: str = Field(alias="Name")
    """The property being filtered. For example, UserId."""

    values: list[str] = Field(alias="Values")
    """The property values to filter on. For example, "user-123"."""


class FilterDict(TypedDict):
    name: str
    values: list[str]
