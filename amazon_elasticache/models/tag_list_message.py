from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagListMessage(SdkBaseModel):
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """A list of tags as key-value pairs."""


class TagListMessageDict(TypedDict):
    tag_list: NotRequired[list[TagModelDict]]
