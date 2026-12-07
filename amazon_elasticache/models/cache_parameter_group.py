from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheParameterGroup(SdkBaseModel):
    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The name of the cache parameter group."""

    cache_parameter_group_family: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupFamily")
    """The name of the cache parameter group family that this cache parameter group is compatible with. Valid values
    are: memcached1.4 | memcached1.5 | memcached1.6 | redis2.6 | redis2.8 | redis3.2 | redis4.0 | redis5.0 | redis6.x |
    redis7"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for this cache parameter group."""

    is_global: Optional[bool] = Field(default=UNSET, alias="IsGlobal")
    """Indicates whether the parameter group is associated with a Global datastore"""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The ARN (Amazon Resource Name) of the cache parameter group."""


class CacheParameterGroupDict(TypedDict):
    cache_parameter_group_name: NotRequired[str]
    cache_parameter_group_family: NotRequired[str]
    description: NotRequired[str]
    is_global: NotRequired[bool]
    arn: NotRequired[str]
