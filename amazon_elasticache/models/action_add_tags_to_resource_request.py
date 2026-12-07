from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionAddTagsToResourceRequest(SdkBaseModel):
    action: Literal["AddTagsToResource"] = Field(default="AddTagsToResource", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Resource Name (ARN) of the resource to which the tags are to be added, for example
    arn:aws:elasticache:us-west-2:0123456789:cluster:myCluster or
    arn:aws:elasticache:us-west-2:0123456789:snapshot:mySnapshot. ElastiCache resources are cluster and snapshot. For
    more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Service Namespaces."""

    tags: list[TagModel] = Field(alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""


class ActionAddTagsToResourceRequestDict(TypedDict):
    action: Literal["AddTagsToResource"]
    version: Literal["2015-02-02"]
    resource_name: str
    tags: list[TagModelDict]
