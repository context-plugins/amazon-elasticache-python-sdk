from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTagsFromResourceMessage(SdkBaseModel):
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Resource Name (ARN) of the resource from which you want the tags removed, for example
    arn:aws:elasticache:us-west-2:0123456789:cluster:myCluster or
    arn:aws:elasticache:us-west-2:0123456789:snapshot:mySnapshot. For more information about ARNs, see Amazon Resource
    Names (ARNs) and Amazon Service Namespaces."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of TagKeys identifying the tags you want removed from the named resource."""


class RemoveTagsFromResourceMessageDict(TypedDict):
    resource_name: str
    tag_keys: list[str]
