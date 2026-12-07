from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheNodeTypeSpecificValue(SdkBaseModel):
    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The cache node type for which this value applies."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value for the cache node type."""


class CacheNodeTypeSpecificValueDict(TypedDict):
    cache_node_type: NotRequired[str]
    value: NotRequired[str]
