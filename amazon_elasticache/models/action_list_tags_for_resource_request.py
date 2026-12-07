from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionListTagsForResourceRequest(SdkBaseModel):
    action: Literal["ListTagsForResource"] = Field(default="ListTagsForResource", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Resource Name (ARN) of the resource for which you want the list of tags, for example
    arn:aws:elasticache:us-west-2:0123456789:cluster:myCluster or
    arn:aws:elasticache:us-west-2:0123456789:snapshot:mySnapshot. For more information about ARNs, see Amazon Resource
    Names (ARNs) and Amazon Web Services Service Namespaces."""


class ActionListTagsForResourceRequestDict(TypedDict):
    action: Literal["ListTagsForResource"]
    version: Literal["2015-02-02"]
    resource_name: str
