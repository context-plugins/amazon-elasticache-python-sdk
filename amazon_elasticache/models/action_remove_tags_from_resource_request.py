from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRemoveTagsFromResourceRequest(SdkBaseModel):
    action: Literal["RemoveTagsFromResource"] = Field(default="RemoveTagsFromResource", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Resource Name (ARN) of the resource from which you want the tags removed, for example
    arn:aws:elasticache:us-west-2:0123456789:cluster:myCluster or
    arn:aws:elasticache:us-west-2:0123456789:snapshot:mySnapshot. For more information about ARNs, see Amazon Resource
    Names (ARNs) and Amazon Service Namespaces."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of TagKeys identifying the tags you want removed from the named resource."""


class ActionRemoveTagsFromResourceRequestDict(TypedDict):
    action: Literal["RemoveTagsFromResource"]
    version: Literal["2015-02-02"]
    resource_name: str
    tag_keys: list[str]
