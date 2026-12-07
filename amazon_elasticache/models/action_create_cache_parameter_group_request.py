from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateCacheParameterGroupRequest(SdkBaseModel):
    action: Literal["CreateCacheParameterGroup"] = Field(default="CreateCacheParameterGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_parameter_group_name: str = Field(alias="CacheParameterGroupName")
    """A user-specified name for the cache parameter group. This value is stored as a lowercase string."""

    cache_parameter_group_family: str = Field(alias="CacheParameterGroupFamily")
    """The name of the cache parameter group family that the cache parameter group can be used with. Valid values are:
    valkey8 | valkey7 | memcached1.4 | memcached1.5 | memcached1.6 | redis2.6 | redis2.8 | redis3.2 | redis4.0 |
    redis5.0 | redis6.x | redis7"""

    description: str = Field(alias="Description")
    """A user-specified description for the cache parameter group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""


class ActionCreateCacheParameterGroupRequestDict(TypedDict):
    action: Literal["CreateCacheParameterGroup"]
    version: Literal["2015-02-02"]
    cache_parameter_group_name: str
    cache_parameter_group_family: str
    description: str
    tags: NotRequired[list[TagModelDict]]
