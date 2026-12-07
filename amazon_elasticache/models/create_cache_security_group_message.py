from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateCacheSecurityGroupMessage(SdkBaseModel):
    cache_security_group_name: str = Field(alias="CacheSecurityGroupName")
    """A name for the cache security group. This value is stored as a lowercase string. Constraints: Must contain no
    more than 255 alphanumeric characters. Cannot be the word "Default". Example: mysecuritygroup"""

    description: str = Field(alias="Description")
    """A description for the cache security group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""


class CreateCacheSecurityGroupMessageDict(TypedDict):
    cache_security_group_name: str
    description: str
    tags: NotRequired[list[TagModelDict]]
