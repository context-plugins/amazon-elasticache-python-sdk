from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateCacheSubnetGroupMessage(SdkBaseModel):
    cache_subnet_group_name: str = Field(alias="CacheSubnetGroupName")
    """A name for the cache subnet group. This value is stored as a lowercase string. Constraints: Must contain no more
    than 255 alphanumeric characters or hyphens. Example: mysubnetgroup"""

    cache_subnet_group_description: str = Field(alias="CacheSubnetGroupDescription")
    """A description for the cache subnet group."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of VPC subnet IDs for the cache subnet group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""


class CreateCacheSubnetGroupMessageDict(TypedDict):
    cache_subnet_group_name: str
    cache_subnet_group_description: str
    subnet_ids: list[str]
    tags: NotRequired[list[TagModelDict]]
